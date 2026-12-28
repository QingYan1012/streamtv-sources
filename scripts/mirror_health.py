"""Content checks and recovery state for one immutable StreamTV snapshot."""
import collections
import concurrent.futures
import datetime as dt
import hashlib
import json
import subprocess
import time
import statistics
from urllib.parse import quote

import smart

KEYS = ("gcore","raw","fastly","cdn","pinned")
MINUTES = (5,15,30,60)


def timestamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def read_url(url):
    # Separate curl metadata from the body, including binary programme guides.
    data = subprocess.check_output(["curl","-fsSL","--proto","=https","--connect-timeout","5",
        "--max-time","20","--write-out","\n%header{age}",url],timeout=23,stderr=subprocess.DEVNULL)
    body, _, age = data.rpartition(b"\n")
    return body, int(age) if age.isdigit() else None


def digest(body):
    return hashlib.sha256(body).hexdigest()


def transition(old, result, now, elapsed, age):
    errors = old.get("errors",0)
    recovering = old.get("state") in ("mismatch","unavailable","confirming","pending")
    row = dict(state=result,ms=elapsed,age=age,time=now,errors=0)
    if old.get("recovered"):
        row["recovered"] = old["recovered"]
    if result!="ok" or recovering:
        row["failure_since"] = old.get("failure_since") or (old.get("time") if recovering else None) or now
    if result != "ok":
        row["errors"] = errors + 1
    elif recovering and old.get("state")!="confirming":
        row.update(state="confirming",errors=errors)
    elif recovering:
        row["recovered"] = now
        started = row.pop("failure_since")
        if started != now:
            row["recovery_seconds"] = max(0,round((dt.datetime.fromisoformat(now)-dt.datetime.fromisoformat(started)).total_seconds()))
    return row


def rank(report, history):
    # One latest observation per release. A slow release must not gain weight
    # simply because it triggered more retries.
    releases = {}
    for item in history:
        if item.get("release")!=report["release"]:
            releases[item["release"]] = item["health"]
    recent = list(releases.values())[-6:]+[report["health"]]
    ratios = {}
    for k in KEYS:
        rates = [snapshot[k]["ok"]/snapshot[k]["total"] for snapshot in recent
                 if snapshot.get(k,{}).get("total")]
        ratios[k] = round(100*statistics.mean(rates),2) if rates else 0
    # Never promote an immutable snapshot over a verified rolling subscription.
    preferred = ["gcore","raw","cdn","fastly"]
    report["ranking"] = sorted(preferred,key=lambda k:-ratios[k])+["pinned"]
    report["recent_pct"] = ratios
    samples = {}
    now = dt.datetime.fromisoformat(report["checked_at"])
    for k in KEYS:
        observed = [s for item in history if now-dt.timedelta(days=30)<=dt.datetime.fromisoformat(item["time"])<now
                    for s in item.get("recoveries",{}).get(k,[])]
        current = [providers[k]["recovery_seconds"] for providers in report["measurements"].values()
                   if "recovery_seconds" in providers.get(k,{}) and providers[k].get("fresh_recovery")]
        samples[k] = current
        if current or observed:
            values = observed+current
            report["health"][k].update(recovery_median=statistics.median(values),recovery_count=len(values))
    report["recoveries"] = samples
    report["preferred"]=dict(collections.Counter(smart.order(report,p)[0] for p in report["measurements"]))


