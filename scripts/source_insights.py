"""Gap-driven discovery and rolling contribution statistics for published channels."""
from collections import Counter, defaultdict
import hashlib
import json
import re
from urllib.parse import urlsplit

import v4_engine as engine


def read(path, default):
    return json.loads(path.read_bytes()) if path.is_file() else default


def save(path, data):
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf8")


def review_key(name):
    return hashlib.sha256(name.encode()).hexdigest()[:24]


def review_channels(batch,api,selected,previous):
    """Require three adjacent published slots. Persist no stream credentials."""
    current={}
    for entry in selected:
        name=api.normalize_name(entry.name)
        current.setdefault(name,entry)
    rows={}
    started=confirmed=interrupted=0
    present=set()
    for name,entry in current.items():
        key=review_key(name)
        present.add(key)
        prior=batch.reviews.get(key)
        if prior:
            streak=prior["streak"]+1
        elif name not in previous:
            streak=1
            started+=1
        else:
            continue
        if streak>=3:
            confirmed+=1
        else:
            rows[key]=dict(streak=streak,route=engine.url_stability_id(entry.url))
    interrupted=len(batch.reviews.keys()-present)
    save(batch.review_path,dict(epoch=batch.epoch,channels=rows))
    batch.summary["channel_review"]=dict(started=started,second=len(rows)-started,
                                         confirmed=confirmed,interrupted=interrupted)


def target_queries(root,api,epoch):
    playlist = root/"live.m3u"
    if not playlist.exists():
        return [],set(),{}
    prior = api.parse_playlist(playlist.read_text(encoding="utf8"))
    history = engine.load_stability_table(root)
    hosts, stable = defaultdict(set),set()
    labels = {}
    template = root/"sources/template_cn_lite.txt"
    if template.exists():
        for line in template.read_text(encoding="utf-8-sig").splitlines():
            if line and not line.startswith("#") and "," not in line:
                labels[api.normalize_name(line)] = line
    for e in prior:
        key = api.normalize_name(e.name)
        hosts[key].add(urlsplit(e.url).hostname)
        if engine.is_stable(history.get(engine.url_stability_id(e.url),(0,))[0]):
            stable.add(key)
        if re.fullmatch(r"(?:CCTV-?\d{1,2}\+?|[\u3400-\u9fff]{2,6}(?:卫视|体育|地方台)|(?:香港|澳门|台湾)[\u3400-\u9fff]{1,5}台)(?:高清|4K|超高清)?",e.name,re.I):
            labels.setdefault(key,e.name)
    gaps = {k for k in hosts.keys()|labels.keys() if len(hosts.get(k,()))<2 or k not in stable}
    groups = defaultdict(list)
    for key,name in labels.items():
        if key in gaps and re.fullmatch(r"[\u3400-\u9fffA-Za-z0-9 +\-]{2,24}",name):
            reason = "missing" if not hosts.get(key) else "single" if len(hosts[key])<2 else "unstable"
            groups[reason].append(name)
    queries = []
    for reason in ("missing","single","unstable"):
        values = sorted(set(groups[reason]))
        if values:
            queries.append("IPTV "+values[epoch%len(values)]+" 直播源")
    return queries,gaps,hosts


def source_set(entry):
    return entry.source_urls or ([entry.source_url] if entry.source_url else [])


def similar(entries):
    """Compare checked route sets, including copies with changed ordering or logos."""
    sources = defaultdict(set)
    for e in entries:
        for url in source_set(e):
            sources[url].add(e.url)
    duplicates = set()
    representatives = []
    for url,links in sorted(sources.items(),key=lambda p:(-len(p[1]),p[0])):
        if len(links)<20:
            break
        if any(len(other)<=len(links)/.9 and len(links&other)>=.9*len(other) for other in representatives):
            duplicates.add(url)
        else:
            representatives.append(links)
    return duplicates


def public_id(url):
    parts = urlsplit(url)
    label = parts.hostname or "source"
    if label=="raw.githubusercontent.com":
        candidate = "/".join(parts.path.strip("/").split("/")[:2])
        if re.fullmatch(r"[\w.-]+/[\w.-]+",candidate):
            label = candidate
    return label+"@"+hashlib.sha256(url.encode()).hexdigest()[:8]


OWN = "QingYan1012/streamtv-sources"


