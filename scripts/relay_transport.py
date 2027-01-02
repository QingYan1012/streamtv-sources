"""GitHub release transport. Never print stderr, URLs, tokens or proxy values."""
import datetime
from collections import deque
import hashlib
import json
import os
import random
import re
import subprocess
import time


def log(event, **fields):
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    print(stamp, "relay", event, *(f"{k}={v}" for k,v in fields.items()), flush=True)


def classify(exc):
    if isinstance(exc, subprocess.TimeoutExpired):
        return "timeout"
    msg = (exc.stderr or b"").decode("utf8", "replace").lower()
    if "rate limit" in msg or "http 429" in msg:
        return "rate_limit"
    match = re.search(r"http\s+([45]\d\d)\b", msg)
    if match:
        return "http_"+match[1]
    for kind, words in (("proxy", ("proxyconnect", "proxy error")),
                        ("dns", ("no such host", "lookup ", "getaddrinfo")),
                        ("timeout", ("timeout", "deadline exceeded")),
                        ("tls", ("certificate", "x509")),
                        ("network", ("eof","reset by peer","refused","connectex","unreachable","handshake",
                                     "wsarecv","forcibly closed","connection was reset","stream error","dial tcp"))):
        if any(w in msg for w in words):
            return kind
    return "cli_error"


# Keep path scores in memory only. Decay old observations after network changes.
PATHS = {}
ERRORS = {}


HISTORY = deque(maxlen=128)
HOLD = {}
RATE_UNTIL = 0


def telemetry():
    result = dict(recovered=sum(1 for _,ok,_,retry,_ in HISTORY if ok and retry),
                  timeouts=sum(1 for *_,reason in HISTORY if reason=="timeout"))
    for route in ("default","direct"):
        rows = [r for r in HISTORY if r[0]==route]
        good = [r[2] for r in rows if r[1]]
        result[route+"_total"] = len(rows)
        result[route+"_ok"] = len(good)
        if good:
            result[route+"_ms"] = round(sum(good)/len(good))
    return result


def remember(stage, direct, ok, elapsed=0):
    now = time.monotonic()
    key = stage, direct
    score, ts = PATHS.get(key,(.5,0))
    value = max(.55,1-elapsed/30) if ok else 0
    PATHS[key] = (.7*(score if now-ts<900 else .5)+.3*value,now)
    if direct:
        failures,_ = HOLD.get(stage,(0,0))
        failures = 0 if ok else (failures if now-ts<900 else 0)+1
        HOLD[stage] = (failures,now+300 if failures>=2 else 0)


def prefer_direct(stage):
    now = time.monotonic()
    def score(direct):
        value, ts = PATHS.get((stage,direct),(.5,0))
        return value if now-ts<900 else .5
    _,until = HOLD.get(stage,(0,0))
    # Use a single read-only control request as a recovery probe after cooling down.
    if until and now>=until and stage in ("privacy","metadata"):
        HOLD[stage]=(0,0)
        return True
    return until<=now and score(True) > score(False)+.1


