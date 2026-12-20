"""Two-region IPTV quality checks. The relay contains data only, never code."""
import argparse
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

REQUEST = "candidates.json.gz"
RESPONSE = "domestic.json.gz"
LIMIT = 120_000
PACKS = ("domestic", "domestic_hq", "overseas", "overseas_hq", "global")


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


def relay(repo, path, upload=False, previous=None):
    if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", repo) or not os.getenv("REGION_TOKEN"):
        raise ValueError("Configure REGION_REPO and REGION_TOKEN")
    env = dict(os.environ, GH_TOKEN=os.environ["REGION_TOKEN"], GH_PROMPT_DISABLED="1", GH_HOST="github.com")
    end = time.monotonic() + 65

    def gh(*args):
        # Retry only the failed transfer or lookup, never the whole probe batch.
        for pause in (0, 2, 5):
            if pause:
                time.sleep(pause)
            remaining = end - time.monotonic()
            if remaining <= 0:
                raise TimeoutError("Relay budget exhausted")
            try:
                return subprocess.check_output(["gh", *args], env=env,
                                               timeout=min(45, remaining), stderr=subprocess.DEVNULL)
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                if pause == 5:
                    raise
                print("Retrying GitHub relay operation", flush=True)

    if gh("api", f"repos/{repo}", "--jq", ".private").strip() != b"true":
        raise ValueError("Private relay required")
    if upload:
        gh("release", "upload", "streamtv-node", str(path), "-R", repo, "--clobber")
    else:
        asset = gh("api", f"repos/{repo}/releases/tags/streamtv-node", "--jq",
                   f'.assets[] | select(.name=="{path.name}" and .size<=100000000) | .id').strip()
        if not asset.isdigit():
            raise ValueError("Missing or oversized relay asset")
        if asset == previous:
            return previous
        gh("release", "download", "streamtv-node", "-R", repo, "-p", path.name,
           "--dir", str(path.parent), "--clobber")
        return asset


def snapshot(entries, probe_fn, timeout, workers, deadline, adult):
    """Hook at the last point before overseas testing, not after overseas filtering."""
    dest = os.getenv("STREAMTV_STAGE")
    if not dest:
        return engine.run_probes(entries, probe_fn, timeout, workers, deadline)
    root = Path(dest)
    rows = [[e.name, e.url, e.group, e.tvg_id, e.tvg_logo] for e in entries if not adult(e)]
    save(root / "local.gz", rows)
    save(root / REQUEST, {"id": os.environ["STREAMTV_JOB"], "time": int(time.time()),
                          "items": [r[:3] for r in rows]})
    passed, stats = engine.run_probes(entries, probe_fn, timeout, workers, deadline)
    save(root / "overseas.gz", measure(rows, entries, passed, adult))
    return passed, stats


def measure(rows, checked, passed, adult):
    index = {r[1]: i for i, r in enumerate(rows)}
    hits = [[index[e.url], e.latency_ms or 1, min(10000000, max(0, int(e.bitrate_kbps))), min(65535, max(0, int(e.height))), min(10000, max(0, int(e.fps or 0)))]
            for e in passed if e.url in index and not adult(e)]
    return {"checked": [index[e.url] for e in checked if e.url in index],
            "hits": hits, "time": int(time.time())}


def candidates(request):
    import sync
    rows = request["items"]
    if not isinstance(rows, list) or not 0 < len(rows) <= LIMIT:
        raise ValueError("candidate count")
    out = []
    for name, url, group in rows:
        if not all(isinstance(x, str) and len(x) <= 8192 and not re.search(r"[\x00-\x1f]", x)
                   for x in (name, url, group)):
            continue
        if not url.startswith(("http://", "https://")) or sync.is_invalid_or_private_stream(url):
            continue
        e = sync.ChannelEntry(name, url, group)
        if not sync.is_adult_entry(e):
            out.append(e)
    return out


