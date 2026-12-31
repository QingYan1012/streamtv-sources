"""GitHub release transport. Never print stderr, URLs, tokens or proxy values."""
import datetime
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
                        ("network", ("eof","reset by peer","refused","connectex","unreachable","handshake"))):
        if any(w in msg for w in words):
            return kind
    return "cli_error"


def run(stage, args, end, *, uploaded=None):
    env = dict(os.environ, GH_TOKEN=os.environ["REGION_TOKEN"],
               GH_PROMPT_DISABLED="1", GH_HOST="github.com", GH_NO_UPDATE_NOTIFIER="1")
    env.pop("REGION_TOKEN", None)
    direct = False
    can_switch = not env.get("GITHUB_ACTIONS") and any(
        k.lower() in ("https_proxy","all_proxy") and v for k,v in env.items())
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
        try:
            result = subprocess.check_output(["gh", *args], env=child, stderr=subprocess.PIPE,
                                             timeout=min(35 if stage in ("upload","download") else 12,remaining))
            if attempt > 1:
                log("recovered", stage=stage, attempt=attempt, route=route)
            return result
        except (subprocess.CalledProcessError,subprocess.TimeoutExpired) as exc:
            reason = classify(exc)
            log("failure", stage=stage, attempt=attempt, route=route, reason=reason)
            if reason in ("tls","rate_limit") or reason.startswith("http_4") and reason != "http_408":
                raise
            if attempt == 4:
                raise
            if can_switch and reason in ("network","dns","proxy","timeout","http_502","http_503","http_504"):
                direct = not direct


def transfer(repo, path, upload=False, previous=None, *, downloads=False):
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
