"""Multi-region IPTV quality checks. The relay contains data only, never code."""
import argparse
import collections
from concurrent.futures import ThreadPoolExecutor
import urllib.parse
import asyncio
import datetime as dt
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

import v4_engine as engine
import channel_guard
import joint_probe
import domestic_guard
import relay_transport
import probe_tuning

REQUEST = "candidates.json.gz"
RESPONSE = "domestic.json.gz"
HK_PACKS = ("hongkong", "hongkong_hq", "hongkong_stable", "hongkong_global")
RESPONSES = {"domestic": RESPONSE, "hongkong": "hongkong.json.gz"}
LIMIT = 120_000
PACKS = ("domestic", "domestic_hq", "overseas", "overseas_hq", "global")


STABLE = ("domestic_stable", "overseas_stable", "global_stable")
SOURCE_RATES = {}


def deadline(seconds, reserve=0):
    target = int(os.getenv("STREAMTV_SLOT") or 0)
    # A late start still needs time to produce fresh feeds. Never wait for a past slot.
    if target and reserve:
        seconds = min(seconds, max(0, target - time.time() - reserve))
    return time.monotonic() + seconds


def route_id(url):
    return hashlib.blake2s(url.encode("utf8"), digest_size=12).hexdigest()


def source_score(url, hits):
    return hits * (.5 + SOURCE_RATES.get(engine.url_stability_id(url), .5))


def order(root, entries, history, quality, normalize, bucket, batch=None):
    path = root / "playlists/.quality-overseas.json"
    rates = json.loads(path.read_bytes()) if path.exists() else {}
    scores = root / "playlists/.source-rates.json"
    SOURCE_RATES.clear()
    if scores.exists():
        SOURCE_RATES.update(json.loads(scores.read_bytes()))
    # Spread repeat failures over slots. New hosts still get exploration capacity.
    core, regular, fresh = [], [], []
    follow_up=getattr(batch,"review_routes",set())
    review=[]
    # Use recent exact URL observations, not a cached verdict or a host-wide ban.
    # Ignore stale history on long outages. Slots may have irregular timestamps.
    now = int(os.getenv("STREAMTV_SLOT") or time.time())
    epoch = now // 21600
    window = sum(1 << i for i,t in enumerate(rates.get("times", [])[:128])
                 if 0 <= now-t <= 7*86400)
    routes = rates.get("routes", {})
    domestic = joint_probe.recent_domestic(root, now) if batch is not None else set()
    if batch is not None:
        batch.domestic_memory = domestic
    counters = collections.Counter()
    if batch is not None:
        batch.summary["probe_policy"] = counters
    trusted = set()
    ordered = list(engine.probe_order(entries, history, quality, normalize, bucket))
    for e in ordered:
        uid = route_id(e.url)
        checked, passed = routes.get(uid, (0,0))
        checked &= window
        passed &= checked
        if checked.bit_count() >= 3 and passed & 1 and passed.bit_count()*5 >= checked.bit_count()*4:
            trusted.add((normalize(e.name), bool(e.is_adult)))
    for e in ordered:
        uid = route_id(e.url)
        record = routes.get(uid)
        checked, passed = record or (0, 0)
        checked &= window
        passed &= checked
        channel = normalize(e.name)
        key = (channel, bool(e.is_adult))
        focus = bucket(e) in ("cctv", "local", "satellite") or e.group in ("卫视频道","4K/超高清")
        domestic_hit = uid in domestic and not e.is_adult
        protected = focus or domestic_hit or channel in getattr(batch, "gaps", ())
        review_due = engine.url_stability_id(e.url) in follow_up
        n = checked.bit_count()
        if n:
            counters["history_hits"] += 1
        reliable = n >= 3 and passed & 1 and passed.bit_count()*5 >= n*4
        low = n >= 6 and passed.bit_count()*5 <= n and not (passed & (checked & -checked))
        e._probe_tier = 0 if review_due or reliable or protected else 2 if low else 1
        if review_due:
            review.append(e)
            continue
        # Preserve the existing quarantine. Extend only for weak redundant lines.
        period = cooldown(*record) if window and record and quarantined(*record) else 1
        phase = int(uid,16)+epoch
        if phase % period and domestic_hit and counters["domestic_rechecks"] < 1200:
            counters["domestic_rechecks"] += 1
            period = 1
        if phase % period:
            counters["quarantine_skipped"] += 1
            continue
        if low and not protected and key in trusted:
            cycle = max(period, 28 if n>=16 and not passed else 16 if n>=12 else 8 if n>=8 else 4)
            if phase % cycle:
                counters["redundant_skipped"] += 1
                continue
            counters["redundant_rechecks"] += 1
        if reliable:
            counters["proven_priority"] += 1
        if not record and engine.url_stability_id(e.url) not in history and (int(uid,16)+epoch)%4==0:
            fresh.append(e)
        elif focus:
            core.append(e)
        else:
            regular.append(e)
    if batch and batch.gaps:
        def need(e):
            key = normalize(e.name)
            hosts=batch.hosts.get(key,())
            if key not in batch.gaps:
                return 3
            if urllib.parse.urlsplit(e.url).hostname in hosts:
                return 2
            return 0 if len(hosts)<2 else 1
        fresh.sort(key=need)
    # Preserve room for general channels when the time budget is short.
    # One in ten slots for unseen candidates, backfill unused quotas.
    core, regular, fresh = map(collections.deque,(core,regular,fresh))
    review=collections.deque(review)
    while core or regular or review:
        for group in (core,regular,core,regular,core,regular,core,regular,review if review else core,fresh):
            if group:
                yield group.popleft()
    yield from fresh


