"""Bounded IPv6 diagnostics and release-scoped playlist retention."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import errno
import ipaddress
import json
import os
from pathlib import Path
import socket
import time
from urllib.parse import urlsplit

import channel_guard


def network():
    # Linux runner diagnostics only. Never persist interface names or addresses.
    result={"stack":socket.has_ipv6}
    try:
        rows=[s.split() for s in Path("/proc/net/if_inet6").read_text().splitlines()]
        result["interfaces"]=len({r[-1] for r in rows if r[-1]!="lo"})
        result["global_addresses"]=sum(ipaddress.IPv6Address(int(r[0],16)).is_global for r in rows)
        routes=Path("/proc/net/ipv6_route").read_text().splitlines()
        result["default_route"]=any(r[1]=="00" and r[-1]!="lo" and int(r[8],16)&1
                                    and not int(r[8],16)&0x200 for r in map(str.split,routes))
    except (OSError,ValueError,IndexError):
        pass
    return result


def connect(target):
    try:
        with socket.create_connection(target,timeout=2.3):
            return "ok"
    except TimeoutError:
        return "timeout"
    except socket.gaierror:
        return "dns"
    except OSError as exc:
        return {errno.ENETUNREACH:"no_route",errno.EHOSTUNREACH:"unreachable",
                errno.EAFNOSUPPORT:"unsupported",errno.ECONNREFUSED:"refused",
                errno.EACCES:"denied",errno.EADDRNOTAVAIL:"no_address"}.get(exc.errno,"other")


def parallel(targets):
    with ThreadPoolExecutor(max_workers=12) as pool:
        return list(pool.map(connect,targets))


def sample(direct):
    # Only the actual published candidate endpoints, spread across ports and hosts.
    ports=defaultdict(list)
    seen=set()
    for e in direct:
        u=urlsplit(e.url)
        try:
            target=(u.hostname,u.port or (443 if u.scheme=="https" else 80))
        except ValueError:
            continue
        if target not in seen and ipaddress.ip_address(u.hostname).is_global:
            seen.add(target)
            ports[target[1]].append(target)
    popular=sorted(ports.values(),key=len,reverse=True)[:12]
    targets=[group[i] for i in range(12) for group in popular if i<len(group)][:12]
    results=parallel(targets)
    return {"ports":dict(Counter(str(p) for _,p in targets)),"outcomes":dict(Counter(results))}


def bucket(api,e):
    if api.classify_language(e)!="zh":
        return "overseas"
    if api.classify_cn_bucket(e)=="cctv":
        return "cctv"
    if "卫视" in e.name or e.group=="卫视频道":
        return "satellite"
    return "local" if api.classify_cn_bucket(e)=="local" else "other"


def distribute(api,entries,limit):
    # Round-robin across categories, then backfill unused capacity.
    groups=defaultdict(list)
    seen=Counter()
    for e in entries:
        host=urlsplit(e.url).hostname
        seen[host]+=1
        if seen[host]<=96:
            groups[bucket(api,e)].append(e)
    return [items[i] for i in range(max(map(len,groups.values()),default=0))
            for items in groups.values() if i<len(items)][:limit]


def breakdown(api,entries):
    regions=Counter()
    types=Counter()
    for e in entries:
        types[bucket(api,e)]+=1
        province=api.v4_engine.extract_sat_province(e.name)
        if province:
            regions[province]+=1
    return {"types":dict(types),"satellite_regions":dict(regions)}


def retain(api,root,lists,stats,allowed):
    """Only reuse previously measured packs during a genuine connectivity gap."""
    stamp=int(os.getenv("STREAMTV_SLOT") or time.time())
    now=dt.datetime.fromtimestamp(stamp,dt.timezone.utc)
    path=root/"status.json"
    prior=json.loads(path.read_bytes()) if path.is_file() else {}
    old=prior.get("performance",{}).get("families",{}).get("6",{})
    meta={}
    for key,entries in lists.items():
        if key=="cn_ipv6" or "ipv6" not in key:
            continue
        row=meta[key]={"state":"fresh" if entries else "empty"}
        if entries:
            row["verified_at"]=now.isoformat()
            continue
        if stats["state"]!="unsupported":
            continue
        row["state"]="untested"
        cat=prior.get("categories",{}).get(key,{})
        source=root/"playlists"/(key+".m3u")
        if not cat.get("streams") or not source.is_file():
            continue
        verified=cat.get("verified_at") or (prior.get("updated_at") if old.get("passed") else None)
        if not verified:
            continue
        try:
            age=(now-dt.datetime.fromisoformat(verified)).total_seconds()
        except (ValueError,TypeError):
            continue
        if age<0 or age>=86400:
            row["state"]="expired"
            continue
        data=source.read_text(encoding="utf8")
        parsed=api.parse_playlist(data)
        if len(parsed)!=cat["streams"]:
            continue
        for e in parsed:
            if (allowed(e) and not api.is_adult_url(e.group) and not api.is_adult_url(e.url)
                    and not api.is_adult_url(e.name) and e.url.startswith(("http://","https://"))
                    and not api.is_invalid_or_private_stream(e.url)
                    and not api.is_adult_url(e.tvg_name)
                    and not channel_guard.blocked(e.url)):
                entries.append(e)
        if entries:
            row.update(state="stale",verified_at=verified,age_seconds=int(age))
    return meta
