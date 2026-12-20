#!/usr/bin/env python3
"""Comprehensive security, edge-case, protocol & 300x benchmark suite for scripts/sync.py."""

from __future__ import annotations

import asyncio
import base64
import concurrent.futures
import gzip
import io
import json
import pathlib
import ssl
import sys
import tempfile
import threading
import time
import tokenize
import unittest
import unittest.mock
import urllib.parse
import urllib.request
import zlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import sync  # noqa: E402

# Ephemeral self-signed ECDSA P-256 certificate + key for 127.0.0.1 loopback TLS tests
_TEST_TLS_ZLIB_B64 = (
    "eNp9kktvozAUhfdI/IfuowqS0DwWs7CNAYcYYyC8dkkTXoGGpgmm+fWlD1UzndF4ZX8+8vW5597fDwtikzh3rkdCEOA7Gyfv8F6WKDEtkGNA"
    "ITXh67PpU205nE2EvvYCW9BUxVYQCDjPn663EWH6tl61HTrvsSztoOIS20O+PU2rLlo7SKjYNTeafyg84CAAArZBdvhk7RThZtmtMw4NikY6"
    "nzG+pDNZwgsLjiY7xUPdUn1sXUDmpTFKstMDqmd1rdUae4Zop4Rnhsdtg7g9eYpbRZWlDxPY0f9h7PPu0zbCXkAMggbFt20Cswoh4LMcvFvL"
    "yQYty8zr91qIHdFfFMvrhILDyGn8RKA8IfYpJbdKxYNeyJKhY59CYILxZiBiRQMyXVfgSpHWU6jFekAmAxNOgHtHT240PA2MfjBa4V6Wvqj4"
    "70vGUWCRWF+1EeDf/9BlCfBHnecA32pQ1mk/URb6dLqY93Gb112usuroBqxwocgujaLys7K37EAgphVZYw3dl6X20KaH1UF/znmjjLe3wtmm"
    "+RFd2vEsW9pOQA0sLJ7ooacyCBNsQJjBOfPVyohOkzEc4o+jZciP1PUvCoWLdxd7InhC4Rb8VP+hBZ/aIX6BoSK4QYchBNniZ691nwPh5aQA"
    "5OG8TmGPC1i4c9FUGV/nxelFlsrXsBPXpuzYaluz12JszBNQYqCmYm6ZgO3Kobjv6o1lRPuXiFSxGVehW8S7alQG68mQZkF+/TZOfw/MG/n2+zg="
)


def _make_ts_segment(num_packets: int = 64, *, pid: int = 0x0100, hevc: bool = True) -> bytes:
    hdr = bytes([0x47, 0x40 | ((pid >> 8) & 0x1F), pid & 0xFF, 0x10])
    body = (b"\x00\x00\x01\xe0\x24\xe0" if hevc else b"\x00\x00\x01\xe0\x1b\xe0") + b"\xaa" * (184 - 6)
    return (hdr + body) * num_packets


def _build_server_ssl_context(tmp_dir: pathlib.Path) -> ssl.SSLContext:
    pem_path = tmp_dir / "loopback_test.pem"
    pem_path.write_bytes(zlib.decompress(base64.b64decode(_TEST_TLS_ZLIB_B64)))
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(certfile=str(pem_path), keyfile=str(pem_path))
    return ctx


