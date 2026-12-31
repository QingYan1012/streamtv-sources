"""Optional metadata, not a second source of playback addresses."""
from collections import defaultdict
from functools import lru_cache
import gzip
import json
import time
import re
import unicodedata
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

import channel_guard as guard
from source_insights import read

BASE="https://raw.githubusercontent.com/xisohi/CHINA-IPTV/main/Unicast/"
COLLECT="https://raw.githubusercontent.com/zilong7728/Collect-IPTV/main/best_sorted.m3u"
DEFAULTS=dict(deep_seconds=35,deep_samples=48,stable_rounds=7,low_latency_ms=1000,
              low_bandwidth_kbps=1800,official_hosts=[],deny_hosts=[],prefer_hosts=[],
              min_grade="B",unicast_per_pair=8)


def settings(root):
    return {**DEFAULTS,**read(root/"sources/quality.json",{})}


def watch(paths,epoch,n):
    # Adjacent releases repeat the same group to satisfy the qualification gate.
    valid=list(dict.fromkeys(p for p in paths if re.fullmatch(r"[a-z]+/(?:unicom|mobile|telecom|broadent)\.txt",p)))
    return [BASE+valid[(epoch//2*n+i)%len(valid)] for i in range(min(n,len(valid)))]


@lru_cache(100000)
def key(name):
    name=unicodedata.normalize("NFKC",name or "").strip().casefold()
    # Keep language, time shift, plus signs and regional versions distinct.
    name=re.sub(r"^cctv[\s-]*(\d+)","cctv"+r"\1",name)
    if re.fullmatch(r"央视一套|中央电视台综合频道|cctv1\s*综合(?:频道)?",name):
        return "cctv1"
    return re.sub(r"\s+"," ",name)


def safe_id(value):
    return isinstance(value,str) and re.fullmatch(r'[^"<>\r\n\t]{1,150}',value)


def add(index,label,value):
    k=key(label)
    if len(k)>1 and not k.isdecimal():
        index[k]=value if index.get(k,value)==value else None


def registry(rows):
    channels={}
    aliases={}
    for row in rows:
        ident=row.get("id")
        if not safe_id(ident) or row.get("closed"):
            continue
        channels[ident]=row
        for label in [row.get("name"),*(row.get("alt_names") or [])]:
            if isinstance(label,str):
                add(aliases,label,ident)
    return channels,aliases


def download(api,cache=None):
    path=cache/"channel-index.json.gz" if cache else None
    try:
        raw=api.fetch_text("https://iptv-org.github.io/api/channels.json",timeout=20,max_bytes=32*1024*1024)
        index=registry(json.loads(raw))
        if not index[0]:
            raise ValueError("empty catalog")
        if path:
            try:
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(gzip.compress(raw.encode(),compresslevel=1))
            except OSError:
                pass
        return index
    except (OSError,ValueError,TypeError,AttributeError,RuntimeError):
        if path and path.is_file() and time.time()-path.stat().st_mtime<7*86400:
            try:
                with gzip.open(path,"rb") as f:
                    return registry(json.loads(f.read(32*1024*1024)))
            except (OSError,EOFError,ValueError,TypeError,AttributeError):
                pass
        return {},{}


def identify(entry,catalog):
    channels,aliases=catalog
    direct=(entry.tvg_id or "").partition("@")[0]
    if direct in channels:
        return direct
    ids={aliases.get(key(n)) for n in (entry.name,entry.tvg_name)}-{None}
    return ids.pop() if len(ids)==1 else ""


def screen(batch,entries,candidates):
    candidates.clear()
    channels,_=batch.catalog
    denied=set(batch.policy["deny_hosts"])
    for url in list(entries):
        entry=entries[url]
        if denied and urlsplit(url).hostname in denied:
            del entries[url]
            continue
        if channels and channels.get(identify(entry,batch.catalog),{}).get("is_nsfw") is True:
            guard.remember(guard.fingerprint(url),"adult",url)
            entry.is_adult=True
            entry._clean=False


def guides(path):
    channels={}
    scheduled=set()
    labels={}
    try:
        with gzip.open(path,"rb") as f:
            for _,el in ET.iterparse(f,events=("end",)):
                if el.tag=="channel":
                    ident=el.get("id")
                    if safe_id(ident):
                        channels[ident]=[x.text for x in el.findall("display-name") if x.text]
                    el.clear()
                elif el.tag=="programme":
                    scheduled.add(el.get("channel"))
                    el.clear()
    except (OSError,EOFError,ET.ParseError):
        return set(),{}
    available=scheduled & channels.keys()
    for ident in available:
        for label in channels[ident]:
            add(labels,label,ident)
    return available,labels


def match(entry,catalog,available,labels):
    standard=identify(entry,catalog)
    if entry.tvg_id in available:
        return entry.tvg_id,standard
    if standard in available and "@" not in (entry.tvg_id or ""):
        return standard,standard
    # An explicit feed variant must not silently inherit another edition's guide.
    if "@" in (entry.tvg_id or ""):
        return "",standard
    options={labels.get(key(n)) for n in (entry.name,entry.tvg_name)}-{None}
    return (options.pop() if len(options)==1 else ""),standard
