"""Bounded source discovery, HTTP revalidation and evidence-based rotation."""
import asyncio
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import gzip
import itertools
import hashlib
import json
import math
import os
import urllib.parse
from pathlib import Path
import time
import zlib

import v4_engine as engine
import source_insights as insights
import ip_families
import upstream_budget
import channel_catalog as catalog
import quality_packs
import quality_probe
import source_watch
import channel_guard

MAX_TEXT = 12 * 1024 * 1024
KEY = engine.url_stability_id
BASE_FOCUS = ("IPTV 央视 卫视 4K", "IPTV 地方台 高清", "IPTV 港澳台 m3u")


FOCUS = BASE_FOCUS


def configured(root, name):
    path = root/"sources"/(name+".txt")
    if not path.exists():
        return []
    return [s.strip() for s in path.read_text(encoding="utf-8-sig").splitlines()
            if s.strip() and not s.lstrip().startswith("#")]


def inputs(api, root, file):
    manual, auto = api.load_upstream_sections(file)
    manual = api.dedupe_upstream_urls(configured(root,"priority")+manual)
    return manual, [url for url in auto if url not in manual]


def candidate_value(api, entry, hosts):
    name = api.normalize_name(entry.name)
    host = urllib.parse.urlsplit(entry.url).hostname
    focus = (api.classify_cn_bucket(entry) in ("cctv","local","satellite")
             or entry.group in ("卫视频道","4K/超高清","港澳台频道") or "4K" in entry.name.upper())
    return (name not in hosts, host not in hosts.get(name,()), focus, entry.height or 0)


def is_public_entry(api, entry):
    return (entry.url.startswith(("http://","https://"))
            and not api.is_invalid_or_private_stream(entry.url)
            and not api.is_adult_entry(entry) and not api.is_ad_entry(entry)
            and not engine.is_mismatched_channel_url(entry.name,entry.url))



def grade(score):
    return next(label for threshold, label in ((.8,"S"),(.6,"A"),(.4,"B"),(.2,"C"),(0,"D"))
                if score >= threshold)


def score(passed, checked, exclusive, stability, freshness, seconds):
    rate = passed / checked if checked else .5
    unique = min(1, math.log1p(exclusive) / math.log(51)) if checked else .5
    return round(.30*rate + .25*unique + .20*stability + .15*freshness +
                 .10*max(0, 1-seconds/12), 4)


def interval(row):
    if row.get("runs", 0) < 3:
        return 1
    period = {"S":1, "A":1, "B":2, "C":4, "D":8}[grade(row["score"])]
    if row.get("low_yield",0)>=2:
        period=max(period,8 if row["low_yield"]>=4 else 4)
    return period


def digest(data):
    return hashlib.sha256(data).hexdigest()


def batch_index(queue, visited, cap, fetch):
    """Fetch one breadth-first wave at a time, preserving root attribution."""
    with ThreadPoolExecutor(8) as pool:
        while queue and len(visited) < cap:
            wave = []
            while queue and len(wave) < 8 and len(visited) < cap:
                item = queue.popleft()
                if item[0] not in visited:
                    visited.add(item[0])
                    wave.append(item)
            yield from zip(wave, pool.map(lambda x: fetch(x[0], timeout=7), wave))


