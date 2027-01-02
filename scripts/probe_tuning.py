"""Time limits and evidence for the two probe locations."""
from collections import Counter
import json


def scan_seconds(request, now):
    # Never consume the upload/decode margin, including for a delayed pickup.
    end = request.get("return_by") or request["time"]+1660
    if request.get("slot"):
        end = min(end, request["slot"]-110)
    return int(min(2100, end-now-205))


def defer_host(losses,tier,url):
    if tier==0 or losses<12:
        return False
    import hashlib
    return hashlib.blake2s(url.encode(),digest_size=1).digest()[0] % 4 != 0


def next_width(ceiling, speed, reason, signals, n, hits):
    if reason in ("network", "timeout", "anomaly"):
        return max(ceiling//2, min(speed, 3*ceiling//4))
    if n >= 128 and hits >= n*.35 and sum(signals.get(k,0) for k in ("timeout","network","dns","tls")) <= .18*n:
        return min(ceiling,speed+max(1,ceiling//16))
    return min(ceiling,speed)


def uncovered(root, now):
    def records(region):
        p=root/"playlists"/(".quality-"+region+".json")
        data=json.loads(p.read_bytes()) if p.is_file() else {}
        mask=sum(1<<i for i,t in enumerate(data.get("times",[])[:128]) if 0<=now-t<=7*86400)
        return data.get("routes",{}),mask
    cn,local = records("domestic")
    overseas,remote = records("overseas")
    return {uid for uid,(checked,passed) in overseas.items()
            if passed & checked & remote & 1 and not (cn.get(uid,(0,0))[0] & local)}


class Hosts:
    """Per-partition host memory. Keep first attempts and independent retries at full timeout."""
    def __init__(self):
        self.rows = {}
        self.adjustments = Counter()

    def timeout(self, host, base, tier):
        n,success,latency,slow = self.rows.get(host,(0,0,0,0))
        if n >= 6 and success >= n*.85 and 0 < latency < 550:
            self.adjustments["fast"] += 1
            return min(base,max(2.0,base*.85))
        if n>=12 and not success and slow>=n*.8:
            self.adjustments["slow_backup"] += 1
            return min(base,max(1.8,base*.75))
        if tier==2 and n>=6 and slow>=n*.6:
            self.adjustments["slow_backup"] += 1
            return min(base,max(1.8,base*.7))
        return base

    def observe(self, host, latency, ok, elapsed):
        n,success,avg,slow = self.rows.get(host,(0,0,0,0))
        if n>=32:
            n,success,slow = n//2,success//2,slow//2
        if ok and latency:
            avg = .75*avg+.25*latency if avg else latency
        self.rows[host] = n+1,success+int(ok),avg,slow+int(not ok and elapsed>=1.8)


def stratified(rows, hits, classify):
    # Round-robin across channel classes, spreading samples across each class.
    groups = {}
    for hit in hits:
        groups.setdefault(classify(rows[hit[0]]),[]).append(hit)
    sizes = Counter()
    for n in range(100):
        for key, values in groups.items():
            if n<len(values) and sum(sizes.values())<100:
                sizes[key]+=1
    return [values[i*len(values)//sizes[key]] for key,values in groups.items()
            for i in range(sizes[key])]


def activity_stats(events):
    if not events:
        return {}
    events.sort()
    first = last = events[0][0]
    current = peak = area = 0
    for stamp, change in events:
        area += current*(stamp-last)
        last = stamp
        current += change
        peak = max(peak,current)
    return dict(peak=peak, mean_x100=round(100*area/max(1,last-first)))


def mainland_exit():
    # Same direct transport as media requests. Discard the response and retain only the verdict.
    import urllib.request
    import re
    try:
        direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with direct.open("https://www.cloudflare.com/cdn-cgi/trace",timeout=4) as response:
            found = re.search(rb"(?m)^loc=([A-Z]{2})\s*$",response.read(4096))
            if found:
                return "cn" if found[1]==b"CN" else "outside"
    except OSError:
        pass
    return "unknown"


def public_tuning(data):
    # Publish numeric telemetry only. The private relay is not a source of public text.
    if not isinstance(data,dict):
        return {}
    def number(x):
        return type(x) is int and 0 <= x <= 120000
    result = {k:data[k] for k in ("initial","ceiling","seconds") if number(data.get(k))}
    for key,allowed in (("feedback",("clear","steady","small","anomaly","network","timeout")),
                        ("host_adjustments",("slow_backup","fast","deferred","network_refused","network_reset","network_unreachable","network_other")),
                        ("strata",("cctv","local","satellite","other"))):
        group = data.get(key)
        if isinstance(group,dict):
            result[key] = {k:group[k] for k in allowed if number(group.get(k))}
    for k,cap in (("peak",64),("mean_x100",6400)):
        if number(data.get(k)) and data[k]<=cap:
            result[k]=data[k]
    if data.get("exit") in ("cn","outside","unknown"):
        result["exit"]=data["exit"]
    if data.get("version")==7:
        result["version"]=7
    for field,keys in (("network",("dns_total","dns_ok","dns_cached","dns_recovered","dns_timeout",
                                  "tcp_total","tcp_ok","tls_total","tls_ok","host_deferred","host_trial",
                                  "host_recovered","extra_channels")),
                       ("relay",("default_total","default_ok","direct_total","direct_ok","default_ms",
                                 "direct_ms","recovered","timeouts"))):
        values=data.get(field)
        if isinstance(values,dict):
            result[field]={k:values[k] for k in keys if type(values.get(k)) is int and 0<=values[k]<=2000000}
    rescue = data.get("rescue")
    if isinstance(rescue,dict):
        result["rescue"] = {k:rescue[k] for k in ("triggered","checked","recovered","additional","retries")
                            if number(rescue.get(k))}
    widths=data.get("workers_by_partition")
    if isinstance(widths,list):
        result["workers_by_partition"] = [[v for v in w[:256] if number(v) and v<=64]
                                            for w in widths[:4] if isinstance(w,list)]
    return result