def run(stage, args, end, *, uploaded=None):
    env = dict(os.environ, GH_TOKEN=os.environ["REGION_TOKEN"],
               GH_PROMPT_DISABLED="1", GH_HOST="github.com", GH_NO_UPDATE_NOTIFIER="1")
    env.pop("REGION_TOKEN", None)
    can_switch = not env.get("GITHUB_ACTIONS") and any(
        k.lower() in ("https_proxy","all_proxy") and v for k,v in env.items())
    direct = can_switch and prefer_direct(stage)
    started = time.monotonic()
    for attempt, delay in enumerate((0,2,6,14),1):
        if delay:
            pause = delay + random.uniform(0,1)
            if time.monotonic()+pause >= end:
                raise TimeoutError("Relay budget exhausted")
            time.sleep(pause)
            if uploaded and uploaded():
                log("already_uploaded", stage=stage)
                return b""
        remaining = end-time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Relay budget exhausted")
        child = {k:v for k,v in env.items() if not direct or k.lower() not in
                 ("https_proxy","http_proxy","all_proxy")}
        route = "direct" if direct else "default"
        tick = time.monotonic()
        try:
            limit = 35 if stage in ("upload","download") else (7 if direct else 12)
            if stage=="download" and can_switch and attempt==1:
                limit = 22  # leave time for both an alternate path and a return attempt
            result = subprocess.check_output(["gh", *args], env=child, stderr=subprocess.PIPE,
                                             timeout=min(limit,remaining))
            elapsed = time.monotonic()-tick
            HISTORY.append((route,True,round(1000*elapsed),attempt>1,""))
            remember(stage,direct,True,elapsed)
            if stage in ("privacy","metadata") and (elapsed>4 or attempt>1):
                log("latency",stage=stage,route=route,ms=round(1000*elapsed))
            ERRORS[stage] = 0
            if stage == "upload":
                log("upload_timing",route=route,seconds=round(time.monotonic()-started,2),attempt=attempt)
            if attempt > 1:
                log("recovered", stage=stage, attempt=attempt, route=route)
            return result
        except (subprocess.CalledProcessError,subprocess.TimeoutExpired) as exc:
            reason = classify(exc)
            HISTORY.append((route,False,round(1000*(time.monotonic()-tick)),attempt>1,reason))
            log("failure", stage=stage, attempt=attempt, route=route, reason=reason)
            ERRORS[stage] = ERRORS.get(stage,0)+1
            if ERRORS[stage] in (3,6) or ERRORS[stage]%12==0:
                log("alert",stage=stage,consecutive=ERRORS[stage],reason=reason)
            if reason in ("tls","rate_limit") or reason.startswith("http_4") and reason != "http_408":
                raise
            if attempt == 4:
                raise
            # A fallback path must not trap all subsequent attempts after an opaque CLI exit.
            if can_switch and (reason in ("network","dns","proxy","timeout","http_502","http_503","http_504")
                               or (direct and reason=="cli_error")):
                remember(stage,direct,False)
                # Retry a transient control-plane timeout on the known path first.
                if direct:
                    direct = False
                elif not (stage in ("privacy","metadata") and attempt==1 and reason=="timeout"):
                    direct = HOLD.get(stage,(0,0))[1]<=time.monotonic()


def transfer(repo, path, upload=False, previous=None, *, downloads=False):
    global RATE_UNTIL
    if time.monotonic()<RATE_UNTIL:
        raise TimeoutError("Relay rate limit cooldown")
    try:
        return _transfer(repo,path,upload,previous,downloads=downloads)
    except subprocess.CalledProcessError as exc:
        if classify(exc)=="rate_limit":
            raw=(exc.stderr or b"").decode("utf8","replace")
            delay=re.search(r"(?im)^retry-after:\s*(\d{1,8})\s*$",raw)
            reset=re.search(r"(?im)^x-ratelimit-reset:\s*(\d{10})\s*$",raw)
            wait=max(60,int(delay[1]) if delay else 0,int(reset[1])-time.time() if reset else 0)
            RATE_UNTIL=time.monotonic()+wait
            log("cooldown",seconds=round(wait))
        raise


def _transfer(repo, path, upload=False, previous=None, *, downloads=False):
    if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+",repo) or not os.getenv("REGION_TOKEN"):
        raise ValueError("Configure REGION_REPO and REGION_TOKEN")
    end = time.monotonic()+65
    api = f"repos/{repo}"
    if run("privacy",["api",api,"--jq",".private"],end).strip()!=b"true":
        raise ValueError("Private relay required")

    def metadata():
        raw = run("metadata",["api",api+"/releases/tags/streamtv-node"],end)
        return next((a for a in json.loads(raw)["assets"] if a["name"]==path.name), None)

    if upload:
        def uploaded():
            if not path.is_file():
                return False
            current = metadata()
            return current and current.get("digest")=="sha256:"+hashlib.sha256(path.read_bytes()).hexdigest()
        run("upload",["release","upload","streamtv-node",str(path),"-R",repo,"--clobber"],
            end,uploaded=uploaded)
        return
    asset = metadata()
    if not asset or not 0 < asset["size"] <= 100_000_000 or type(asset["id"]) is not int:
        raise ValueError("Missing or oversized relay asset")
    if downloads:
        return int(asset["download_count"])
    identity = str(asset["id"]).encode()
    if previous == identity and path.exists():
        return previous
    digest = asset.get("digest")
    if digest and path.exists() and digest == "sha256:"+hashlib.sha256(path.read_bytes()).hexdigest():
        return identity
    raw = run("download",["api",api+"/releases/assets/"+str(asset["id"]),
                          "-H","Accept: application/octet-stream"],end)
    if len(raw)!=asset["size"] or digest and digest!="sha256:"+hashlib.sha256(raw).hexdigest():
        raise ValueError("Relay transfer mismatch")
    tmp = path.with_suffix(".download")
    tmp.write_bytes(raw)
    tmp.replace(path)
    return identity