async def decode_sample(rows, hits):
    """Decode a few small samples from validated public connections only."""
    import sync
    if not shutil.which("ffmpeg"):
        return {"attempts": 0, "decoded": 0}
    pool = sync.AsyncHttpPool(max_per_host=2)
    async def one(i):
        try:
            url = rows[i][1]
            async with asyncio.timeout(10):
                for _ in range(3):
                    status, _, raw, final = await pool.fetch(url, max_bytes=524288, timeout=3)
                    if status not in (200, 206) or not raw:
                        return False
                    if raw.lstrip(b"\xef\xbb\xbf \r\n\t").startswith(b"#EXTM3U"):
                        url = sync._select_best_hls_target(raw.decode("utf-8-sig", "ignore"), final)[0]
                        continue
                    proc = await asyncio.to_thread(subprocess.run, [
                        "ffmpeg", "-v", "error", "-protocol_whitelist", "pipe", "-threads", "1",
                        "-i", "pipe:0", "-map", "0:v:0", "-frames:v", "3", "-f", "framemd5", "pipe:1"],
                        input=raw, timeout=6, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                        env={k:v for k,v in os.environ.items() if "TOKEN" not in k})
                    return sum(line.startswith(b"0,") for line in proc.stdout.splitlines()) >= 3
        except Exception:
            return False
        return False
    sample = hits[::max(1, len(hits)//6)][:6]
    try:
        ok = await asyncio.gather(*(one(h[0]) for h in sample))
        return {"attempts": len(ok), "decoded": sum(ok)}
    finally:
        await pool.close()


def node_once(repo, workers, last, folder):
    import sync
    path = folder / REQUEST
    asset = relay(repo, path, previous=last)
    if asset == last:
        return last
    request = load(path)
    job = request["id"]
    if not re.fullmatch(r"[0-9]+-[0-9]+", job) or not 0 <= time.time()-request["time"] <= 1800:
        return asset
    stamp = hashlib.sha256(path.read_bytes()).hexdigest()
    # A failed upload leaves the completed batch in this process's temporary folder.
    response = folder / RESPONSE
    if response.exists():
        saved = load(response)
        if saved.get("id") == job and saved.get("digest") == stamp:
            relay(repo, response, True)
            print("Domestic node", job, "recovered upload", len(saved["hits"]), flush=True)
            return asset
    items = candidates(request)
    seconds = min(1500, request["time"] + 1740 - time.time())
    if seconds < 30:
        return last
    ok, _ = engine.run_probes(items, sync.probe_streams_async, 3.2, workers, time.monotonic()+seconds)
    result = measure(request["items"], items, ok, sync.is_adult_entry)
    result.update(id=job, digest=stamp, sample=asyncio.run(decode_sample(request["items"], result["hits"])))
    save(folder / RESPONSE, result)
    relay(repo, folder / RESPONSE, True)
    print("Domestic node", job, len(ok), "/", len(items), flush=True)
    return asset


def node(args):
    last = None
    with tempfile.TemporaryDirectory() as tmp:
        while True:
            try:
                last = node_once(os.getenv("REGION_REPO", ""), args.workers, last, Path(tmp))
            except Exception as exc:
                print("Relay or probe error", type(exc).__name__, flush=True)
                if args.once:
                    raise
            if args.once:
                return
            time.sleep(90)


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


def package(root, status, rows, hits, history, region):
    import sync
    entries = []
    for i, (ms, kb, height, fps) in hits.items():
        name, url, group, tvg, logo = rows[i]
        e = sync.ChannelEntry(name, url, group, tvg_id=tvg, tvg_logo=logo,
                              latency_ms=ms, bitrate_kbps=kb, height=height, fps=fps)
        if not sync.is_adult_entry(e):
            entries.append(e)
    prev = sync._STABILITY_MAP
    try:
        sync._STABILITY_MAP = history
        for key in ([region] if region == "global" else [region, region+"_hq"]):
            subset = [e for e in entries if sync.is_high_bitrate_entry(e)] if key.endswith("_hq") else entries
            selected, count = sync._package_subset(subset, max_per_channel=5, group_order=sync.GROUP_ORDER)
            url = status["subscription_url"].rsplit("/", 1)[0] + "/playlists/" + key + ".m3u"
            epg = status.get("epg", {}).get("subscription_url") or sync.DEFAULT_EPG_URL
            for suffix, text in ((".m3u", sync.render_m3u(selected, url, epg)), (".txt", sync.render_txt(selected))):
                sync.atomic_write_text(root / "playlists" / (key+suffix), text)
            status["categories"][key] = {"streams": len(selected), "channels": count}
    finally:
        sync._STABILITY_MAP = prev


def combine(root, previous, rows, foreign, domestic=None, *, stages=None):
    path = root / "status.json"
    status = json.loads(path.read_text(encoding="utf8"))
    states = status["regions"] = {}
    for key in PACKS:
        if key in previous.get("categories", {}):
            status["categories"][key] = previous["categories"][key]
    valid = {}
    for name, data in (("overseas", foreign), ("domestic", domestic)):
        old = previous.get("regions", {}).get(name, {})
        states[name] = {**old, "state": "stale" if old.get("checked_at") else "unavailable"}
        if not data:
            continue
        hits = validate(data, rows)
        if not hits or len(hits) < old.get("passed", 0)*0.5:
            continue
        history = region_history(root, name, rows, data, hits)
        package(root, status, rows, hits, history, name)
        valid[name] = (hits, history)
        states[name] = {"state": "ready", "checked_at": timestamp(data["time"]),
                        "candidates": len(rows), "checked": len(data["checked"]), "passed": len(hits),
                        "pass_pct": engine.percent(len(hits), len(data["checked"])),
                        "sample": data.get("sample", {})}
    if len(valid) == 2:
        a, ah = valid["domestic"]
        b, bh = valid["overseas"]
        both = {i: (max(a[i][0], b[i][0]), *[min(x,y) for x,y in zip(a[i][1:], b[i][1:])])
                for i in sorted(a.keys() & b.keys())}
        history = {k:[ah[k][0] & bh[k][0], max(ah[k][1], bh[k][1])] for k in ah.keys() & bh.keys()}
        package(root, status, rows, both, history, "global")
        states["global"] = {"state": "ready", "checked_at": timestamp(min(domestic["time"], foreign["time"]))}
    else:
        old = previous.get("regions", {}).get("global", {})
        states["global"] = {**old, "state": "stale" if old.get("checked_at") else "unavailable"}
    if stages:
        status["stages"] = {**stages, "package": timestamp(time.time())}
    path.write_text(json.dumps(status, ensure_ascii=False, indent=2)+"\n", encoding="utf8")


def receive(repo, folder, rows, until):
    digest = hashlib.sha256((folder / REQUEST).read_bytes()).hexdigest()
    last = None
    while time.monotonic() < until:
        try:
            last = relay(repo, folder / RESPONSE, previous=last)
            data = load(folder / RESPONSE)
            if (data["id"] == os.environ["STREAMTV_JOB"] and data["digest"] == digest
                    and -90 <= time.time()-data["time"] <= 2700):
                validate(data, rows)
                sample = data["sample"]
                if 0 <= int(sample["decoded"]) <= int(sample["attempts"]) <= 6:
                    data["sample"] = {k:int(sample[k]) for k in ("decoded","attempts")}
                    return data
        except Exception as exc:
            print("Waiting for domestic result", type(exc).__name__, flush=True)
        time.sleep(min(25, max(0, until-time.monotonic())))
    return None


def prepare():
    root = Path.cwd()
    previous = json.loads((root/"status.json").read_text(encoding="utf8"))
    repo = os.getenv("REGION_REPO")
    started = timestamp(time.time())
    until = time.monotonic() + 39*60
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        env = dict(os.environ, STREAMTV_STAGE=tmp)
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
        rows = load(folder / "local.gz")
        foreign = load(folder / "overseas.gz")
        foreign["sample"] = asyncio.run(decode_sample(rows, foreign["hits"]))
        domestic = receive(repo, folder, rows, until) if sent else None
        stages = {"collection": started, "probe": timestamp(load(folder / REQUEST)["time"])}
        combine(root, previous, rows, foreign, domestic, stages=stages)


if __name__ == "__main__":
    if sys.argv[1:2] == ["prepare"]:
        prepare()
    else:
        parser = argparse.ArgumentParser()
        parser.add_argument("mode", choices=["node"])
        parser.add_argument("--workers", type=int, default=64, choices=range(16, 257))
        parser.add_argument("--once", action="store_true")
        node(parser.parse_args())