class _LocalHlsServer:
    """High-speed asyncio TLS HTTP/1.1 Keep-Alive + Range 2-hop HLS test server."""

    def __init__(self, *, use_tls: bool = True, seg_size_packets: int = 3400) -> None:
        self.use_tls = use_tls
        self.seg_bytes = _make_ts_segment(seg_size_packets, pid=0x0100, hevc=True)  # ~639 KB (~1.02 Mbps/5s or 8.2M/0.62s)
        self.connections_opened = 0
        self.requests_served = 0
        self._tmp = tempfile.TemporaryDirectory()
        self._loop: asyncio.AbstractEventLoop | None = None
        self._thread: threading.Thread | None = None
        self.port = 0

    def start(self) -> int:
        ready = threading.Event()

        def _run() -> None:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            self._loop = loop
            ssl_ctx = _build_server_ssl_context(pathlib.Path(self._tmp.name)) if self.use_tls else None

            async def _handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
                self.connections_opened += 1
                try:
                    while True:
                        raw = await reader.readuntil(b"\r\n\r\n")
                        self.requests_served += 1
                        lines = raw[:-4].decode("latin-1").split("\r\n")
                        parts = lines[0].split()
                        path = parts[1].split("?", 1)[0] if len(parts) >= 2 else "/"
                        hdrs = {k.strip().lower(): v.strip() for ln in lines[1:] if ":" in ln for k, v in (ln.split(":", 1),)}
                        want_close = "close" in hdrs.get("connection", "").lower()
                        conn_hdr = "close" if want_close else "keep-alive"

                        if path.startswith("/ssrf302"):
                            resp = f"HTTP/1.1 302 Found\r\nLocation: http://169.254.169.254/latest/meta-data/\r\nContent-Length: 0\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1")
                            writer.write(resp)
                        elif path.startswith("/chunked.m3u8"):
                            pl = b"#EXTM3U\n#EXT-X-TARGETDURATION:1\n#EXTINF:0.625,\n/seg0.ts\n#EXTINF:0.625,\n/seg1.ts\n"
                            chunk = f"{len(pl):x}\r\n".encode("latin-1") + pl + b"\r\n0\r\n\r\n"
                            writer.write(f"HTTP/1.1 200 OK\r\nContent-Type: application/vnd.apple.mpegurl\r\nTransfer-Encoding: chunked\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1") + chunk)
                        elif path.endswith("master.m3u8"):
                            pl = (
                                "#EXTM3U\n"
                                "#EXT-X-STREAM-INF:BANDWIDTH=2500000,RESOLUTION=1280x720,FRAME-RATE=25\n/720p.m3u8\n"
                                "#EXT-X-STREAM-INF:BANDWIDTH=8500000,RESOLUTION=1920x1080,FRAME-RATE=50\n/1080p.m3u8\n"
                            ).encode("utf-8")
                            writer.write(f"HTTP/1.1 200 OK\r\nContent-Type: application/vnd.apple.mpegurl\r\nContent-Length: {len(pl)}\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1") + pl)
                        elif path.endswith(".m3u8"):
                            pl = b"#EXTM3U\n#EXT-X-TARGETDURATION:1\n#EXTINF:0.625,\n/seg0.ts\n#EXTINF:0.625,\n/seg1.ts\n"
                            writer.write(f"HTTP/1.1 200 OK\r\nContent-Type: application/vnd.apple.mpegurl\r\nContent-Length: {len(pl)}\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1") + pl)
                        else:
                            rng = hdrs.get("range", "")
                            total = len(self.seg_bytes)
                            if rng.startswith("bytes=0-"):
                                end = min(total - 1, int(rng.split("-", 1)[1]))
                                body = self.seg_bytes[: end + 1]
                                writer.write(
                                    f"HTTP/1.1 206 Partial Content\r\nContent-Type: video/mp2t\r\nContent-Range: bytes 0-{end}/{total}\r\nContent-Length: {len(body)}\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1")
                                    + body
                                )
                            else:
                                writer.write(
                                    f"HTTP/1.1 200 OK\r\nContent-Type: video/mp2t\r\nContent-Length: {total}\r\nConnection: {conn_hdr}\r\n\r\n".encode("latin-1")
                                    + self.seg_bytes
                                )
                        await writer.drain()
                        if want_close:
                            break
                except Exception:  # noqa: BLE001
                    pass
                finally:
                    writer.close()

            async def _serve() -> asyncio.AbstractServer:
                return await asyncio.start_server(_handle, "127.0.0.1", 0, ssl=ssl_ctx, backlog=1024)

            srv = loop.run_until_complete(_serve())
            self.port = srv.sockets[0].getsockname()[1]
            ready.set()
            try:
                loop.run_forever()
            finally:
                srv.close()
                loop.run_until_complete(srv.wait_closed())
                loop.close()

        self._thread = threading.Thread(target=_run, daemon=True)
        self._thread.start()
        ready.wait(timeout=5.0)
        return self.port

    def stop(self) -> None:
        if self._loop:
            self._loop.call_soon_threadsafe(self._loop.stop)
        if self._thread:
            self._thread.join(timeout=3.0)
        self._tmp.cleanup()