def cooldown(checked, passed):
    misses = 0
    while checked and not (passed & (checked & -checked)):
        checked &= checked-1
        misses += 1
    return 8 if misses>=8 else 4 if misses>=5 else 2 if misses>=3 else 1


def quarantined(checked, passed):
    for _ in range(3):
        if not checked or passed & (checked & -checked):
            return False
        checked &= checked-1
    return True


def track(root, name, rows, data, hits):
    path = root / "playlists" / (".quality-" + name + ".json")
    old = json.loads(path.read_bytes()) if path.exists() else {}
    now = int(data["time"])
    times = [now] + [t for t in old.get("times", []) if now-30*86400 < t < now][:127]
    shift = int(not old.get("times") or old["times"][0] != now)
    mask = (1 << len(times))-1
    routes = {k:[(c << shift)&mask, (h << shift)&mask] for k,(c,h) in old.get("routes",{}).items()
              if (c << shift)&mask}
    for i in data["checked"]:
        uid = route_id(rows[i][1])
        rec = routes.setdefault(uid,[0,0])
        rec[0] |= 1
        rec[1] |= int(i in hits)
    path.write_text(json.dumps(dict(times=times,routes=routes),separators=(",",":")),encoding="utf8")
    good = set()
    summary = {}
    for days in (7,30):
        window = (1 << sum(t > now-days*86400 for t in times))-1
        total = sum((c&window).bit_count() for c,h in routes.values())
        passed = sum((h&window).bit_count() for c,h in routes.values())
        summary[str(days)] = dict(checked=total,passed=passed)
        for uid,(c,h) in routes.items():
            n = (c&window).bit_count()
            if days == 7 and n >= 3 and (h&window).bit_count() >= .8*n:
                good.add(uid)
            if days == 30 and (h&window).bit_count() < .7*n:
                good.discard(uid)
    summary["quarantined"] = sum(quarantined(c,h) for c,h in routes.values())
    return good, summary