def repository(url):
    parts = urlsplit(url)
    host = parts.hostname or ""
    if host.endswith(".github.io"):
        owner = host[:-10]
        repo = parts.path.strip("/").split("/")[0]
        if re.fullmatch(r"[\w-]+",owner) and re.fullmatch(r"[\w.-]+",repo):
            return OWN if (owner+"/"+repo).lower()==OWN.lower() else owner+"/"+repo
    label = public_id(url)
    name = label.split("@")[0] if "/" in label else label
    return OWN if name.lower()==OWN.lower() else name


def leaderboard(batch,api,selected,old_names,history):
    path = batch.path.with_name(".contributions.json")
    records = [r for r in read(path,[]) if batch.epoch-120<r["slot"]<batch.epoch]
    channels,added,stable = defaultdict(set),defaultdict(set),Counter()
    merged, fresh = defaultdict(set), defaultdict(set)
    for e in selected:
        name = api.normalize_name(e.name)
        for repo in {repository(src) for src in source_set(e)} - {OWN}:
            merged[repo].add(name)
            if name not in old_names:
                fresh[repo].add(name)
            if engine.is_stable(history.get(engine.url_stability_id(e.url),(0,))[0]):
                stable[repo] += 1
        for src in source_set(e):
            channels[src].add(name)
            if name not in old_names:
                added[src].add(name)
    counts = {u:[len(fresh[u]),stable[u],len(ch)] for u,ch in merged.items()}
    records.append(dict(slot=batch.epoch,counts=counts))
    save(path,records)
    for days in (7,30):
        sums = defaultdict(Counter)
        for r in records:
            if r["slot"]>batch.epoch-4*days:
                # Historical per-file counts lack route identities. Take a lower bound per slot.
                slot = defaultdict(Counter)
                for name,(new,good,total) in r["counts"].items():
                    repo = name.split("@")[0] if "/" in name else name
                    if repo == OWN:
                        continue
                    if repo.endswith(".github.io") and "@" in name:
                        repo = repo.removesuffix(".github.io") + "/Pages-legacy"
                    slot[repo] |= Counter(new=new,stable=good,total=total)
                for repo, row in slot.items():
                    if row["total"]:
                        sums[repo].update(new=row["new"],stable=row["stable"],total=row["total"])
        top = sorted(sums,key=lambda n:(-sums[n]["new"],-sums[n]["stable"],-sums[n]["total"],n))[:20]
        batch.summary[str(days)+"d"] = [dict(source=n,**sums[n]) for n in top]
    # Apply the bonus to the next collection and retention order.
    rows = read(batch.path,{})
    for url in channels:
        names = added[url]
        key = engine.url_stability_id(url)
        if key in rows:
            rows[key]["new_channels"]=len(names)
        if key in rows and names:
            rows[key]["low_yield"]=0
            rows[key]["score"] = round(min(1,rows[key]["score"]+min(.12,.02*len(names))),4)
    if rows:
        save(batch.path,rows)


def recoverable(url):
    # Only previously retained public, token-free GitHub list addresses may persist.
    return bool(re.fullmatch(r"https://raw\.githubusercontent\.com/[\w.-]+/[\w.-]+/[\w./%+-]+",url))


def rotate(batch,auto,kept,hits):
    pool = batch.reserve
    for url in set(kept)|batch.manual:
        pool.pop(url,None)
    for url in (set(auto)|batch.promoted)-set(kept)-batch.manual:
        if not recoverable(url) or url in batch.watch:
            continue
        good = batch.scores.get(engine.url_stability_id(url),0)>=.6 and hits.get(url,0)>0
        pool[url] = dict(kind="reserve" if good else "recovery",due=batch.epoch+(2 if good else 8),since=batch.epoch)
    for url in batch.waiting:
        if url in pool and pool[url]["due"]<=batch.epoch:
            pool[url]["due"] = batch.epoch+(1 if batch.results.get(hashlib.sha256(url.encode()).hexdigest(),{}).get("streak")==1 else 8)
    pool = dict(sorted(((u,r) for u,r in pool.items() if r["since"]>batch.epoch-120),
                       key=lambda p:(p[1]["kind"]!="reserve",-p[1]["since"],p[0]))[:100])
    save(batch.reserve_path,pool)
    batch.summary["pools"] = dict(Counter(r["kind"] for r in pool.values()))