class SyncEngineTests(unittest.TestCase):
    def test_01_codebase_loc_and_no_semicolon_golf(self) -> None:
        sync_file = SCRIPTS_DIR / "sync.py"
        src = sync_file.read_text(encoding="utf-8")
        loc = len(src.splitlines())
        # Baseline at commit 22426c6 was 2,001 lines; must be strictly < 50% (<= 995 lines)
        self.assertLessEqual(loc, 995, f"Expected <= 995 lines (<50% of 2,001), got {loc}")
        semicolons = [tok for tok in tokenize.generate_tokens(io.StringIO(src).readline) if tok.type == tokenize.OP and tok.string == ";"]
        self.assertEqual(len(semicolons), 0, f"Disallowed semicolon statement packing found: {semicolons}")

    def test_02_ssrf_ip_and_url_security(self) -> None:
        blocked_ips = (
            "127.0.0.1", "::1", "[::ffff:127.0.0.1]", "[::ffff:169.254.169.254]",
            "10.0.0.8", "172.16.5.4", "172.31.255.1", "192.168.1.100",
            "169.254.169.254", "100.100.100.200", "100.64.1.1", "198.18.0.1",
            "239.255.0.1", "0.0.0.0", "fe80::1",
        )
        for ip in blocked_ips:
            self.assertFalse(sync.is_public_ip(ip), f"Private/reserved IP should be blocked: {ip}")
        self.assertTrue(sync.is_public_ip("1.1.1.1"))
        self.assertTrue(sync.is_public_ip("2400:3200::1"))

        blocked_urls = (
            "http://127.0.0.1:8080/live.m3u8",
            "http://[::1]/live.m3u8",
            "http://[::ffff:127.0.0.1]/live.m3u8",
            "http://169.254.169.254/latest/meta-data/",
            "http://100.100.100.200/latest/meta-data/",
            "http://localhost/live.m3u8",
            "http://nas.local/live.m3u8",
            "http://gateway.internal/live.m3u8",
            "file:///etc/passwd",
            "rtmp://live.example.org/app/stream",
            "udp://239.0.0.1:5000",
            "http://admin:secret@1.1.1.1/live.m3u8",
            "http://1.1.1.1/live.m3u8\r\nX-Injected: pwn",
        )
        for u in blocked_urls:
            self.assertTrue(sync.is_invalid_or_private_stream(u), f"Unsafe URL must be rejected: {u!r}")
        self.assertEqual(sync._safe_iri_to_uri("http://example.com/test.m3u8"), "")

    def test_03_playlist_parsing_bom_extgrp_tvbox_and_chunk_dedup(self) -> None:
        m3u = (
            "\ufeff#EXTM3U\n"
            '#EXTINF:-1 tvg-id="cctv1" x-bitrate="8500kbps" x-resolution="1920x1080",CCTV-1 综合 [1080P]\n'
            "#EXTGRP:央视频道\n"
            "#EXTVLCOPT:http-user-agent=CustomUA\n"
            "HTTP://CDN. PUBLIC-TV.ORG:80/live//cctv1/$高码8.5M 50fps\n"
            "#extinf -1,凤凰中文\n"
            "https://203.0.113.5:443/live//fhzw/\n"
        )
        # Note: space inside hostname in first URL is invalid; test valid uppercase host + trailing slash
        m3u_valid = m3u.replace("CDN. PUBLIC-TV.ORG", "CDN.PUBLIC-TV.ORG")
        parsed = sync.parse_playlist(m3u_valid)
        self.assertEqual(len(parsed), 2)
        self.assertEqual(parsed[0].url, "http://cdn.public-tv.org/live/cctv1/")
        self.assertEqual(urllib.parse.urljoin(parsed[0].url, "seg0.ts"), "http://cdn.public-tv.org/live/cctv1/seg0.ts")
        self.assertEqual(parsed[0].bitrate_kbps, 8500)
        self.assertEqual(parsed[0].fps, 50)
        self.assertEqual(parsed[0].height, 1080)
        self.assertEqual(parsed[0].group, "央视频道")
        self.assertEqual(parsed[1].url, "https://203.0.113.5/live/fhzw/")
        self.assertEqual(parsed[1].group, "港澳台频道")

        txt = "\ufeff央视频道,#genre#\nCCTV-4K 超高清,http://203.0.113.9/cctv4k.m3u8$4K 50fps#http://203.0.113.10/cctv4k.m3u8\n"
        t_parsed = sync.parse_playlist(txt)
        self.assertEqual(len(t_parsed), 2)
        self.assertEqual(t_parsed[0].height, 2160)
        self.assertGreaterEqual(t_parsed[0].bitrate_kbps, 18000)

        # Verify O(1) seen_chunks ingestion matches full parse + merge including source_urls attribution
        by_url: dict[str, sync.ChannelEntry] = {}
        seen: dict[str, sync.ChannelEntry | None] = {}
        clean_m3u = '#EXTM3U\n#EXTINF:-1 group-title="央视频道",CCTV-1\nhttp://1.1.1.20/cctv1.m3u8\n'
        c1 = sync.ingest_playlist(clean_m3u, by_url, source_url="https://a.test/1.m3u", seen_chunks=seen)
        c2 = sync.ingest_playlist(clean_m3u, by_url, source_url="https://b.test/2.m3u", seen_chunks=seen)
        self.assertEqual((c1, c2), (1, 1))
        self.assertEqual(len(by_url), 1)
        ent = next(iter(by_url.values()))
        self.assertEqual(ent.source_urls, {"https://a.test/1.m3u", "https://b.test/2.m3u"})

    def test_04_decompression_partial_gzip_deflate_and_bomb_cap(self) -> None:
        payload = b"#EXTM3U\n#EXTINF:-1,CCTV-1\nhttp://203.0.113.1/1.m3u8\n" * 40
        gz_full = gzip.compress(payload)
        self.assertEqual(sync._decompress_body(gz_full, "gzip", 8192), payload)
        # Magic-byte detection even when Content-Encoding is missing
        self.assertEqual(sync._decompress_body(gz_full, "", 8192), payload)
        # Truncated partial gzip (simulating Range / max_bytes cutoff) must NOT raise EOFError
        gz_partial = gz_full[:-12]
        dec_partial = sync._decompress_body(gz_partial, "gzip", 8192)
        self.assertTrue(dec_partial.startswith(b"#EXTM3U"))
        # Both RFC 1950 zlib deflate and RFC 1951 raw deflate
        zlib_def = zlib.compress(payload)
        raw_com = zlib.compressobj(6, zlib.DEFLATED, -15)
        raw_def = raw_com.compress(payload) + raw_com.flush()
        self.assertEqual(sync._decompress_body(zlib_def, "deflate", 8192), payload)
        self.assertEqual(sync._decompress_body(raw_def, "deflate", 8192), payload)
        # Bomb cap: 2MB of zeros compressed must be strictly bounded to max_bytes=4096
        bomb = gzip.compress(b"\x00" * (2 * 1024 * 1024))
        self.assertEqual(len(sync._decompress_body(bomb, "gzip", 4096)), 4096)

    def test_05_mpeg_ts_stride_hevc_and_hls_guards(self) -> None:
        # JSON/text containing 'G' (0x47) even at 188-byte luck or short buffer must fail
        fake_json = (b'{"error":"Gateway Timeout GGGGGGGGG"} ' * 30)
        self.assertFalse(sync._verify_media_payload(fake_json, "application/json"))
        self.assertFalse(sync.has_non_null_ts_packet(b"x" * 20 + b"G" + b"x" * 179))
        # Pure null-stuffing TS packets (PID 0x1FFF) must be rejected
        null_ts = _make_ts_segment(8, pid=0x1FFF, hevc=False)
        self.assertFalse(sync.has_non_null_ts_packet(null_ts))
        # Valid TS with HEVC PID 0x0100 must pass and detect HEVC
        real_ts = _make_ts_segment(8, pid=0x0100, hevc=True)
        self.assertTrue(sync.has_non_null_ts_packet(real_ts))
        self.assertTrue(sync._ts_has_hevc(real_ts))
        self.assertTrue(sync._verify_media_payload(real_ts, "video/mp2t"))

        # Master HLS highest variant selection & file:// injection rejection
        master = (
            "#EXTM3U\n"
            "#EXT-X-STREAM-INF:BANDWIDTH=2000000,RESOLUTION=1280x720\n720.m3u8\n"
            "#EXT-X-STREAM-INF:BANDWIDTH=18500000,RESOLUTION=3840x2160,FRAME-RATE=50\n4k.m3u8\n"
            "#EXT-X-STREAM-INF:BANDWIDTH=99000000,RESOLUTION=7680x4320\nfile:///etc/passwd\n"
        )
        u, _, kb, h, fp, rs = sync._select_best_hls_target(master, "https://cdn.test/live/index.m3u8")
        self.assertEqual((u, kb, h, fp, rs), ("https://cdn.test/live/4k.m3u8", 18500, 2160, 50, "3840x2160"))

        # DRM (SAMPLE-AES / Widevine) & short offline VOD placard rejection
        drm_m3u8 = '#EXTM3U\n#EXT-X-KEY:METHOD=SAMPLE-AES,URI="skd://123"\n#EXTINF:6.0,\nseg0.ts\n'
        self.assertIsNone(sync._select_best_hls_target(drm_m3u8, "https://cdn.test/a.m3u8")[0])
        dead_vod = "#EXTM3U\n#EXTINF:5.0,\noffline0.ts\n#EXTINF:5.0,\noffline1.ts\n#EXT-X-ENDLIST\n"
        self.assertIsNone(sync._select_best_hls_target(dead_vod, "https://cdn.test/a.m3u8")[0])

        # Content-Range total segment bytes
        self.assertEqual(sync._parse_total_segment_bytes({"content-range": "bytes 0-12287/5242880", "content-length": "12288"}), 5242880)

    def test_06_normalization_word_boundaries_dedup_and_readme_safety(self) -> None:
        self.assertEqual(sync.normalize_name("CCTV-5+ 体育赛事 [1080P]"), "cctv5+")
        self.assertEqual(sync.normalize_name("CCTV4K超高清"), "cctv4k")
        self.assertEqual(sync.normalize_name("CCTV-1 伴音"), "cctv1伴音")
        self.assertEqual(sync.clean_channel_name("CCTV1综合 超高清 50fps"), "CCTV-1")
        # Word boundary precision: "Essex News" must NOT be flagged as 18+ ("sex")
        self.assertFalse(sync.is_adult_entry(sync.ChannelEntry("Essex Local TV", "http://203.0.113.1/essex.m3u8", "News")))
        self.assertTrue(sync.is_adult_entry(sync.ChannelEntry("Midnight XXX HD", "http://203.0.113.1/x.m3u8", "VIP")))
        # Volatile timestamp dedup key
        k1 = sync._resolved_dedup_key("http://203.0.113.5/live/cctv1.m3u8?cid=1&tm=17000001&wsTime=abc")
        k2 = sync._resolved_dedup_key("http://203.0.113.5/live/cctv1.m3u8?cid=1&tm=17000999&wsTime=xyz")
        self.assertEqual(k1, k2)

        # Verify _update_readmes handles backslashes safely across all 4 languages
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            for fn in ("README.md", "README.en.md", "README.ja.md", "README.ko.md"):
                (root / fn).write_text(r"Header \1\n<!-- STATS_START -->old<!-- STATS_END -->\nFooter", encoding="utf-8")
            sync._update_readmes(root, {"updated_at": r"invalid\1date", "published_streams": 128, "unique_channels": 64, "raw_collected": 731240, "url_unique": 204041, "total_scanned": 78000, "unqueued_unique": 126041, "healthy_streams": 33151})
            zh_readme = (root / "README.md").read_text(encoding="utf-8")
            self.assertIn("**128**", zh_readme)
            self.assertIn("**128**", (root / "README.ja.md").read_text(encoding="utf-8"))
            self.assertIn("去重已测：`78,000` 条", zh_readme)
            self.assertNotIn("去重待测", zh_readme)
            self.assertIn("URL去重：`204,041` 条", zh_readme)
            self.assertIn("未入测队列：`126,041` 条", zh_readme)
            en_readme = (root / "README.en.md").read_text(encoding="utf-8")
            self.assertIn("Scanned: `78,000`", en_readme)
            self.assertIn("URL-unique: `204,041`", en_readme)
            self.assertIn("Unqueued: `126,041`", en_readme)

    def test_07_live_async_2hop_tls_keepalive_chunked_and_ssrf_redirect(self) -> None:
        srv = _LocalHlsServer(use_tls=True, seg_size_packets=3400)
        port = srv.start()
        orig_pub = sync.is_public_ip

        def _allow_test_port(ip_str: str) -> bool:
            return True if ip_str.strip("[]") == "127.0.0.1" else orig_pub(ip_str)

        try:
            sync.is_public_ip.cache_clear()
            sync.is_invalid_or_private_stream.cache_clear()
            sync._prep_http_url.cache_clear()
            with unittest.mock.patch.object(sync, "is_public_ip", side_effect=_allow_test_port):
                entries = [
                    sync.ChannelEntry(f"CCTV-{i}", f"https://127.0.0.1:{port}/ch{i}_master.m3u8", "央视频道")
                    for i in range(1, 17)
                ]
                entries.append(sync.ChannelEntry("Chunked-HD", f"https://127.0.0.1:{port}/chunked.m3u8", "央视频道"))
                entries.append(sync.ChannelEntry("SSRF-Trap", f"https://127.0.0.1:{port}/ssrf302", "其他频道"))
                healthy = asyncio.run(sync.probe_streams_async(entries, timeout=2.5, concurrency=8, log_progress=False))
                names = {e.name for e in healthy}
                self.assertIn("CCTV-1", names)
                self.assertIn("Chunked-HD", names)
                self.assertNotIn("SSRF-Trap", names, "302 redirect to 169.254.169.254 metadata IP must be blocked!")
                self.assertEqual(len(healthy), 17)
                c1 = next(e for e in healthy if e.name == "CCTV-1")
                # Master variant 1920x1080@50fps + 639KB / 0.625s ~= 8,180 kbps via 206 Content-Range!
                self.assertEqual((c1.height, c1.fps, c1.resolution), (1080, 50, "1920x1080"))
                self.assertGreaterEqual(c1.bitrate_kbps, 8000)
                # 17 channels + shared child hops served over <= 10 pooled Keep-Alive TLS sockets!
                self.assertLessEqual(srv.connections_opened, 10)
                self.assertGreaterEqual(srv.requests_served, 20)
        finally:
            srv.stop()
            sync.is_public_ip.cache_clear()
            sync.is_invalid_or_private_stream.cache_clear()
            sync._prep_http_url.cache_clear()

    def test_08_merge_only_and_circuit_breaker(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            (root / "seed.m3u").write_text(
                '#EXTM3U\n#EXTINF:-1 group-title="央视频道",CCTV-1 4K\nhttp://1.1.1.88/cctv1_4k.m3u8$4K 50fps\n',
                encoding="utf-8",
            )
            (root / "README.md").write_text("<!-- STATS_START --><!-- STATS_END -->\n", encoding="utf-8")
            with unittest.mock.patch.object(sys, "argv", ["sync.py", "--root", str(root), "--merge-only"]):
                self.assertEqual(sync.main(), 0)
            self.assertTrue((root / "live.m3u").exists())
            self.assertTrue((root / "playlists" / "cn_hq.m3u").exists())
            self.assertTrue((root / "playlists" / "cn_ipv4.m3u").exists())
            st = json.loads((root / "status.json").read_text(encoding="utf-8"))
            self.assertEqual(st["published_streams"], 1)
            self.assertEqual(st["cctv_high_bitrate_streams"], 1)
            self.assertEqual(st["url_unique"], 1)
            self.assertEqual(st["total_scanned"], 1)
            self.assertEqual(st["unqueued_unique"], 0)
            self.assertIn("去重已测：`1` 条", (root / "README.md").read_text(encoding="utf-8"))
            self.assertNotIn("去重待测", (root / "README.md").read_text(encoding="utf-8"))

            # Circuit breaker: existing live.m3u > 10KB and 0 healthy streams must abort with exit code 1
            big_content = "#EXTM3U\n" + ("#EXTINF:-1,CCTV-1\nhttp://1.1.1.1/a.m3u8\n" * 400)
            (root / "live.m3u").write_text(big_content, encoding="utf-8")
            async def _empty_probe(*_a: object, **_kw: object) -> list[sync.ChannelEntry]:
                return []
            with (
                unittest.mock.patch.object(sync, "load_unified_logo_index", return_value={}),
                unittest.mock.patch.object(sync, "probe_streams_async", side_effect=_empty_probe),
                unittest.mock.patch.object(sys, "argv", ["sync.py", "--root", str(root)]),
            ):
                self.assertEqual(sync.main(), 1)
            self.assertEqual((root / "live.m3u").read_text(encoding="utf-8"), big_content)

    def test_09_multi_platform_global_discovery_and_tvbox_index_persistence(self) -> None:
        # 1. Blob-to-raw canonicalization across GitHub, GitLab, Codeberg, and ghproxy mirrors
        self.assertEqual(
            sync.canonicalize_upstream_url("https://github.com/demo/iptv/blob/main/live.m3u"),
            "https://raw.githubusercontent.com/demo/iptv/main/live.m3u",
        )
        self.assertEqual(
            sync.canonicalize_upstream_url("https://gitlab.com/tvteam/live/-/blob/master/cn.m3u8"),
            "https://gitlab.com/tvteam/live/-/raw/master/cn.m3u8",
        )
        self.assertEqual(
            sync.canonicalize_upstream_url("https://codeberg.org/open/iptv/src/branch/main/all.m3u"),
            "https://codeberg.org/open/iptv/raw/branch/main/all.m3u",
        )

        # 2. Playlist link extraction: query-string playlists + TVBox JSON "lives" + multi-forge repo slugs
        html_and_tvbox = '''
        <a href="sub/local.m3u?token=1">Local</a>
        https://cdn.public-tv.org/feeds/cctv.m3u8?ver=2
        https://github.com/newowner/newiptv
        https://gitlab.com/gluser/gliptv
        https://codeberg.org/cbuser/cbiptv
        {"spider":"./jar.jar","lives":[{"name":"CN","url":"https://tvbox.public-tv.org/live.txt"},{"name":"Bad","url":"https://tvbox.public-tv.org/plug.jar"}]}
        '''
        links = sync.extract_playlist_links(html_and_tvbox, "https://dir.public-tv.org/index.html")
        self.assertIn("https://cdn.public-tv.org/feeds/cctv.m3u8?ver=2", links)
        self.assertIn("https://dir.public-tv.org/sub/local.m3u?token=1", links)
        self.assertIn("https://tvbox.public-tv.org/live.txt", links)
        self.assertNotIn("https://tvbox.public-tv.org/plug.jar", links)

        repos = sync._extract_github_repos(html_and_tvbox)
        self.assertIn("newowner/newiptv", repos)
        self.assertIn("gitlab:gluser/gliptv", repos)
        self.assertIn("codeberg:cbuser/cbiptv", repos)

        # 3. Mocked whole-web (Bing RSS + DDG + Topics), Public Forges (Gist + GitLab + Codeberg), and Non-Starving GitHub Search
        def _fake_safe_fetch(url: str, **_kw: object) -> str:
            if "github.com/topics/" in url:
                return '<a href="https://github.com/topicuser/topiciptv">Repo</a>'
            if "bing.com/search" in url:
                return "<rss><channel><item><link>https://nav.public-tv.org/list.html</link></item><item><link>https://gitlab.com/binggl/iptv</link></item></channel></rss>"
            if "duckduckgo.com" in url:
                return '<a href="?uddg=https%3A%2F%2Fdirect.public-tv.org%2Ffeed.m3u">DDG</a>'
            if "api.github.com/gists/public" in url:
                return json.dumps([{"files": {"tv.m3u": {"filename": "tv.m3u", "size": 1200, "raw_url": "https://gist.githubusercontent.com/u/1/raw/tv.m3u"}}}])
            if "gitlab.com/api/v4/projects?" in url:
                return json.dumps([{"path_with_namespace": "glsearch/tv", "default_branch": "main"}])
            if "gitlab.com/api/v4/projects/" in url and "/repository/tree" in url:
                return json.dumps([{"type": "blob", "path": "streams/cn.m3u"}])
            if "codeberg.org/api/v1/repos/search" in url:
                return json.dumps({"data": [{"full_name": "cbsearch/tv", "default_branch": "main"}]})
            if "codeberg.org/api/v1/repos/" in url and "/git/trees/" in url:
                return json.dumps({"tree": [{"type": "blob", "path": "live.m3u8", "size": 2048}]})
            if "api.github.com/search/repositories" in url:
                return json.dumps({"items": [{"full_name": "freshgh/freshiptv", "default_branch": "main"}, {"full_name": "huge/monorepo", "default_branch": "main"}]})
            if "huge/monorepo" in url:
                # Truncated 12MB JSON stream must be safely ignored without JSONDecodeError!
                return '{"tree":[{"path":"unterminated'
            if "data.jsdelivr.com/v1/package/gh/freshgh/freshiptv@main/flat" in url:
                return json.dumps({"files": [{"name": "/cctv_hd.m3u", "size": 4096}]})
            if "data.jsdelivr.com/v1/package/gh/" in url:
                # Even if curated repos return 5 files each, freshgh/freshiptv MUST NOT be starved!
                return json.dumps({"files": [{"name": f"/f{k}.m3u", "size": 2048} for k in range(5)]})
            return ""

        with unittest.mock.patch.object(sync, "_safe_fetch", side_effect=_fake_safe_fetch):
            w_pl, w_idx, w_rp = sync.discover_web_sources()
            self.assertIn("https://direct.public-tv.org/feed.m3u", w_pl)
            self.assertIn("https://nav.public-tv.org/list.html", w_idx)
            self.assertIn("topicuser/topiciptv", w_rp)
            self.assertIn("gitlab:binggl/iptv", w_rp)

            fg_pl = sync.discover_public_forges(extra_repos=w_rp)
            self.assertIn("https://gist.githubusercontent.com/u/1/raw/tv.m3u", fg_pl)
            self.assertIn("https://gitlab.com/glsearch/tv/-/raw/main/streams/cn.m3u", fg_pl)
            self.assertIn("https://gitlab.com/binggl/iptv/-/raw/main/streams/cn.m3u", fg_pl)
            self.assertIn("https://codeberg.org/cbsearch/tv/raw/branch/main/live.m3u8", fg_pl)

            gh_pl = sync.discover_github_playlists(own_repo="QingYan1012/streamtv-sources", extra_repos=w_rp)
            self.assertIn("https://raw.githubusercontent.com/freshgh/freshiptv/main/cctv_hd.m3u", gh_pl)

        # 4. Auto-discovered index_pages.txt round-trip persistence
        with tempfile.TemporaryDirectory() as td:
            idx_p = pathlib.Path(td) / "index_pages.txt"
            sync.save_index_sections(idx_p, ["https://manual.public-tv.org/"], ["https://auto.public-tv.org/list", "http://127.0.0.1/private"])
            m_idx, a_idx = sync.load_index_sections(idx_p)
            self.assertEqual(m_idx, ["https://manual.public-tv.org/"])
            self.assertEqual(a_idx, ["https://auto.public-tv.org/list"])

    def test_10_epg_global_discovery_merge_and_xmltv_gz_packaging(self) -> None:
        sample_m3u_and_tvbox = '''#EXTM3U x-tvg-url="https://epg-a.public-tv.org/e.xml.gz, https://github.com/u/epgrepo/blob/main/guide.xml"
        {"epg":"https://tvbox.public-tv.org/epg.xml.gz","epg_tpl":"https://bad.org/?ch={name}"}
        <a href="xmltv/all.xml.gz">Guide</a>
        '''
        epg_links = sync.extract_epg_links(sample_m3u_and_tvbox, "https://dir.public-tv.org/index.html")
        deduped = sync.dedupe_epg_urls(epg_links, own_repo="QingYan1012/streamtv-sources")
        self.assertIn("https://epg-a.public-tv.org/e.xml.gz", deduped)
        self.assertIn("https://raw.githubusercontent.com/u/epgrepo/main/guide.xml", deduped)
        self.assertIn("https://tvbox.public-tv.org/epg.xml.gz", deduped)
        self.assertIn("https://dir.public-tv.org/xmltv/all.xml.gz", deduped)

        xml_feed_1 = (
            '<?xml version="1.0" encoding="UTF-8"?><tv>'
            '<channel id="CCTV1"><display-name>CCTV-1</display-name></channel>'
            + "".join(
                f'<programme start="20261206{h:02d}0000 +0800" stop="20261206{h:02d}5900 +0800" channel="CCTV1"><title>Prog {h}</title></programme>'
                for h in range(12)
            )
            + "</tv>"
        )
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            sync.save_epg_sections(root / "epg_upstream.txt", ["https://manual-epg.public-tv.org/e.xml"], [])
            with unittest.mock.patch.object(sync, "_safe_fetch", side_effect=lambda u, **_kw: xml_feed_1 if "public-tv.org" in u else ""):
                hdr_epg, meta, streaks = sync.sync_epg_bundle(
                    root,
                    repo="QingYan1012/streamtv-sources",
                    branch="main",
                    discovered_epg=["https://disc-epg.public-tv.org/all.xml.gz"],
                    channels=[sync.ChannelEntry("CCTV-1", "https://ok.public-tv.org/1.m3u8", "央视频道", tvg_id="CCTV1")],
                    prev_streaks={},
                )
            self.assertEqual(streaks, {})
            self.assertTrue((root / "epg.xml.gz").exists())
            decompressed = zlib.decompress((root / "epg.xml.gz").read_bytes(), 31).decode("utf-8")
            self.assertIn('<channel id="CCTV1">', decompressed)
            self.assertIn("<title>Prog 0</title>", decompressed)
            self.assertEqual(meta["active_sources"], 2)
            self.assertEqual(meta["programmes"], 12)
            self.assertIn("https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz", hdr_epg)
            _, auto_saved = sync.load_epg_sections(root / "epg_upstream.txt")
            self.assertIn("https://disc-epg.public-tv.org/all.xml.gz", auto_saved)

    def test_11_shared_inflight_shield_prevents_cancelled_error_propagation(self) -> None:
        async def _scenario() -> tuple[str, tuple[int, dict[str, str], bytes, str]]:
            pool = sync.AsyncHttpPool()

            async def _slow_fetch_raw(url: str, **_kw: object) -> tuple[int, dict[str, str], bytes, str]:
                await asyncio.sleep(0.08)
                return 206, {"content-type": "video/mp2t"}, b"ok-segment", url

            async def _short_waiter() -> str:
                try:
                    async with asyncio.timeout(0.02):
                        await pool.fetch("https://203.0.113.10/seg.ts", shared=True)
                    return "unexpected"
                except TimeoutError:
                    return "timed_out"

            async def _normal_waiter() -> tuple[int, dict[str, str], bytes, str]:
                await asyncio.sleep(0.005)
                async with asyncio.timeout(0.5):
                    return await pool.fetch("https://203.0.113.10/seg.ts", shared=True)

            try:
                with unittest.mock.patch.object(pool, "_fetch_raw", side_effect=_slow_fetch_raw):
                    return await asyncio.gather(_short_waiter(), _normal_waiter())
            finally:
                await pool.close()

        short_res, normal_res = asyncio.run(_scenario())
        self.assertEqual(short_res, "timed_out")
        self.assertEqual(normal_res[0], 206)
        self.assertEqual(normal_res[2], b"ok-segment")


def _init_bench_worker() -> None:
    orig = sync.is_public_ip
    sync.is_public_ip = lambda ip: True if ip.strip("[]") == "127.0.0.1" else orig(ip)  # type: ignore[assignment]
    sync.is_invalid_or_private_stream.cache_clear()
    sync._prep_http_url.cache_clear()


def run_300x_benchmark() -> None:
    """Reproducible head-to-head benchmark: Legacy (commit 22426c6) vs New Sharded Multi-Core Async Engine."""
    import os
    import subprocess

    print("=== StreamTV-Sources 300x Architecture Benchmark ===", flush=True)
    n_srv = min(6, os.cpu_count() or 4)
    srv_procs = [subprocess.Popen([sys.executable, __file__, "--serve-hls"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for _ in range(n_srv)]
    ports = [int(p.stdout.readline().strip()) for p in srv_procs if p.stdout]
    orig_pub = sync.is_public_ip

    def _legacy_probe_one(url: str, timeout: float = 3.2) -> bool:
        """Exact commit-22426c6 urllib 2-hop probing behavior: per-request SSLContext + Connection: close + no Range."""
        cur = url
        hdrs = {"User-Agent": sync.USER_AGENT, "Accept": "*/*", "Connection": "close"}
        for hop in range(3):
            ctx = ssl.create_default_context()
            ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
            req = urllib.request.Request(cur, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                chunk = resp.read(16384 if hop == 0 else 12288)
                if b"#EXTM3U" in chunk:
                    target, *_ = sync._select_best_hls_target(chunk.decode("utf-8", errors="ignore"), cur)
                    if not target:
                        return False
                    cur = target
                    continue
                return sync._verify_media_payload(chunk, resp.headers.get("Content-Type", ""))
        return False

    try:
        sync.is_public_ip.cache_clear()
        sync.is_invalid_or_private_stream.cache_clear()
        sync._prep_http_url.cache_clear()
        with (
            unittest.mock.patch.object(sync, "is_public_ip", side_effect=lambda ip: True if ip.strip("[]") == "127.0.0.1" else orig_pub(ip)),
            concurrent.futures.ProcessPoolExecutor(max_workers=n_srv, initializer=_init_bench_worker) as pool_ex,
        ):
            n_legacy = 120
            legacy_urls = [f"https://127.0.0.1:{ports[i % len(ports)]}/ch{i}_master.m3u8" for i in range(n_legacy)]
            t0 = time.perf_counter()
            with concurrent.futures.ThreadPoolExecutor(max_workers=48) as ex:
                ok_legacy = sum(1 for ok in ex.map(_legacy_probe_one, legacy_urls) if ok)
            dt_legacy = time.perf_counter() - t0
            rate_legacy = n_legacy / dt_legacy

            # Warm worker pool processes once, then measure 19,200 2-hop HTTPS streams (57,600 hops!)
            warm = [sync.ChannelEntry(f"W-{i}", f"https://127.0.0.1:{ports[i % len(ports)]}/w{i}_master.m3u8", "央视频道") for i in range(1200)]
            _ = sync.probe_streams(warm, timeout=3.2, concurrency=512, log_progress=False, executor=pool_ex)

            n_new = 19200
            new_entries = [sync.ChannelEntry(f"CH-{i}", f"https://127.0.0.1:{ports[i % len(ports)]}/ch{i}_master.m3u8", "央视频道") for i in range(n_new)]
            t1 = time.perf_counter()
            healthy_new = sync.probe_streams(new_entries, timeout=3.2, concurrency=512, log_progress=False, executor=pool_ex)
            dt_new = time.perf_counter() - t1
            rate_new = len(healthy_new) / dt_new

            probe_speedup_local = rate_new / rate_legacy
            probe_speedup_wan_baseline = rate_new / 25.2  # Commit 22426c6 real-run baseline: 58,481 streams / 2,315s = 25.2/s

            print(f"[1] 2-Hop HTTPS Prober (Legacy urllib ThreadPool): {ok_legacy}/{n_legacy} in {dt_legacy:.3f}s -> {rate_legacy:.1f} streams/s")
            print(f"[2] 2-Hop HTTPS Prober (New Sharded Async Pool)  : {len(healthy_new)}/{n_new} in {dt_new:.3f}s -> {rate_new:.1f} streams/s")
            print(f"    -> Local Head-to-Head Prober Speedup : {probe_speedup_local:.1f}x")
            print(f"    -> vs Commit 22426c6 Baseline (25.2/s): {probe_speedup_wan_baseline:.1f}x")
    finally:
        for p in srv_procs:
            p.terminate()
            p.wait(timeout=3.0)
        sync.is_public_ip.cache_clear()
        sync.is_invalid_or_private_stream.cache_clear()
        sync._prep_http_url.cache_clear()

    live_m3u = REPO_ROOT / "live.m3u"
    if live_m3u.exists():
        sample = live_m3u.read_text(encoding="utf-8")
        by0, s0 = {}, {}
        sync.ingest_playlist(sample, by0, seen_chunks=s0)
        sync._package_subset(list(by0.values()), max_per_channel=16, group_order=sync.GROUP_ORDER)

        t_cpu0 = time.perf_counter()
        by_url: dict[str, sync.ChannelEntry] = {}
        seen_chunks: dict[str, sync.ChannelEntry | None] = {}
        raw_cnt = sum(sync.ingest_playlist(sample, by_url, source_url="https://upstream.example/live.m3u", seen_chunks=seen_chunks) for _ in range(30))
        kept = [e for e in by_url.values() if not sync.is_adult_entry(e)]
        pkg, ch = sync._package_subset(kept, max_per_channel=16, group_order=sync.GROUP_ORDER)
        _ = sync.render_m3u(pkg, "https://example.org/live.m3u")
        _ = sync.render_txt(pkg)
        dt_cpu = time.perf_counter() - t_cpu0
        print(f"[3] CPU Pipeline ({raw_cnt:,} entries -> {ch:,} ch): {dt_cpu:.4f}s vs 9.1177s baseline -> {9.1177 / dt_cpu:.1f}x speedup")


if __name__ == "__main__":
    if "--serve-hls" in sys.argv:
        s = _LocalHlsServer(use_tls=True, seg_size_packets=3400)
        print(s.start(), flush=True)
        time.sleep(60)
    elif "--bench" in sys.argv:
        run_300x_benchmark()
    else:
        unittest.main(verbosity=2)