def discover(api, args, pages, hits, epg):
    if not args.discover:
        return api.discover_external_index_pages(pages, max_pages=24, max_links=100,
                                                  page_hits=hits, epg_out=epg)[0], []
    # Rotate the tail of large indexes, leaving the first few seed pages fixed.
    if len(pages)>24:
        offset = (int(os.getenv("STREAMTV_SLOT") or time.time())//21600*16)%(len(pages)-8)
        pages = pages[:8]+pages[8+offset:]+pages[8:8+offset]
    feeds = [[] for _ in range(5)]
    with ThreadPoolExecutor(4) as pool:
        web = pool.submit(api.discover_web_sources, epg_out=feeds[0])
        index = pool.submit(api.discover_external_index_pages, pages, max_pages=24,
                            page_hits=hits, epg_out=feeds[1])
        def extra():
            return list(dict.fromkeys([*web.result()[2], *index.result()[1]]))
        forge = pool.submit(api.discover_public_forges, deferred=extra, epg_out=feeds[2])
        github = pool.submit(api.discover_github_playlists, own_repo=args.repo,
                             deferred=extra, epg_out=feeds[3])
        web_urls, indexes, _ = web.result()
        idx_urls, _ = index.result()
        fresh = [p for p in indexes if p not in set(pages[:24])]
        links, _ = api.discover_external_index_pages(fresh, max_pages=12, page_hits=hits,
                                                     epg_out=feeds[4])
        groups = [web_urls, idx_urls, links, forge.result(), github.result()]
    for items in feeds:
        epg.extend(items)
    candidates = api.dedupe_upstream_urls([url for group in groups for url in group])
    print("[discover] web/index/fresh/forges/github", list(map(len,groups)), "unique",len(candidates))
    return candidates, indexes


class Harvest:
    def __init__(self, root, manual, auto):
        self.start = time.monotonic()
        self.root = root
        self.family_path = root/"playlists"/".ip-families.json"
        self.family_history = insights.read(self.family_path,{})
        self.priority = configured(root,"priority")
        self.watch = configured(root,"observation")
        self.trials_file = root/"playlists"/".source-trials.json"
        self.trials = json.loads(self.trials_file.read_bytes()) if self.trials_file.is_file() else {}
        self.results = {}
        self.deferred_v6 = set()
        self.promoted = set()
        self.summary = {}
        self.audit = {}
        self.audited = {}
        self.epoch = int(os.getenv("STREAMTV_SLOT") or time.time()) // 21600
        self.policy=catalog.settings(root)
        self.unicast=catalog.watch(configured(root,"unicast-watch"),self.epoch,self.policy["unicast_per_pair"])
        paths = configured(root, "unicast-watch")
        self.pool = catalog.watch(paths, 0, len(paths))
        self.watchdog = source_watch.Watch(root, self.epoch, self.watch+self.pool)
        self.watch.extend(self.unicast)
        self.catalog=({}, {})
        self.media,self.deep={},{}
        self.mirror="single"
        self.review_path=root/"playlists"/".new-channel-checks.json"
        review=insights.read(self.review_path,{})
        self.reviews=review.get("channels",{}) if review.get("epoch")==self.epoch-1 else {}
        self.review_routes={r["route"] for r in self.reviews.values()}
        self.manual = set(manual)
        self.known = list(dict.fromkeys(manual + auto))
        carry = [v["url"] for v in self.trials.values() if v.get("url")
                 and v["epoch"]==self.epoch-1 and v.get("streak")==1]
        self.carry = set(carry)
        self.waiting = [u for u in dict.fromkeys(self.watch+carry) if u not in self.known]
        self.reserve_path = root/"playlists"/".source-reserve.json"
        self.reserve = insights.read(self.reserve_path,{})
        self.revisit = {u:r["kind"] for u,r in self.reserve.items() if r["due"]<=self.epoch}
        self.revisit.update({u:r.get("reason","due") for u,r in self.watchdog.rows.items()
                             if r.get("due",self.epoch+1)<=self.epoch})
        due = [u for u,r in sorted(self.reserve.items(),key=lambda p:p[1]["due"])
               if r["due"]<=self.epoch and insights.recoverable(u) and u not in self.known]
        self.waiting = list(dict.fromkeys(self.waiting+due[:12]))
        self.gaps,self.hosts = set(),{}
        self.path = root/"playlists"/".source-health.json"
        self.old = json.loads(self.path.read_bytes()) if self.path.exists() else {}
        self.cache = Path(os.environ["STREAMTV_HTTP_CACHE"])/"feeds-v1" if os.getenv("STREAMTV_HTTP_CACHE") else None
        self.metrics = {}
        self.times = {}
        self.duplicates = 0
        self.skipped = set()
        self.ingested = set()
        self.body_hashes = {}
        self.known_bodies = set()

    def fetch(self, api, url):
        start = time.monotonic()
        row = self.old.get(KEY(url), {})
        key = digest(url.encode())
        cache = self.cache/key if self.cache and url in self.known else None
        cached, meta = "", {}
        period = interval(row) if url not in self.manual and url not in self.waiting else 1
        deferred = (int(key[:8],16)+self.epoch)%period
        if deferred and (period==8 or row.get("low_yield",0)>=2):
            return "", "quarantined", 0
        if cache and cache.is_file():
            try:
                with gzip.open(cache, "rb") as f:
                    data = json.loads(f.readline(65536))
                    payload = f.read(MAX_TEXT*3+1)
                if (isinstance(data,dict) and data.get("hash")==digest(payload)
                        and data.get("key")==key and len(payload)<=MAX_TEXT*3
                        and 0 <= self.epoch-data["epoch"] < 8):
                    cached, meta = payload.decode(), data
            except (OSError, ValueError, KeyError, EOFError, TypeError, zlib.error):
                pass
        if cached and deferred and self.epoch-meta["epoch"] < period and not meta.get("revalidate"):
            return cached, "rotated", 0
        state = {}
        try:
            text = api.fetch_text(url, timeout=9 if url in self.manual else 7,
                                  cache_info=(meta,cached,state))
        except Exception as exc:
            if getattr(exc, "code", None) == 404 and url in self.watchdog.rows and url not in self.known:
                return "", "missing", time.monotonic()-start
            return "", "failed", time.monotonic()-start
        if not text:
            if text == "" and url in self.watchdog.rows and url not in self.known:
                return "", "empty", time.monotonic()-start
            return "", "failed", time.monotonic()-start
        if cache and text and not state:
            # A redirect or new no-store policy invalidates the prior representation.
            try:
                cache.unlink(missing_ok=True)
            except OSError:
                pass
        payload = text.encode()
        fingerprint = digest(payload)
        self.body_hashes[url] = fingerprint
        if cache and state and text:
            try:
                cache.parent.mkdir(parents=True,exist_ok=True)
                state.update(hash=fingerprint, key=key, epoch=self.epoch)
                header = json.dumps(state).encode()
                if len(header) < 65536:
                    with gzip.open(cache,"wb",compresslevel=1) as f:
                        f.write(header+b"\n")
                        f.write(payload)
            except OSError:
                pass
        result = "unchanged" if cached == text or row.get("body")==fingerprint else "downloaded"
        return text, result, time.monotonic()-start

    def stream(self, api, args, pages, hits, epg, found, indexes):
        # Discovery overlaps the initial downloads. Only this thread mutates playlist state.
        global FOCUS
        self.v6_network=ip_families.policy.network()
        self.v6_diagnostics=[]
        self.v6_online = api._can_connect_v6(self.v6_diagnostics)
        queries,self.gaps,self.hosts = insights.target_queries(self.root,api,self.epoch)
        ipv6 = ("IPTV IPv6 央视 卫视","IPv6 IPTV 地方台 m3u","IPv6 international live m3u","IPTV IPv6 高清")[self.epoch%4]
        region=("China Telecom 电信","China Unicom 联通","China Mobile 移动","教育网 CERNET")[(self.epoch//4+self.epoch)%4]
        dual=("IPv6 IPv4 双栈 m3u","native IPv6 live playlist","IPTV IPv6 地方卫视 m3u","dual stack international iptv")[self.epoch%4]
        queries = [ipv6,"IPTV IPv6 "+region+" m3u",*queries[:2],dual,*queries[2:]]
        FOCUS = (*queries,*BASE_FOCUS)
        self.summary.update(search_queries=queries,gaps=len(self.gaps))
        inventory = source_watch.tree(api) if self.pool and os.getenv("STREAMTV_STAGE") else None
        pool = set(self.pool)
        self.unicast = self.watchdog.plan(self.unicast+self.pool, inventory,
                                         len(self.unicast), self.carry, set(self.known))
        self.revisit.update({u:"changed" for u in self.unicast
                             if self.watchdog.rows[u].get("reason")=="changed"})
        self.watch = [u for u in self.watch if u not in pool] + self.unicast
        self.waiting = [u for u in self.waiting if u not in pool and self.watchdog.available(u)]
        self.waiting.extend(self.unicast)
        # Fill unused slots only from eligible, previously productive reserve feeds.
        gap = min(len(pool), self.policy["unicast_per_pair"]) - len(self.unicast)
        if gap > 0:
            extra = [u for u,r in self.reserve.items() if r.get("kind") == "reserve"
                     and r["due"] <= self.epoch and insights.recoverable(u)
                     and u not in self.waiting and u not in self.known and u not in self.watchdog.rows]
            self.waiting.extend(sorted(extra, key=lambda u: (
                not any(word in u.lower() for word in ("china", "iptv-cn", "/cn/", "cctv")),
                self.reserve[u]["due"], u))[:gap])
        ordered = sorted(self.known+self.waiting, key=lambda u:(
            0 if u in self.priority else 1 if u in self.manual else 2 if u in self.watch else 3,
            -self.family_history.get("sources",{}).get(KEY(u),.5) if self.v6_online else 0,
            -self.old.get(KEY(u),{}).get("new_channels",0),
            -self.old.get(KEY(u),{}).get("score",.5)))
        known = set(ordered) | set(self.watchdog.rows)
        primary,backup=catalog.COLLECT,catalog.COLLECT+"8"
        paired=primary in known and backup in known and self.epoch%28!=0
        if paired:
            ordered.remove(backup)
            self.mirror="primary"
        todo = iter(ordered)
        limit = 32 if os.getenv("GITHUB_ACTIONS") else 16
        window = []
        started = time.monotonic()
        extra_epg = []
        with ThreadPoolExecutor(49) as pool:
            global discovery_end
            discovery_end = time.monotonic()+105
            metadata=pool.submit(catalog.download,api,self.cache) if os.getenv("STREAMTV_STAGE") else None
            search = pool.submit(discover,api,args,pages,hits,extra_epg)
            active = {}
            while True:
                if search and (search.done() or not active and not ordered):
                    try:
                        candidates, new_indexes = search.result()
                    finally:
                        discovery_end = None
                    self.times["discovery"] = round(time.monotonic()-started,2)
                    found.extend(candidates)
                    indexes.extend(new_indexes)
                    epg.extend(extra_epg)
                    todo = itertools.chain(todo, (url for url in dict.fromkeys(candidates) if url not in known and url not in self.reserve))
                    search = None
                while len(active) < limit:
                    url = next(todo,None)
                    if not url:
                        break
                    active[pool.submit(self.fetch,api,url)] = url
                if not active:
                    if not search:
                        break
                    ordered = []
                    continue
                done,_ = wait(active,return_when=FIRST_COMPLETED)
                for job in done:
                    url = active.pop(job)
                    text, kind, elapsed = job.result()
                    if paired and url==primary:
                        if text and text.count("#EXTINF:")>=10:
                            self.skipped.add(backup)
                        else:
                            active[pool.submit(self.fetch,api,backup)]=backup
                            self.mirror="backup"
                    if kind in ("missing", "empty"):
                        self.watchdog.hold(url, kind, 28)
                        kind = "failed" if kind == "missing" else "empty"
                    elif kind == "failed" and url in self.watchdog.rows and url not in self.known:
                        self.watchdog.hold(url, "failed", 1)
                    self.metrics[url] = kind,elapsed
                    if kind in ("rotated","quarantined"):
                        self.skipped.add(url)
                    else:
                        window.append(kind=="failed" or elapsed>8)
                    if len(window)>=24 and os.getenv("GITHUB_ACTIONS"):
                        limit = max(24,limit-8) if sum(window)>6 else min(48,limit+4)
                        window.clear()
                    if text and (url in self.known or self.watchdog.inspect(url, text)):
                        if url in self.known:
                            self.known_bodies.add(self.body_hashes.get(url) or digest(text.encode()))
                        body=self.body_hashes.get(url) or digest(text.encode())
                        if body not in self.audited:
                            self.audited[body]=channel_guard.audit(api,text)
                        self.audit[url]=self.audited[body]
                        yield url,text
        if metadata:
            try:
                self.catalog=metadata.result()
            except Exception as exc:
                print("Optional catalog unavailable",type(exc).__name__)
            self.summary["catalog_loaded"]=bool(self.catalog[0])
        self.times["downloads"] = round(time.monotonic()-self.start,2)

    def qualify(self,url,passed,total):
        key = digest(url.encode())
        prev = self.trials.get(key,{})
        streak = prev.get("streak",0) if prev.get("epoch")==self.epoch-1 else 0
        streak = streak+1 if total>=10 and passed*2>=total else 0
        samples = prev.get("samples",[])[-2:] if prev.get("epoch")==self.epoch-1 else []
        samples = [*samples,[passed,total]]
        row = dict(epoch=self.epoch,streak=streak,passed=passed,sampled=total,samples=samples)
        if streak==1 and url.startswith("https://raw.githubusercontent.com/") and "?" not in url:
            row["url"] = url
            if url in self.revisit:
                row["revisit"] = self.revisit[url]
        if streak>=2 and prev.get("revisit"):
            self.revisit[url] = prev["revisit"]
        self.watchdog.record(url, passed, total)
        self.results[key] = row
        if streak>=2 and (len(samples)<3 or sum(p for p,n in samples)*2>=sum(n for p,n in samples) or url not in self.watch):
            return True
        return False

    def contributions(self,api,selected,history):
        # Compare final public lines with the prior release before live.m3u is replaced.
        path = self.root/"live.m3u"
        previous = api.parse_playlist(path.read_text(encoding="utf8")) if path.exists() else []
        urls = {e.url for e in previous}
        names = self.previous_names = {api.normalize_name(e.name) for e in previous}
        hosts = {(api.normalize_name(e.name),urllib.parse.urlsplit(e.url).hostname) for e in previous}
        def counts(items):
            return dict(published=len(items), new_routes=sum(e.url not in urls for e in items),
                        new_channels=len({api.normalize_name(e.name) for e in items}-names),
                        new_hosts=len({(api.normalize_name(e.name),urllib.parse.urlsplit(e.url).hostname)
                                       for e in items}-hosts),
                        stable=sum(engine.is_stable(history.get(KEY(e.url),(0,))[0]) for e in items))
        by_source = {u:[] for u in self.priority+self.watch}
        for e in selected:
            for u in e.source_urls or [e.source_url]:
                if u in by_source:
                    by_source[u].append(e)
        self.summary.update(counts(selected))
        previous_ids = {channel_guard.fingerprint(u) for u in urls}
        added = [channel_guard.fingerprint(e.url) for e in selected if e.url not in urls]
        self.summary.update(new_fingerprints=len(set(added)-previous_ids),
                            signed_refreshes=sum(k in previous_ids for k in added))
        self.summary["sources"] = {u:dict(counts(items),**{k:v for k,v in self.results.get(
            digest(u.encode()),{}).items() if k in ("sampled","passed","streak")}) for u,items in by_source.items()}

        for url,item in self.summary["sources"].items():
            kind,elapsed = self.metrics.get(url,("not_fetched",0))
            item.update(fetch_seconds=round(elapsed,2),fetch_state=kind,
                        exclusive=sum(len(set(insights.source_set(e)))==1 for e in by_source[url]))
        self.summary["source_report"] = source_watch.report(self, selected, counts)
        source_watch.follow_recovery(self, selected)
        insights.review_channels(self,api,selected,names)
        insights.leaderboard(self,api,selected,names,history)

    def record_package(self):
        now=time.monotonic()
        elapsed=now-self.start
        self.times.update(packaging=round(now-self.package_start,2),active=round(elapsed,2))
        self.summary["new_routes_per_minute"]=round(60*self.summary["new_routes"]/max(.01,elapsed),2)

    def finish(self, entries, passed, valid):
        self.package_start=time.monotonic()
        if hasattr(self,"probe_start"):
            self.times["probe_wall"]=round(self.package_start-self.probe_start,2)
        def sources(e):
            return set(e.source_urls or ([e.source_url] if e.source_url else []))
        checked = Counter(src for e in entries for src in sources(e))
        ok, unique = Counter(), Counter()
        for entry in passed:
            urls = sources(entry)
            ok.update(urls)
            if len(urls)==1:
                unique.update(urls)
        copies = self.copies = insights.similar(entries)
        self.summary["near_duplicates"] = len(copies)
        rows = {}
        self.unmeasured = {u for u in self.ingested if not checked[u]}
        for url in self.manual.union(valid):
            key = KEY(url)
            old = self.old.get(key,{})
            kind, seconds = self.metrics.get(url, ("failed",12))
            if (url in self.skipped or url in self.unmeasured) and old:
                rows[key] = old
                continue
            stable = .7*old.get("stable",.5)+.3*int(bool(ok[url]))
            consecutive = (old.get("consecutive",0)+1 if old.get("success_epoch")==self.epoch-1 else 1) if ok[url] else 0
            changed = self.epoch if kind=="downloaded" else old.get("changed",self.epoch)
            fresh = min(1,max(0,1-(self.epoch-changed)/16))
            raw = score(ok[url],checked[url],unique[url],stable,fresh,seconds) if kind!="failed" and (checked[url] or url in self.ingested) else 0
            if url in copies and url not in self.manual:
                raw *= .8
            evidence=self.audit.get(url,{})
            penalty=min(.8,evidence.get("blocked",0)/(10+evidence.get("total",0)))
            if checked[url]>=10 and unique[url] and consecutive>=2 and ok[url]*2>=checked[url]:
                raw = min(1, raw+.015*min(4,consecutive))
            raw *= 1-penalty
            low = checked[url]>=20 and (url in copies or ok[url]*10<checked[url]) and not unique[url]
            streak = old.get("low_yield",0)+1 if low else 0
            rows[key] = dict(low_yield=streak,consecutive=consecutive,success_epoch=self.epoch if consecutive else 0,filter_penalty=round(penalty,4),score=round(.6*old.get("score",raw)+.4*raw,4),
                             stable=round(stable,4),changed=changed,runs=old.get("runs",0)+1,
                             body=self.body_hashes.get(url,old.get("body")))
        if self.cache and self.cache.is_dir():
            # Only manage digest files in this dedicated runner cache.
            keep = {digest(url.encode()) for url in self.manual.union(valid)}
            for file in self.cache.iterdir():
                if len(file.name)==64 and all(c in "0123456789abcdef" for c in file.name) and file.name not in keep:
                    try:
                        file.unlink()
                    except OSError:
                        pass
        self.path.parent.mkdir(exist_ok=True)
        for url in self.waiting:
            if url not in self.deferred_v6 and digest(url.encode()) not in self.results:
                self.qualify(url,0,0)
        self.watchdog.save()
        self.trials_file.write_text(json.dumps(self.results,separators=(",",":")),encoding="utf8")
        self.summary["filtering"]=channel_guard.summary(self.audit)
        self.summary.update(observed=len(self.results),promoted=len(self.promoted))
        self.path.write_text(json.dumps(rows,separators=(",",":")),encoding="utf8")
        self.scores = {key:r["score"] for key,r in rows.items()}
        return dict(seconds=self.times, contributions=self.summary, duplicate_candidates=self.duplicates, tiers=dict(Counter(grade(r["score"]) for r in rows.values())),
                    fetch=dict(Counter(kind for kind,_ in self.metrics.values())))


def prefetch_epg(api, root, repo, discovered):
    manual, auto = api.load_epg_sections(root/"epg_upstream.txt")
    urls = api.dedupe_epg_urls([*manual,*auto,*discovered],own_repo=repo)[:api.MAX_EPG_FEEDS]
    with ThreadPoolExecutor(1) as pool:
        official = pool.submit(engine.fetch_ysp_official_xmltv)
        # Avoid holding decoded XML for every upstream while probe processes are active.
        folder = Path(os.environ["STREAMTV_STAGE"])/"xmltv"
        folder.mkdir(exist_ok=True)
        paths = []
        for url, text in api._stream_fetches(urls,workers=4,timeout=14,max_bytes=30*1024*1024):
            if text and "<programme" in text:
                path = folder/str(len(paths))
                path.write_text(text,encoding="utf8")
                paths.append((url,path))
        first = official.result()
    def feeds():
        yield "https://capi.yangshipin.cn/api/yspepg",first
        for url,path in paths:
            yield url,path.read_text(encoding="utf8")
    return feeds()

# Only discovery calls use this budget. Source transfers have independent limits.
discovery_end = None


def fetch_text(api, url, timeout=10.0, headers=None, max_bytes=MAX_TEXT, cache_info=None):
    import urllib.error
    import urllib.request
    last = None
    end = time.monotonic()+2*timeout
    if discovery_end is not None and cache_info is None:
        end = min(end,discovery_end)
    meta, cached, state = cache_info or ({}, "", {})
    for candidate in api._mirror_candidates(url):
        remaining = end-time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Transfer budget consumed")
        safe = api._safe_iri_to_uri(candidate)
        if not safe or api.is_invalid_or_private_stream(safe):
            last = ValueError("blocked URL")
            continue
        req = {"User-Agent":api.USER_AGENT, "Accept-Encoding":"gzip, deflate",
               "Connection":"close", **(headers or {})}
        validate = cached and meta.get("origin")==digest(safe.encode())
        if validate:
            for k, h in (("etag","If-None-Match"),("modified","If-Modified-Since")):
                value = meta.get(k)
                if isinstance(value,str) and value.isascii() and value.isprintable() and len(value)<1024:
                    req[h] = value
        try:
            with api._SAFE_OPENER.open(urllib.request.Request(safe,headers=req),
                                       timeout=min(timeout,remaining)) as resp:
                final = resp.geturl() or safe
                if (api.is_invalid_or_private_stream(final) or
                        (resp.headers.get("Content-Type") or "").lower().startswith(
                            ("video/","image/","audio/mp","audio/aac"))):
                    raise ValueError("blocked target or binary media")
                buf = bytearray()
                while len(buf)<max_bytes:
                    piece = resp.read(min(16384,max_bytes-len(buf)))
                    if not piece:
                        break
                    if time.monotonic()>end:
                        raise TimeoutError("Read deadline exceeded")
                    buf.extend(piece)
                raw = api._decompress_body(bytes(buf),resp.headers.get("Content-Encoding") or "",max_bytes)
                try:
                    text = raw.decode("utf-8-sig")
                except UnicodeDecodeError:
                    text = raw.decode("gb18030",errors="replace")
                if (cache_info and final==safe and len(buf)<max_bytes and
                        not any(v in resp.headers.get("Cache-Control","").lower() for v in ("private","no-store"))):
                    state.update(origin=digest(safe.encode()),etag=resp.headers.get("ETag"),
                                 modified=resp.headers.get("Last-Modified"),
                                 revalidate="no-cache" in resp.headers.get("Cache-Control","").lower())
                return text
        except urllib.error.HTTPError as exc:
            exc.close()
            if exc.code==304 and validate and exc.geturl()==safe:
                state.update(meta)
                return cached
            last = exc
        except urllib.error.URLError as exc:
            last = exc.reason if isinstance(exc.reason, PermissionError) else exc
        except Exception as exc:
            last = exc
    raise last or RuntimeError("No valid mirror")


def run_probe(api, batch, root, args, epg, entries, deadline):
    start = batch.probe_start = time.monotonic()
    batch.times["dedup_queue"] = batch.times["queue"] = round(start-batch.start-batch.times["collection"],2)
    with ThreadPoolExecutor(2) as pool:
        families = pool.submit(ip_families.probe,api,batch,deadline)
        future = (pool.submit(prefetch_epg,api,root,args.repo,epg)
                  if os.getenv("STREAMTV_STAGE") else None)
        passed, stats = api.regional.snapshot(entries,api.probe_streams_async,args.timeout,
                                               args.workers,deadline,api.is_adult_entry,
                                               getattr(batch, "domestic_memory", ()),batch)
        batch.times["probe"] = round(time.monotonic()-start,2)
        try:
            feeds = future.result() if future else None
        except Exception as exc:
            print("EPG prefetch unavailable",type(exc).__name__)
            feeds = None
        batch.family_results = families.result()
    quality_probe.sample(api,batch,passed,deadline)
    return passed, stats, feeds

def choose(api,batch,valid,manual,auto,hits,previous,cap,status,passed):
    batch.previous_status = status
    batch.rank_source = upstream_budget.quality(batch,passed,api.normalize_name,KEY)
    return retain(api._retain_with_grace,batch,valid,manual,auto,hits,previous,cap)


def retain(select, batch, valid, manual, auto, hits, previous, cap):
    # Skipped downloads and deferred probes are not new failure evidence.
    neutral = batch.skipped | batch.unmeasured
    counts = dict(hits)
    for url in neutral & auto:
        counts.setdefault(url,1)
    kept, streaks = select(valid,manual,auto,counts,previous,len(valid))
    if hasattr(batch,"rank_source"):
        batch.capacity = upstream_budget.plan(cap,batch.previous_status,batch.times,len(kept))
        cap = batch.capacity["auto_limit"]
        # Stable sort keeps the existing yield and incumbent tie-breakers.
        kept.sort(key=batch.rank_source,reverse=True)
    kept = kept[:max(0,min(cap,upstream_budget.MAXIMUM))]
    streaks = {u:streaks[u] for u in kept if u in streaks}
    for url in neutral.intersection(kept):
        if url in previous and not hits.get(url):
            streaks[url] = previous[url]
    if hasattr(batch,"scores"):
        insights.rotate(batch,auto,kept,hits)
    return kept, streaks

def candidate(api, batch, url, text, seen):
    # Equal content should contribute all sources, without parsing the list twice.
    key = digest(text.encode())
    if key in seen:
        batch.duplicates += 1
        if seen[key] is None and hasattr(batch, "watchdog") and url in batch.watchdog.rows:
            batch.watchdog.hold(url, "small", 4)
        if seen[key] is not None:
            seen[key][0].append(url)
            if hasattr(batch, "watchdog"):
                batch.watchdog.parsed(url, seen[key][1])
        return
    if key in batch.known_bodies:
        if hasattr(batch, "watchdog") and url in batch.watchdog.rows:
            batch.watchdog.hold(url, "duplicate", 4)
        batch.duplicates += 1
        return
    parsed = list({e.url:e for e in api.parse_playlist(text) if is_public_entry(api,e)}.values())
    if hasattr(batch, "watchdog"):
        batch.watchdog.parsed(url, parsed)
    seen[key] = ([url],parsed) if len(parsed)>=10 else None


async def curate(api, groups, batch=None, hosts=None):
    """Share host limits across samples. Production also checks consecutive slots."""
    if not groups:
        return []
    pool = api.AsyncHttpPool(max_per_host=8,verify_ssl=False)
    gate = asyncio.Semaphore(4)
    async def check(group):
        urls,entries = group
        async with gate:
            sample_pool = entries
            if batch and not getattr(batch,"v6_online",True):
                sample_pool = [e for e in entries if not ip_families.literal(e.url)]
                if len(sample_pool)<10:
                    batch.deferred_v6.update(urls)
                    return None
            size = min(12,len(sample_pool))
            if batch:
                sample_pool.sort(key=lambda e:(api.normalize_name(e.name) in batch.gaps,
                                           *candidate_value(api,e,batch.hosts or hosts)),reverse=True)
                # Reserve a third of the sample for the largest coverage gaps.
                head = size//3
                sample = sample_pool[:head]+[sample_pool[head+i*(len(sample_pool)-head)//(size-head)] for i in range(size-head)]
            else:
                sample = [entries[i*len(entries)//size] for i in range(size)]
            good = await api.probe_streams_async(sample,timeout=3.5,concurrency=12,
                                                 log_progress=False,pool=pool)
            if batch:
                urls = [u for u in urls if batch.qualify(u,len(good),len(sample))]
                if not urls:
                    return None
                # Keep one representative of identical auto-discovered repositories.
                urls = [min(urls,key=lambda u:(u not in batch.watch,u))]
            return (urls,entries) if len(good)>=2 else None
    try:
        return await asyncio.gather(*(check(g) for g in groups.values() if g))
    finally:
        await pool.close()


def merge_candidates(api, groups, by_url, valid, batch=None):
    if not groups:
        return 0,0
    count = added = 0
    hosts = {}
    if batch:
        groups = {k:v for k,v in groups.items() if k not in batch.known_bodies}
        # A failed control probe must not suppress every newly discovered IPv6 feed.
        if getattr(batch,"v6_diagnostics",None) and not batch.v6_online:
            direct=(e for group in groups.values() if group for e in group[1]
                    if ip_families.literal(e.url) and is_public_entry(api,e))
            batch.discovery_sample=ip_families.policy.sample(itertools.islice(direct,256))
            batch.v6_online=bool(batch.discovery_sample["outcomes"].get("ok"))
        for entry in by_url.values():
            hosts.setdefault(api.normalize_name(entry.name),set()).add(urllib.parse.urlsplit(entry.url).hostname)
    for group in asyncio.run(curate(api,groups,batch,hosts)):
        if group is None:
            continue
        urls, entries = group
        source = urls[0]
        adult = api.is_adult_url(source)
        for entry in entries:
            entry.source_url = source
            entry.is_adult |= adult
            entry._clean = entry._clean and not adult
            merged = api._merge_entry(by_url,entry)
            if merged:
                for alternative in urls[1:]:
                    api._attribute_source(merged,alternative,api.is_adult_url(alternative))
        if batch:
            batch.promoted.update(urls)
        valid.update(urls)
        added += len(urls)
        count += len(entries)*len(urls)
    return count,added