def shortlist(entries, limit=100):
    import sync
    # Sample actual packaged routes across the entire playlist.
    chosen, _ = sync._package_subset(entries, max_per_channel=5, group_order=sync.GROUP_ORDER)
    return [chosen[j*len(chosen)//limit] for j in range(limit)] if len(chosen)>limit else chosen


def save(path, obj):
    temp = path.with_suffix(".part")
    with gzip.open(temp, "wt", encoding="utf8", compresslevel=3) as out:
        json.dump(obj, out, ensure_ascii=False, separators=(",", ":"))
    temp.replace(path)


def load(path):
    with gzip.open(path, "rb") as f:
        data = f.read(100_000_001)
    if len(data) > 100_000_000:
        raise ValueError("oversize relay file")
    return json.loads(data)


def relay(repo, path, upload=False, previous=None, *, downloads=False):
    return relay_transport.transfer(repo, path, upload, previous, downloads=downloads)


def snapshot(entries, probe_fn, timeout, workers, deadline, adult, domestic_memory=(), batch=None):
    """Hook at the last point before overseas testing, not after overseas filtering."""
    dest = os.getenv("STREAMTV_STAGE")
    if not dest:
        return engine.run_probes(entries, probe_fn, timeout, workers, deadline)
    root = Path(dest)
    import sync
    eligible = (e for e in entries if not adult(e))
    now = int(os.getenv("STREAMTV_SLOT") or time.time())
    policy = {}
    arranged = joint_probe.request_order(eligible, domestic_memory, route_id,
                                         sync.classify_cn_bucket, sync.normalize_name,
                                         joint_probe.weak_domestic(Path.cwd(),now), now//21600, policy,
                                         probe_tuning.uncovered(Path.cwd(),now))
    rows = [[e.name, e.url, e.group, e.tvg_id, e.tvg_logo] for e in arranged]
    recovery = domestic_guard.prior_candidates(batch.root,rows,policy,sync) if batch is not None else {}
    save(root / "local.gz", rows)
    save(root / REQUEST, {"return_by": int(os.getenv("STREAMTV_RETURN_BY") or 0), "domestic_policy": policy, "recovery": recovery, "hongkong_enabled": os.getenv("HK_NODE_ENABLED") == "true", "id": os.environ["STREAMTV_JOB"], "time": int(time.time()),
                          "slot": int(os.getenv("STREAMTV_SLOT") or 0), "items": [r[:3] for r in rows]})
    passed, stats = engine.run_probes(entries, probe_fn, timeout, workers, deadline)
    if batch is not None:
        import quality_probe
        passed = quality_probe.recheck_new(sync,batch,passed,deadline)
    counts = collections.Counter(src for e in entries for src in (e.source_urls or [e.source_url]) if src)
    ok = collections.Counter(src for e in passed for src in (e.source_urls or [e.source_url]) if src)
    for src, n in counts.items():
        key = engine.url_stability_id(src)
        SOURCE_RATES[key] = round(.6 * SOURCE_RATES.get(key, .5) + .4 * ok[src]/n, 4)
    if os.getenv("STREAMTV_SLOT"):
        Path("playlists").mkdir(exist_ok=True)
        Path("playlists/.source-rates.json").write_text(json.dumps(SOURCE_RATES),encoding="utf8")
    save(root / "overseas.gz", measure(rows, entries, passed, adult))
    return passed, stats


def measure(rows, checked, passed, adult):
    index = {r[1]: i for i, r in enumerate(rows)}
    hits = [[index[e.url], e.latency_ms or 1, min(10000000, max(0, int(e.bitrate_kbps))), min(65535, max(0, int(e.height))), min(10000, max(0, int(e.fps or 0)))]
            for e in passed if e.url in index and not adult(e)]
    return {"checked": [index[e.url] for e in checked if e.url in index],
            "hits": hits, "time": int(time.time())}


def candidates(request, region="domestic"):
    import sync
    rows = request["items"]
    if not isinstance(rows, list) or not 0 < len(rows) <= LIMIT:
        raise ValueError("candidate count")
    out = []
    count = request.get("domestic_policy",{}).get("scheduled",len(rows)) if region == "domestic" else len(rows)
    if type(count) is not int or not 0 < count <= len(rows):
        raise ValueError("Invalid probe count")
    for name, url, group in rows[:count]:
        if not all(isinstance(x, str) and len(x) <= 8192 and not re.search(r"[\x00-\x1f]", x)
                   for x in (name, url, group)):
            continue
        if not url.startswith(("http://", "https://")) or sync.is_invalid_or_private_stream(url):
            continue
        e = sync.ChannelEntry(name, url, group)
        if not sync.is_adult_entry(e):
            out.append(e)
    return out


def inspect_frames(raw, check_audio=False, fingerprint=None):
    """Read only pipe input and bound the number and size of output frames."""
    proc = subprocess.run([
        "ffmpeg","-nostdin","-v","info","-protocol_whitelist","pipe","-threads","1",
        "-filter_threads","1","-i","pipe:0","-map","0:v:0","-vf","scale=32:18,format=gray",
        "-frames:v","8","-threads","1","-f","rawvideo","pipe:1"],
        input=raw,timeout=6,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
        env={k:v for k,v in os.environ.items() if "TOKEN" not in k})
    ok,flags = frame_flags(proc.stdout,proc.stderr)
    if fingerprint is not None and ok and "black" not in flags:
        fingerprint["visual"]=hashlib.sha256(proc.stdout[-576:]).hexdigest()
    if check_audio and ok and b"Audio:" in proc.stderr:
        import array
        try:
            audio = subprocess.run(["ffmpeg","-nostdin","-v","error","-protocol_whitelist","pipe",
                "-threads","1","-i","pipe:0","-map","0:a:0","-t","0.5","-ac","1","-ar","8000",
                "-f","s16le","pipe:1"],input=raw,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                timeout=2,env={k:v for k,v in os.environ.items() if "TOKEN" not in k})
            samples = array.array("h",audio.stdout)
            if len(samples)<800 or audio.returncode:
                flags.append("audio_error")
            elif max(map(abs,samples))<=8:
                flags.append("quiet")
        except (OSError,subprocess.TimeoutExpired,ValueError):
            flags.append("audio_error")
    return ok,flags


def frame_flags(pixels,log):
    size = 32*18
    frames = [pixels[i:i+size] for i in range(0,len(pixels)-size+1,size)]
    if len(frames)<3:
        return False,["no_video" if b"Video:" not in log and b"Audio:" in log else "decode_error"]
    warnings = []
    if b"Audio:" not in log:
        warnings.append("audio_unseen")
    if b"corrupt" in log.lower() or b"error while decoding" in log.lower():
        warnings.append("corrupt")
    if max(map(max,frames))<24:
        warnings.append("black")
    elif len(frames)>=6 and len(set(frames))==1:
        warnings.append("static")
    return True,warnings


def sample_groups(rows,hits,extra):
    regular = [hits[i*len(hits)//100] for i in range(100)] if len(hits)>100 else hits
    taken = {h[0] for h in regular}
    focus = []
    if extra:
        seen = set()
        for h in hits:
            name,_,group = rows[h[0]][:3]
            if h[0] not in taken and name not in seen and re.search(
                    "央视|CCTV|卫视|地方|体育|港澳台|香港|澳门|台湾|4K|超高清",name+group,re.I):
                focus.append(h)
                seen.add(name)
        cap = min(60,max(12,len(focus)//20))
        if len(focus)>cap:
            offset = int(os.getenv("STREAMTV_SLOT") or time.time())//21600
            focus = [focus[(i*len(focus)//cap+offset)%len(focus)] for i in range(cap)]
    return regular,focus


async def decode_sample(rows,hits,until=None,*,extra=False,evidence=None):
    import sync
    if not shutil.which("ffmpeg"):
        return {"attempts":0,"decoded":0,"unavailable":True}
    pool = sync.AsyncHttpPool(max_per_host=2)
    gate = asyncio.Semaphore(12)
    until = until or time.monotonic()+85

    async def one(i, check_audio):
        async with gate:
            remaining = until-time.monotonic()
            if remaining<7:
                return None
            pair = False
            part = None
            duration = 0
            try:
                url = rows[i][1]
                async with asyncio.timeout(min(10,remaining)):
                    for _ in range(3):
                        status,_,raw,final = await pool.fetch(url,max_bytes=524288,timeout=3)
                        if status not in (200,206) or not raw:
                            return False,["unavailable"],pair
                        if not raw.lstrip(b"\xef\xbb\xbf \r\n\t").startswith(b"#EXTM3U"):
                            if pair and not sync._inspect_media_chunk(raw,"")[0]:
                                return False,["segment_error"],pair
                            visual={} if evidence is not None else None
                            ok,flags = await asyncio.to_thread(inspect_frames,raw,check_audio,visual)
                            if evidence is not None:
                                import quality_probe
                                evidence[i]=await asyncio.to_thread(quality_probe.evidence,raw,part,ok,flags,inspect_frames)
                                evidence[i].update(visual)
                                if not evidence[i].get("kbps") and pair and duration>=.4 and len(raw)<524288:
                                    evidence[i]["kbps"]=round(len(raw)*8/1000/duration)
                            return ok,flags,pair
                        playlist = raw.decode("utf-8-sig","ignore")
                        url = sync._select_best_hls_target(playlist,final)[0]
                        if "#EXTINF" in playlist:
                            segments = [line.strip() for line in playlist.splitlines()
                                        if line.strip() and not line.startswith("#")]
                            if len(segments)>=2 and segments[-1]!=segments[-2]:
                                pair = True
                                url = urllib.parse.urljoin(final,segments[-2])
                                lengths=re.findall(r"(?m)^#EXTINF:([0-9]+(?:\.[0-9]+)?)",playlist)
                                if len(lengths)==len(segments):
                                    duration=float(lengths[-2])
                                nxt = urllib.parse.urljoin(final,segments[-1])
                                code,_,part,_ = await pool.fetch(nxt,max_bytes=524288 if evidence is not None else 32768,timeout=3)
                                if code not in (200,206) or not sync._inspect_media_chunk(part,"")[0]:
                                    return False,["segment_error"],pair
            except (TimeoutError,subprocess.TimeoutExpired):
                return False,["timeout"],pair
            except Exception:
                return False,["unavailable"],pair
            return False,["playlist_depth"],pair

    async def run(group, check_audio=False):
        results = await asyncio.gather(*(one(h[0],check_audio) for h in group))
        if evidence is not None:
            for hit,item in zip(group,results):
                if item is not None and not item[0]:
                    evidence.setdefault(hit[0],dict(decoded=False,flags=item[1]))
        tested = [item for item in results if item is not None]
        return dict(attempts=len(tested),decoded=sum(int(x[0]) for x in tested),
                    pairs=sum(x[2] for x in tested),skipped=len(group)-len(tested),
                    flags=dict(collections.Counter(f for _,flags,_ in tested for f in flags)))
    try:
        regular,focus = sample_groups(rows,hits,extra)
        result = await run(regular)
        if focus:
            result["focus"] = await run(focus,True)
        return result
    finally:
        await pool.close()


def node_once(repo, workers, last, folder, region="domestic"):
    import sync
    path = folder / REQUEST
    asset = relay(repo, path, previous=last)
    if asset == last:
        return last
    request = load(path)
    if region == "hongkong" and request.get("hongkong_enabled") is not True:
        return asset
    job = request["id"]
    age = time.time()-request["time"]
    if not re.fullmatch(r"[0-9]+-[0-9]+", job) or not 0 <= age <= 2700:
        relay_transport.log("expired_request",region=region)
        return asset
    stamp = hashlib.sha256(path.read_bytes()).hexdigest()
    # Opt-in persistent state contains measurements and identifiers only, never source URLs.
    state = Path(os.getenv("STREAMTV_NODE_STATE") or folder)
    state.mkdir(parents=True,exist_ok=True)
    response = state / RESPONSES[region]
    marker = response.with_suffix(".sent")
    if response.exists():
        saved = load(response)
        if saved.get("id") == job and saved.get("digest") == stamp:
            if marker.exists() and marker.read_text(encoding="ascii")==stamp:
                return asset
            relay(repo, response, True)
            marker.write_text(stamp,encoding="ascii")
            relay_transport.log("recovered_upload",region=region,job=job,hits=len(saved["hits"]))
            return asset
    # A restarted node may still finish a shorter batch within a live return window.
    if age > 1800 and not request.get("return_by"):
        return asset
    items = candidates(request,region)
    if probe_tuning.scan_seconds(request,time.time()) < 30:
        relay_transport.log("missed_window",region=region,job=job)
        return asset
    exit_status = probe_tuning.mainland_exit() if region=="domestic" else "unknown"
    seconds = probe_tuning.scan_seconds(request,time.time())
    if region != "domestic":
        seconds = min(1440,seconds)
    if seconds < 30:
        return asset
    limit = min(workers,64 if region=="domestic" else 32)
    relay_transport.log("probing",region=region,job=job,candidates=len(items),ceiling=limit,seconds=seconds)
    if region=="domestic":
        ok,stats = domestic_guard.run(request,items,seconds,limit,sync)
    else:
        ok,stats = engine.run_probes(items,sync.probe_streams_async,4,limit,time.monotonic()+seconds)
    result = measure(request["items"], items, ok, sync.is_adult_entry)
    if region=="domestic":
        rescue = stats.get("probe_tuning",{}).get("rescue",{})
        relay_transport.log("rescue",job=job,**rescue)
    def classify(row):
        entry = sync.ChannelEntry(*row[:3])
        bucket = sync.classify_cn_bucket(entry)
        return bucket if bucket in ("local","satellite","cctv") else "other"
    sample_hits = probe_tuning.stratified(request["items"],result["hits"],classify)
    result["tuning"] = dict(stats.get("probe_tuning",{}), seconds=seconds, exit=exit_status, version=7, relay=relay_transport.telemetry(),
                            feedback=stats.get("probe_feedback",{}),
                            strata=dict(collections.Counter(classify(request["items"][h[0]]) for h in sample_hits)))
    relay_transport.log("concurrency",job=job,peak=result["tuning"].get("peak",0),
                        mean=result["tuning"].get("mean_x100",0)/100,exit=exit_status)
    relay_transport.log("coverage", job=job, initial=result["tuning"].get("initial",0),
                        checked=len(items),passed=len(ok),seconds=seconds)
    result.update(region=region, id=job, digest=stamp, failures=stats.get("probe_failures", {}),
                  sample=asyncio.run(decode_sample(request["items"], sample_hits)))
    save(response, result)
    relay(repo, response, True)
    marker.write_text(stamp,encoding="ascii")
    relay_transport.log("uploaded",region=region,job=job,passed=len(ok),checked=len(items))
    return asset


def node(args):
    if os.name == "nt":
        import ctypes
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateMutexW.restype = ctypes.c_void_p
        handle = kernel.CreateMutexW(None, False, "Local\\StreamTV-Domestic-Probe")
        if not handle:
            raise ctypes.WinError(ctypes.get_last_error())
        if ctypes.get_last_error() == 183:
            print("Domestic node already running", flush=True)
            return
    relay_transport.log("started",region=args.region,ceiling=min(64 if args.region=="domestic" else 32,args.workers))
    last = None
    with tempfile.TemporaryDirectory() as tmp:
        while True:
            try:
                current = node_once(os.getenv("REGION_REPO", ""), args.workers, last, Path(tmp), args.region)
                if current != last:
                    relay_transport.log("request_seen",region=args.region)
                last = current
            except Exception as exc:
                relay_transport.log("cycle_error",kind=type(exc).__name__)
                if args.once:
                    raise
            if args.once:
                return
            time.sleep(35)


def validate(data, rows):
    checked = set(data["checked"])
    if not checked or len(checked) != len(data["checked"]) or any(
            type(i) is not int or not 0 <= i < len(rows) for i in checked):
        raise ValueError("Invalid checked set")
    hits = {}
    for i, ms, kb, height, fps in data["hits"]:
        if type(i) is not int or i not in checked or i in hits or not all(
                type(x) is int and 0 <= x <= maximum
                for x, maximum in zip((ms, kb, height, fps), (120000, 10000000, 65535, 10000))):
            raise ValueError("Invalid measurement")
        hits[i] = (ms, kb, height, fps)
    return hits


def timestamp(value):
    return dt.datetime.fromtimestamp(value, dt.timezone.utc).isoformat()


def region_history(root, name, rows, data, hits):
    path = root / "playlists" / (".history-" + name + ".json")
    old = json.loads(path.read_text(encoding="utf8")) if path.exists() else {}
    def key(i):
        return engine.url_stability_id(rows[i][1])
    with tempfile.TemporaryDirectory() as tmp:
        result = engine.update_and_save_stability(
            Path(tmp), old, {key(i): x[0] for i,x in hits.items()},
            checked={key(i) for i in data["checked"]}, cap=LIMIT)
    path.write_text(json.dumps(result, separators=(",", ":")), encoding="utf8")
    return result


def route_priority(base, votes):
    """Keep audio, consecutive success and latency tiers first, then prefer multi-region passes."""
    def priority(entry):
        rank = base(entry)
        return (*rank[:3], -votes.get(entry.url, 0), *rank[3:])
    return priority


def package(root, status, rows, hits, history, region, votes=None):
    import sync
    entries = []
    for i, (ms, kb, height, fps) in hits.items():
        name, url, group, tvg, logo = rows[i]
        e = sync.ChannelEntry(name, url, group, tvg_id=tvg, tvg_logo=logo,
                              latency_ms=ms, bitrate_kbps=kb, height=height, fps=fps)
        if not sync.is_adult_entry(e) and not sync.is_ad_entry(e):
            entries.append(e)
    prev = sync._STABILITY_MAP
    try:
        sync._STABILITY_MAP = history
        for key in ([region] if region in ("global","hongkong_global") or region.endswith("_stable") else [region, region+"_hq"]):
            subset = [e for e in entries if sync.is_high_bitrate_entry(e)] if key.endswith("_hq") else entries
            selected, count = sync._package_subset(subset, max_per_channel=5, group_order=sync.GROUP_ORDER,
                                                    votes=votes)
            url = status["subscription_url"].rsplit("/", 1)[0] + "/playlists/" + key + ".m3u"
            epg = status.get("epg", {}).get("subscription_url") or sync.DEFAULT_EPG_URL
            for suffix, text in ((".m3u", sync.render_m3u(selected, url, epg)), (".txt", sync.render_txt(selected))):
                sync.atomic_write_text(root / "playlists" / (key+suffix), text)
            status["categories"][key] = {"streams": len(selected), "channels": count}
    finally:
        sync._STABILITY_MAP = prev


def combine(root, previous, rows, foreign, domestic=None, *, stages=None, hongkong=None):
    path = root / "status.json"
    status = json.loads(path.read_text(encoding="utf8"))
    channel_guard.load(root)
    states = status["regions"] = {}
    for key in PACKS + STABLE + HK_PACKS:
        if key in previous.get("categories", {}):
            status["categories"][key] = previous["categories"][key]
    valid = {}
    good = {}
    for name, data in (("overseas", foreign), ("domestic", domestic), ("hongkong", hongkong)):
        old = previous.get("regions", {}).get(name, {})
        states[name] = {**old, "state": "stale" if old.get("checked_at") else "unavailable"}
        if not data:
            if name == "hongkong" and not old.get("checked_at") and os.getenv("HK_NODE_ENABLED") != "true":
                states[name]["state"] = "disabled"
            continue
        hits = validate(data, rows)
        if name=="domestic" and data.get("tuning",{}).get("exit")=="outside":
            print("::warning::Domestic exit outside mainland. Retaining previous subscriptions.")
            continue
        if not hits or len(hits) < old.get("passed", 0)*0.5:
            continue
        good[name], history_stats = track(root, name, rows, data, hits)
        history = region_history(root, name, rows, data, hits)
        valid[name] = (hits, history)
        states[name] = {"state": "ready", "checked_at": timestamp(data["time"]),
                        "candidates": len(rows), "checked": len(data["checked"]), "passed": len(hits),
                        "pass_pct": engine.percent(len(hits), len(data["checked"])),
                        "rolling": history_stats,
                        "failures": {k:v for k,v in data.get("failures", {}).items()
                                     if k in ("dns","dns_hold","tls","restricted","timeout","network","media","http","empty","host_skip","segment","other","region_or_legal","access_denied","restricted_media")
                                     and type(v) is int and 0 <= v <= LIMIT},
                        "sample": data.get("sample", {})}
    votes = collections.Counter(rows[i][1] for hits, _ in valid.values() for i in hits)
    for name, (hits, history) in valid.items():
        preference = joint_probe.regional_votes(rows, hits, good[name], votes, route_id)
        package(root, status, rows, hits, history, name, preference)
        stable = {i:x for i,x in hits.items() if route_id(rows[i][1]) in good[name]}
        package(root, status, rows, stable, history, name+"_stable", votes)
        states[name]["cross_passed"] = sum(votes[rows[i][1]] > 1 for i in hits) if len(valid)>1 else None
    if "hongkong" in valid and "overseas" in valid:
        hk, history = valid["hongkong"]
        shared = {i:x for i,x in hk.items() if i in valid["overseas"][0]}
        package(root, status, rows, shared, history, "hongkong_global", votes)
        states["hongkong_global"] = {"state":"ready","checked_at":timestamp(min(hongkong["time"], foreign["time"]))}
    elif "hongkong_global" in previous.get("regions",{}):
        states["hongkong_global"] = {**previous["regions"]["hongkong_global"], "state":"stale"}
    if "domestic" in valid and "overseas" in valid:
        a, ah = valid["domestic"]
        b, bh = valid["overseas"]
        both = {i: (max(a[i][0], b[i][0]), *[min(x,y) for x,y in zip(a[i][1:], b[i][1:])])
                for i in sorted(a.keys() & b.keys())}
        history = {k:[ah[k][0] & bh[k][0], max(ah[k][1], bh[k][1])] for k in ah.keys() & bh.keys()}
        package(root, status, rows, both, history, "global")
        common = good["domestic"] & good["overseas"]
        package(root, status, rows, {i:x for i,x in both.items() if route_id(rows[i][1]) in common},
                history, "global_stable")
        states["global"] = {"state": "ready", "checked_at": timestamp(min(domestic["time"], foreign["time"]))}
    else:
        old = previous.get("regions", {}).get("global", {})
        states["global"] = {**old, "state": "stale" if old.get("checked_at") else "unavailable"}
    import sync
    channel_guard.clean_retained(root,status,PACKS+STABLE+HK_PACKS,sync,engine)
    channel_guard.finish(root,status,sync,engine)
    joint_probe.receipt(status, stages, domestic, valid, foreign)
    domestic_guard.audit(root,status,previous)
    if domestic:
        audit = status["domestic_receipt"]
        indices = domestic["checked"]
        audit["channels_checked"] = len({sync.normalize_name(rows[i][0]) for i in indices})
        audit["channels_total"] = len({sync.normalize_name(r[0]) for r in rows[:audit.get("scheduled") or len(rows)]})
        audit["decode_failed"] = max(0,domestic.get("sample",{}).get("attempts",0)-domestic.get("sample",{}).get("decoded",0))
        audit["failures"] = {k:v for k,v in domestic.get("failures",{}).items()
                             if k in ("dns","dns_hold","tls","restricted","network","timeout","http","segment","media","host_skip","empty","access_denied")
                             and type(v) is int and 0<=v<=LIMIT}
    print("Domestic receipt",json.dumps(status["domestic_receipt"]),flush=True)
    status["retest"] = foreign.get("retest", {})
    if states["domestic"]["state"] != "ready":
        print("::warning::No fresh domestic package. Check relay pickup, return and quality threshold.")
        status["domestic_alert"] = ("rejected" if domestic else
                                    (stages or {}).get("relay", "no_result"))
    if stages:
        status["stages"] = {**stages, "package": timestamp(time.time())}
        if "performance" in status:
            seconds = status["performance"]["seconds"]
            seconds["ready"] = round(time.time()-dt.datetime.fromisoformat(stages["collection"]).timestamp(),2)
            seconds["regional"] = max(0,round(seconds["ready"]-seconds["total"],2))
    path.write_text(json.dumps(status, ensure_ascii=False, indent=2)+"\n", encoding="utf8")


def receive(repo, folder, rows, until, region="domestic"):
    digest = hashlib.sha256((folder / REQUEST).read_bytes()).hexdigest()
    last = None
    while time.monotonic() < until:
        try:
            last = relay(repo, folder / RESPONSES[region], previous=last)
            data = load(folder / RESPONSES[region])
            if (data.get("region","domestic") == region and data["id"] == os.environ["STREAMTV_JOB"] and data["digest"] == digest
                    and -90 <= time.time()-data["time"] <= 2700):
                validate(data, rows)
                sample = data["sample"]
                if 0 <= int(sample["decoded"]) <= int(sample["attempts"]) <= 100:
                    data["sample"] = {k:int(sample[k]) for k in ("decoded","attempts")}
                    data["tuning"] = probe_tuning.public_tuning(data.get("tuning"))
                    return data
        except Exception as exc:
            print("Waiting for", region, type(exc).__name__, flush=True)
        time.sleep(min(25, max(0, until-time.monotonic())))
    return None


async def retest(rows, pool, until):
    import sync
    if not pool or until - time.monotonic() < 12:
        return {}
    chosen = [pool[i*len(pool)//100] for i in range(100)] if len(pool)>100 else pool
    items = [sync.ChannelEntry(*rows[h[0]][:3]) for h in chosen]
    budget = engine.ProbeBudget(until-8)
    passed = await sync.probe_streams_async(items,timeout=4,concurrency=16,budget=budget,log_progress=False)
    return dict(checked=budget.started,passed=len(passed))


async def samples(rows,pool,end):
    return await asyncio.gather(retest(rows,pool,end), decode_sample(rows,pool,end,extra=True))


def return_window(until, downloaded, previous, late, now):
    # No download is only a hint. Keep sending every batch so a returning node can recover.
    if downloaded == 0:
        return min(until, now + 65)
    if late and downloaded is None and previous != "ready":
        return min(until, now + 65)
    return until


def receive_domestic(repo, folder, rows, until, full_window, downloads):
    result = receive(repo, folder, rows, until)
    # A cached zero count can arrive before the node picks up the asset.
    if result is None and until < full_window and full_window-time.monotonic() > 70:
        try:
            downloads = relay(repo, folder / REQUEST, downloads=True)
        except Exception as exc:
            print("Relay pickup retry failed", type(exc).__name__, flush=True)
        if downloads:
            result = receive(repo, folder, rows, full_window)
    return result, downloads


def progress(label):
    print(label,flush=True)
    if os.getenv("RUNNER_TEMP"):
        with (Path(os.environ["RUNNER_TEMP"])/"streamtv-stage").open("a",encoding="utf8") as f:
            print("- "+label,file=f)


def assemble(root,folder,previous,rows,foreign,domestic,stages,hongkong):
    # Local to this runner. Never cache relay candidates or unpublished streams on GitHub.
    files = ("status.json","live.m3u","live.txt","adult.m3u","adult.txt","playlists")
    for attempt in range(2):
        target = folder/("assembly-"+str(attempt))
        target.mkdir()
        for key in files:
            src = root/key
            if src.is_dir():
                shutil.copytree(src,target/key)
            elif src.exists():
                shutil.copy2(src,target/key)
        try:
            combine(target,previous,rows,foreign,domestic,stages=stages,hongkong=hongkong)
            break
        except OSError:
            if attempt:
                raise
            progress("Packaging I/O error. Restoring the current collection and probe checkpoint.")
    for key in files:
        src = target/key
        if src.is_dir():
            shutil.copytree(src,root/key,dirs_exist_ok=True)
        elif src.is_file():
            shutil.copy2(src,root/key)


def prepare():
    root = Path.cwd()
    previous = json.loads((root/"status.json").read_text(encoding="utf8"))
    repo = os.getenv("REGION_REPO")
    started = timestamp(time.time())
    target = int(os.getenv("STREAMTV_SLOT") or 0)
    # Late fallback runs cannot meet the original gate. Keep sufficient scan time.
    late = target and target - time.time() < 30*60
    if late:
        os.environ["STREAMTV_SLOT"] = str(int(time.time()) + 32*60)
    until = deadline(41*60, 110)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        env = dict(os.environ, STREAMTV_STAGE=tmp, STREAMTV_RETURN_BY=str(int(time.time()+until-time.monotonic())))
        env.pop("REGION_TOKEN", None)
        command = [sys.executable, "-u", "scripts/sync.py", *sys.argv[2:]]
        sent = False
        with subprocess.Popen(command, env=env) as proc:
            while proc.poll() is None and not (folder/REQUEST).exists():
                time.sleep(1)
            if repo and os.getenv("REGION_TOKEN") and (folder/REQUEST).exists():
                try:
                    relay(repo, folder/REQUEST, True)
                    sent = True
                except Exception as exc:
                    print("Domestic relay unavailable", type(exc).__name__, flush=True)
            if proc.wait():
                raise SystemExit(proc.returncode)
        progress("Collection and overseas probe complete")
        rows = load(folder / "local.gz")
        foreign = load(folder / "overseas.gz")
        published = set((root/"live.m3u").read_text(encoding="utf8").splitlines())
        pool = [h for h in foreign["hits"] if rows[h[0]][1] in published]
        end = min(deadline(100, 120), until)
        if end <= time.monotonic():
            end = time.monotonic()+20
        foreign["retest"], foreign["sample"] = asyncio.run(samples(rows, pool, end))
        foreign["failures"] = json.loads((root/"status.json").read_bytes()).get("probe_failures", {})
        downloads = None
        if sent:
            try:
                downloads = relay(repo, folder / REQUEST, downloads=True)
            except Exception as exc:
                print("Cannot check relay pickup", type(exc).__name__, flush=True)
            prior = previous.get("regions", {}).get("domestic", {}).get("state")
            full_window = until
            until = return_window(until, downloads, prior, late, time.monotonic())
            print("Candidate downloads:", downloads, "remaining wait:", max(0, int(until-time.monotonic())), flush=True)
        domestic = hongkong = None
        if sent and os.getenv("HK_NODE_ENABLED") == "true":
            with ThreadPoolExecutor(2) as pool:
                hk = pool.submit(receive, repo, folder, rows, until, "hongkong")
                # When mainland is paused, do not spend the full HK window waiting for it.
                cn_until = until if prior == "ready" or downloads != 1 else min(until, time.monotonic()+65)
                domestic = receive(repo, folder, rows, cn_until)
                hongkong = hk.result()
                if not domestic and not hongkong and cn_until < until:
                    domestic = receive(repo, folder, rows, until)
        elif sent:
            domestic, downloads = receive_domestic(repo, folder, rows, until, full_window, downloads)
        request = load(folder / REQUEST)
        stages = {"collection": started, "probe": timestamp(request["time"]),
                  "domestic_policy": request.get("domestic_policy",{}),
                  "job": request["id"], "slot": target, "sent": sent, "downloads": downloads}
        if domestic is None:
            stages["relay"] = "not_collected" if downloads == 0 else ("no_result" if sent else "send_failed")
        progress(f"Relay sent={sent}, downloads={downloads}, validated={domestic is not None}")
        try:
            assemble(root,folder,previous,rows,foreign,domestic,stages,hongkong)
        except Exception as exc:
            progress("Packaging or final validation failed ("+type(exc).__name__+"). See prepare log.")
            raise
        progress("Final validation complete")


if __name__ == "__main__":
    if sys.argv[1:2] == ["prepare"]:
        prepare()
    else:
        parser = argparse.ArgumentParser()
        parser.add_argument("mode", choices=["node"])
        parser.add_argument("--workers", type=int, default=32, choices=range(16, 257))
        parser.add_argument("--region", choices=RESPONSES, default="domestic")
        parser.add_argument("--once", action="store_true")
        node(parser.parse_args())
