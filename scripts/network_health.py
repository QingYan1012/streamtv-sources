"""Per-pool recovery and aggregate diagnostics. No endpoint names leave the worker."""
import asyncio
from collections import Counter
import socket
import time


class Deferred(OSError):
    """No wire attempt for this request."""


class HandshakeError(OSError):
    pass


class Health:
    def __init__(self):
        self.metrics = Counter()
        self.negative = {}
        self.cooling = {}

    async def lookup(self, host, port, public):
        if self.negative.get(host,0)>time.monotonic():
            self.metrics["dns_cached"] += 1
            raise Deferred("dns_hold")
        self.negative.pop(host,None)
        for attempt in range(2):
            self.metrics["dns_total"] += 1
            try:
                infos = await asyncio.wait_for(asyncio.get_running_loop().getaddrinfo(
                    host,port,type=socket.SOCK_STREAM),1.6 if not attempt else 1.0)
                if not infos:
                    raise socket.gaierror(socket.EAI_AGAIN,"empty DNS reply")
            except (OSError,UnicodeError) as error:
                temporary = isinstance(error,TimeoutError) or getattr(error,"errno",None) in (socket.EAI_AGAIN,11002)
                if isinstance(error,TimeoutError):
                    self.metrics["dns_timeout"] += 1
                if temporary and not attempt:
                    await asyncio.sleep(.12)
                    continue
                self.negative[host] = time.monotonic() + (3 if temporary else 10)
                raise socket.gaierror(socket.EAI_AGAIN if temporary else socket.EAI_NONAME,"DNS failed") from error
            ips = sorted(dict.fromkeys(sa[0] for *_,sa in infos if public(sa[0])),key=lambda a:":" in a)
            if not ips:
                raise PermissionError("non-public DNS answer")
            self.metrics["dns_ok"] += 1
            if attempt:
                self.metrics["dns_recovered"] += 1
            return ips

    def admit(self, key, stats, threshold):
        if stats[0] or stats[1]<threshold:
            return
        now = time.monotonic()
        if key not in self.cooling:
            self.cooling[key] = now+4
        if self.cooling[key]>now:
            self.metrics["host_deferred"] += 1
            raise Deferred("dead host")
        self.cooling[key] = float("inf")
        self.metrics["host_trial"] += 1

    def finish(self,key,stats,success):
        if success:
            if self.cooling.pop(key,None) is not None:
                self.metrics["host_recovered"] += 1
            stats[0] += 1
            stats[1] = 0
        elif not stats[0]:
            stats[1] += 1
            if self.cooling.get(key)==float("inf"):
                self.cooling[key] = time.monotonic()+4

    async def connect(self, ip, port, tls, hostname, timeout):
        # Use only the public numeric address selected by the caller. Keep original SNI.
        sock = socket.socket(socket.AF_INET6 if ":" in ip else socket.AF_INET,socket.SOCK_STREAM)
        sock.setblocking(False)
        self.metrics["tcp_total"] += 1
        try:
            async with asyncio.timeout(timeout):
                await asyncio.get_running_loop().sock_connect(sock,(ip,port))
                self.metrics["tcp_ok"] += 1
                if tls:
                    self.metrics["tls_total"] += 1
                try:
                    r,w = await asyncio.open_connection(sock=sock,ssl=tls,server_hostname=hostname if tls else None,limit=65536)
                except OSError as exc:
                    if tls:
                        raise HandshakeError("TLS handshake failed") from exc
                    raise
                if tls:
                    self.metrics["tls_ok"] += 1
                return r,w,False
        except BaseException:
            sock.close()
            raise


class Connections:
    """Shared connection acquisition, with per-family _resolve overrides."""
    async def _resolve(self,host,port):
        import ipaddress
        clean = host.strip("[]")
        try:
            ipaddress.ip_address(clean.split("%",1)[0])
        except ValueError:
            if clean not in self._dns:
                async with self._dns_locks.setdefault(clean,asyncio.Lock()):
                    if clean not in self._dns:
                        self._dns[clean] = await self.health.lookup(clean,port,self.public_ip)
            return self._dns[clean]
        if not self.public_ip(clean):
            raise PermissionError("blocked IP")
        return [clean]

    async def _acquire(self, key: tuple[str, str, int], timeout: float) -> tuple[asyncio.StreamReader, asyncio.StreamWriter, bool]:
        now = time.monotonic()
        while q := self._idle.get(key):
            (r, w, ts), self._idle_n = q.pop(), self._idle_n - 1
            if now - ts < 15.0 and not w.is_closing() and not r.at_eof(): return r, w, True
            self._retire(w)
        ips, s_ctx, last_err = await self._resolve(key[1], key[2]), (self._ssl if key[0] == "https" else None), None
        for ip in ips[:2]:
            try: return await self.health.connect(ip,key[2],s_ctx,key[1].strip("[]"),timeout)
            except Exception as exc: last_err = exc  # noqa: BLE001
        raise last_err or OSError(f"connect failed: {key[1]}")
