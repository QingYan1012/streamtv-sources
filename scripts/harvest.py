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
from pathlib import Path
import time
import zlib

import v4_engine as engine

MAX_TEXT = 12 * 1024 * 1024
KEY = engine.url_stability_id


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
    return {"S":1, "A":1, "B":2, "C":4, "D":8}[grade(row["score"])]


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
        self.epoch = int(os.getenv("STREAMTV_SLOT") or time.time()) // 21600
        self.manual = set(manual)
        self.known = list(dict.fromkeys(manual + auto))
        self.path = root/"playlists"/".source-health.json"
        self.old = json.loads(self.path.read_bytes()) if self.path.exists() else {}
        self.cache = Path(os.environ["STREAMTV_HTTP_CACHE"])/"feeds-v1" if os.getenv("STREAMTV_HTTP_CACHE") else None
        self.metrics = {}
        self.times = {}
        self.duplicates = 0
        self.skipped = set()
        self.ingested = set()
        self.body_hashes = {}

    def fetch(self, api, url):
        start = time.monotonic()
        row = self.old.get(KEY(url), {})
        key = digest(url.encode())
        cache = self.cache/key if self.cache and url in self.known else None
        cached, meta = "", {}
        period = interval(row) if url not in self.manual else 1
        deferred = (int(key[:8],16)+self.epoch)%period
        if period==8 and deferred:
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
        except Exception:
            return "", "failed", time.monotonic()-start
        if not text:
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
        ordered = sorted(self.known, key=lambda u:(u not in self.manual,-self.old.get(KEY(u),{}).get("score",.5)))
        known = set(ordered)
        todo = iter(ordered)
        limit = 32 if os.getenv("GITHUB_ACTIONS") else 16
        window = []
        started = time.monotonic()
        extra_epg = []
        with ThreadPoolExecutor(49) as pool:
            global discovery_end
            discovery_end = time.monotonic()+105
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
                    todo = itertools.chain(todo, (url for url in dict.fromkeys(candidates) if url not in known))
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
                    self.metrics[url] = kind,elapsed
                    if kind in ("rotated","quarantined"):
                        self.skipped.add(url)
                    else:
                        window.append(kind=="failed" or elapsed>8)
                    if len(window)>=24 and os.getenv("GITHUB_ACTIONS"):
                        limit = max(24,limit-8) if sum(window)>6 else min(48,limit+4)
                        window.clear()
                    if text:
                        yield url,text
        self.times["downloads"] = round(time.monotonic()-self.start,2)

    def finish(self, entries, passed, valid):
        def sources(e):
            return set(e.source_urls or ([e.source_url] if e.source_url else []))
        checked = Counter(src for e in entries for src in sources(e))
        ok, unique = Counter(), Counter()
        for entry in passed:
            urls = sources(entry)
            ok.update(urls)
            if len(urls)==1:
                unique.update(urls)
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
            changed = self.epoch if kind=="downloaded" else old.get("changed",self.epoch)
            fresh = min(1,max(0,1-(self.epoch-changed)/16))
            raw = score(ok[url],checked[url],unique[url],stable,fresh,seconds) if kind!="failed" and (checked[url] or url in self.ingested) else 0
            rows[key] = dict(score=round(.6*old.get("score",raw)+.4*raw,4),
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
        self.path.write_text(json.dumps(rows,separators=(",",":")),encoding="utf8")
        self.scores = {key:r["score"] for key,r in rows.items()}
        return dict(seconds=self.times, duplicate_candidates=self.duplicates, tiers=dict(Counter(grade(r["score"]) for r in rows.values())),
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
    batch.times["queue"] = round(time.monotonic()-batch.start-batch.times["collection"],2)
    start = time.monotonic()
    with ThreadPoolExecutor(1) as pool:
        future = (pool.submit(prefetch_epg,api,root,args.repo,epg)
                  if os.getenv("STREAMTV_STAGE") else None)
        passed, stats = api.regional.snapshot(entries,api.probe_streams_async,args.timeout,
                                               args.workers,deadline,api.is_adult_entry)
        batch.times["probe"] = round(time.monotonic()-start,2)
        try:
            feeds = future.result() if future else None
        except Exception as exc:
            print("EPG prefetch unavailable",type(exc).__name__)
            feeds = None
    return passed, stats, feeds

def retain(select, batch, valid, manual, auto, hits, previous, cap):
    # Skipped downloads and deferred probes are not new failure evidence.
    neutral = batch.skipped | batch.unmeasured
    counts = dict(hits)
    for url in neutral & auto:
        counts.setdefault(url,1)
    kept, streaks = select(valid,manual,auto,counts,previous,cap)
    for url in neutral.intersection(kept):
        if url in previous and not hits.get(url):
            streaks[url] = previous[url]
    return kept, streaks

def candidate(api, batch, url, text, seen):
    # Equal content should contribute all sources, without parsing the list twice.
    key = digest(text.encode())
    if key in seen:
        batch.duplicates += 1
        if seen[key] is not None:
            seen[key][0].append(url)
        return
    parsed = api.parse_playlist(text)
    seen[key] = ([url],parsed) if len(parsed)>=10 else None


async def curate(api, groups):
    """Keep the 2/12 media gate. Share host limits across candidate lists."""
    if not groups:
        return []
    pool = api.AsyncHttpPool(max_per_host=8,verify_ssl=False)
    gate = asyncio.Semaphore(4)
    async def check(group):
        urls,entries = group
        async with gate:
            sample = entries[::max(1,len(entries)//12)][:12]
            good = await api.probe_streams_async(sample,timeout=3.5,concurrency=12,
                                                 log_progress=False,pool=pool)
            return group if len(good)>=2 else None
    try:
        return await asyncio.gather(*(check(g) for g in groups.values() if g))
    finally:
        await pool.close()


def merge_candidates(api, groups, by_url, valid):
    if not groups:
        return 0,0
    count = added = 0
    for group in asyncio.run(curate(api,groups)):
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
        valid.update(urls)
        added += len(urls)
        count += len(entries)*len(urls)
    return count,added