def summarize(report):
    result = {}
    for key in KEYS:
        data = [items.get(key,{}) for items in report["measurements"].values()]
        latencies = sorted(x["ms"] for x in data if x.get("ms") is not None)
        ages = [x["age"] for x in data if x.get("age") is not None]
        result[key] = dict(ok=sum(x.get("state")=="ok" for x in data),total=len(data),
            confirming=sum(x.get("state")=="confirming" for x in data),
            p50_ms=latencies[len(latencies)//2] if latencies else None,
            max_age=max(ages,default=None), max_errors=max((x.get("errors",0) for x in data),default=0),
            recovered=max((x["recovered"] for x in data if x.get("recovered")),default=None))
    report["health"]=result
    report["failures"]={p:items["gcore"]["state"] for p,items in report["measurements"].items()
                        if items["gcore"]["state"]!="ok"}
    report["preferred"]=dict(collections.Counter(smart.order(report,p)[0] for p in report["measurements"]))


def scan(contents, repo, branch, revision, release, old, *, retry=False,
         fetch=read_url, budget=490, purge=None, workers=16):
    hosts=smart.bases(repo,branch,revision)
    if "pinned" not in hosts:
        raise ValueError("Full publication commit required")
    hashes={p:digest(b) for p,b in contents.items()}
    previous=old.get("hashes",{})
    core = ("status.json","live.m3u","live.txt","epg.xml.gz","playlists/cn_lite.m3u",
            "playlists/overseas.m3u","playlists/domestic.m3u","playlists/hongkong.m3u")
    paths = sorted(contents,key=lambda p:core.index(p) if p in core else len(core))
    changed=[p for p in paths if hashes[p]!=previous.get(p)]
    start=time.monotonic()
    deadline=start+budget
    if retry and (old.get("release")!=release or old.get("revision")!=revision or hashes!=previous):
        raise ValueError("Release changed, refusing to mix reports")
    report=dict(schema=2,revision=revision,release=release,total=len(contents),hashes=hashes,
                measurements={},purge=old.get("purge",{}) if retry else {})
    if purge and not retry:
        def refresh(p):
            try:
                raw=purge(hosts["gcore"].replace("gcore.","purge.")+"/"+quote(p))
                result=json.loads(raw)
                paths=list(result.get("paths",{}).values())
                if not paths:
                    return "unknown"
                if any(x.get("throttled") for x in paths):
                    return "throttled"
                return "accepted" if result.get("status")=="finished" else "unknown"
            except (ValueError,OSError,subprocess.SubprocessError,AttributeError):
                return "error"
    tasks=[]
    for p in paths:
        current=report["measurements"][p]={}
        for key in ("pinned","raw","cdn","gcore","fastly"):
            prior=old.get("measurements",{}).get(p,{}).get(key,{})
            if not prior and key=="gcore" and p in old.get("failures",{}):
                prior=dict(state="mismatch",errors=1)
            if retry and prior.get("state")=="ok":
                current[key]={k:v for k,v in prior.items() if k!="fresh_recovery"}
            else:
                tasks.append((p,key,prior))
    def check(job):
        p,key,prior=job
        before=time.monotonic()
        if before>=deadline:
            return p,key,dict(state="pending",errors=prior.get("errors",0))
        age=None
        try:
            body,age=fetch(hosts[key]+"/"+quote(p))
            result="ok" if digest(body)==hashes[p] else "mismatch"
        except (OSError,subprocess.SubprocessError):
            result="unavailable"
        row = transition(prior,result,timestamp(),round((time.monotonic()-before)*1000),age)
        if "recovery_seconds" in row:
            row["fresh_recovery"] = True
        return p,key,row
    # Other providers need not wait for Gcore purge. Preserve purge-before-check per file.
    with concurrent.futures.ThreadPoolExecutor(5) as purges, concurrent.futures.ThreadPoolExecutor(workers) as pool:
        pending = {p:purges.submit(refresh,p) for p in changed} if purge and not retry else {}
        def verified(job):
            path, key, _ = job
            if key=="gcore" and path in pending:
                pending[path].result()
            return check(job)
        for p,key,row in pool.map(verified,tasks):
            report["measurements"][p][key]=row
        if pending:
            report["purge"] = {p:future.result() for p,future in pending.items()}
    report["checked_at"]=timestamp()
    summarize(report)
    return report


def history(previous,report):
    now=dt.datetime.fromisoformat(report["checked_at"])
    lower=now-dt.timedelta(days=30)
    keep=[x for x in previous if lower<=dt.datetime.fromisoformat(x["time"])<now]
    keep.append(dict(time=report["checked_at"],release=report["release"],revision=report["revision"],
                     health=report["health"],preferred=report["preferred"],recoveries=report.get("recoveries",{})))
    return keep


def retry_due(report, now):
    if report.get("schema") != 2:
        return False
    if all(d["ok"] == d["total"] for d in report["health"].values()):
        return False
    start = dt.datetime.fromisoformat(report["release"]).timestamp()
    last = dt.datetime.fromisoformat(report["checked_at"]).timestamp()
    for minutes in MINUTES:
        if last < start+60*minutes:
            return now >= start+60*minutes
    return now-last >= 3600
