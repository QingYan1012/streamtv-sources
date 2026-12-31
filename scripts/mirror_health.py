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

KEYS = ("gcore","raw","fastly","cdn","pinned","fastly_sha")
MINUTES = (5,15,30,60)


def timestamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()


class HTTPFailure(OSError):
    def __init__(self, code):
        self.code = code
        super().__init__(f"HTTP {code}")


def read_url(url):
    data = subprocess.check_output(["curl","-sSL","--proto","=https","--connect-timeout","5",
        "--max-time","20","--write-out","\n%{http_code} %header{age}",url],timeout=23,stderr=subprocess.DEVNULL)
    body, _, meta = data.rpartition(b"\n")
    code, _, age = meta.partition(b" ")
    if code != b"200":
        raise HTTPFailure(int(code))
    return body, int(age) if age.isdigit() else None


def error_type(exc):
    if isinstance(exc, HTTPFailure):
        return f"http_{exc.code}"
    if isinstance(exc, subprocess.TimeoutExpired) or isinstance(exc, TimeoutError):
        return "timeout"
    return {6:"dns",7:"connect",28:"timeout",35:"tls",60:"tls"}.get(getattr(exc,"returncode",None),"transport")


def digest(body):
    return hashlib.sha256(body).hexdigest()


def transition(old, result, now, elapsed, age):
    errors = old.get("errors",0)
    recovering = old.get("state") in ("mismatch","unavailable","confirming","pending")
    row = dict(state=result,ms=elapsed,age=age,time=now,errors=0)
    if old.get("recovered"):
        row["recovered"] = old["recovered"]
    if result=="ok" and old.get("state")=="confirming" and not old.get("failure_since"):
        return row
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
    # Per-file confirmation in smart.order overrides this rolling baseline.
    preferred = ["gcore","raw","cdn","fastly"]
    # A repeatedly stale branch loses priority even for its remaining valid files.
    penalty = {k:min(30,5*report["health"].get(k,{}).get("persistent",0)) for k in preferred}
    if report.get("dynamic_sha"):
        for key in ("gcore","fastly","cdn"):
            penalty[key] += min(30,max(0,round(90-ratios[key])))
    report["branch_penalty"]=penalty
    report["ranking"] = sorted(preferred,key=lambda k:penalty[k]-ratios[k])+sorted(("pinned","fastly_sha"),key=lambda k:-ratios[k])
    report["recent_pct"] = ratios
    if report.get("dynamic_sha"):
        report["routes"]={p:smart.order(report,p)[:-1] for p in report["measurements"]}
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
            report["health"][k].update(recovery_mean=round(statistics.mean(values),1),recovery_median=statistics.median(values),recovery_count=len(values))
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
        matched = sum(x.get("state") in ("ok","confirming") for x in data)
        changed = report.get("changed",[])
        current = sum(report["measurements"][p].get(key,{}).get("state") in ("ok","confirming") for p in changed)
        result[key].update(matched=matched,changed_total=len(changed),changed_matched=current,
            match_pct=round(100*matched/len(data),2) if data else None,
            eligible_pct=round(100*result[key]["ok"]/len(data),2) if data else None,
            changed_pct=round(100*current/len(changed),2) if changed else None,
            errors_by_type=dict(collections.Counter(x["error"] for x in data if x.get("error"))),
            max_lag=max((x["lag"] for x in data if "lag" in x),default=None),
            unknown_lag=sum(x.get("state")=="mismatch" and "lag" not in x for x in data))
    report["stale_files"]=[]
    for k in ("gcore","fastly","cdn"):
        stale=[dict(provider=k,path=p,lag=items[k]["lag"],errors=items[k].get("errors",0))
               for p,items in report["measurements"].items() if items.get(k,{}).get("lag",0)>=2]
        result[k]["persistent"]=sum(r["errors"]>=2 for r in stale)
        report["stale_files"].extend(stale)
    report["stale_files"].sort(key=lambda r:(-r["lag"],-r["errors"],r["path"]))
    report["health"]=result
    report["failures"]={p:items["gcore"]["state"] for p,items in report["measurements"].items()
                        if items["gcore"]["state"]!="ok"}
    report["preferred"]=dict(collections.Counter(smart.order(report,p)[0] for p in report["measurements"]))


def refresh_backlog(old, paths, now):
    # A purge acknowledgement does not guarantee the edge has fresh bytes.
    if not old.get("dynamic_sha") or not old.get("release"):
        return []
    elapsed = now-dt.datetime.fromisoformat(old["release"]).timestamp()
    if elapsed < 14*60:
        return []
    result = []
    for p in paths:
        if old.get("purge",{}).get(p) not in (None, "accepted"):
            continue
        if old.get("purge_attempts",{}).get(p,0) >= 2:
            continue
        rows = old.get("measurements",{}).get(p,{})
        # With two verified immutable mirrors, re-purge only core feeds once.
        both = all(rows.get(k,{}).get("state")=="ok" and rows[k].get("matches",0)>=2
                   for k in ("pinned","fastly_sha"))
        if both and (p not in old.get("core_files",[]) or elapsed<29*60):
            continue
        if any(r.get("state")=="mismatch" and r.get("errors",0)>=2 and r.get("lag",0)>=1
               for r in (rows.get(k,{}) for k in ("gcore","fastly","cdn"))):
            result.append(p)
    return result[:12]


def snapshot_preference(report, previous):
    # Require two material latency wins for a switch between healthy snapshots.
    decisions = {}
    for path, rows in report["measurements"].items():
        a,b = (rows.get(k,{}) for k in ("pinned","fastly_sha"))
        if not all(r.get("state")=="ok" and r.get("matches",0)>=2 and
                   isinstance(r.get("ms"),(int,float)) for r in (a,b)):
            continue
        fast, slow = sorted(("pinned","fastly_sha"),key=lambda k:rows[k]["ms"])
        old = previous.get(path,{})
        item = {}
        if old.get("preferred") in ("pinned","fastly_sha"):
            item["preferred"] = old["preferred"]
        if rows[slow]["ms"]-rows[fast]["ms"] >= 200 and rows[slow]["ms"] >= 1.6*rows[fast]["ms"]:
            item["winner"] = fast
            if old.get("winner")==fast:
                item["preferred"] = fast
        if item:
            decisions[path] = item
    report["sha_preference"] = decisions


def scan(contents, repo, branch, revision, release, old, *, retry=False,
         fetch=read_url, budget=490, purge=None, workers=16, confirm_after=None, snapshot_after=None, dynamic_sha=False):
    hosts=smart.bases(repo,branch,revision)
    if "pinned" not in hosts:
        raise ValueError("Full publication commit required")
    hashes={p:digest(b) for p,b in contents.items()}
    previous=old.get("hashes",{})
    core = ("status.json","live.m3u","live.txt","epg.xml.gz","playlists/cn_lite.m3u",
            "playlists/cn_ipv6_best.m3u","playlists/dualstack_best.m3u","playlists/overseas.m3u","playlists/domestic.m3u","playlists/hongkong.m3u",
            "playlists/domestic.txt","playlists/domestic_hq.m3u","playlists/domestic_hq.txt",
            "playlists/domestic_stable.m3u","playlists/domestic_stable.txt")
    paths = sorted(contents,key=lambda p:core.index(p) if p in core else len(core))
    changed=[p for p in paths if hashes[p]!=previous.get(p)]
    start=time.monotonic()
    deadline=start+budget
    if retry and (old.get("release")!=release or old.get("revision")!=revision or hashes!=previous):
        raise ValueError("Release changed, refusing to mix reports")
    report=dict(schema=2,revision=revision,release=release,total=len(contents),hashes=hashes,
                measurements={},purge=dict(old.get("purge",{})) if retry else {})
    report["dynamic_sha"]=dynamic_sha
    report["started_at"]=timestamp()
    same = old.get("revision")==revision and old.get("release")==release and hashes==previous
    report["changed"] = old.get("changed",list(report["purge"])) if retry else changed
    past = old.get("past_hashes",[])
    report["core_files"]=[p for p in paths if p in core]
    if not same and previous:
        past = [previous]+past
    report["past_hashes"] = past[:6]
    attempts = report["purge_attempts"] = dict(old.get("purge_attempts",{})) if retry else {}
    if purge:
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
            except HTTPFailure as exc:
                return "throttled" if exc.code==429 else "error"
            except (ValueError,OSError,subprocess.SubprocessError,AttributeError):
                return "error"
    # Back off on subsequent checkpoints instead of blocking the publication.
    def needs_refresh(p):
        if not retry:
            return p in changed
        if report["purge"].get(p) not in ("error","unknown","throttled","deferred"):
            return False
        if attempts.get(p,1)>=3:
            return False
        return any(old["measurements"][p][k]["state"] not in ("ok","confirming")
                   for k in ("gcore","fastly","cdn"))

    tasks=[]
    for p in paths:
        current=report["measurements"][p]={}
        for key in ("pinned","fastly_sha","raw","cdn","gcore","fastly"):
            prior=old.get("measurements",{}).get(p,{}).get(key,{})
            if not prior and key=="gcore" and p in old.get("failures",{}):
                prior=dict(state="mismatch",errors=1)
            if not same and prior:
                # No confirmation or failure timer can cross a release boundary.
                if key in ("pinned","fastly_sha") or prior.get("state")=="ok":
                    prior={}
                else:
                    prior=dict(state="pending",errors=prior.get("errors",0))
            refresh_sha=dynamic_sha and key in ("pinned","fastly_sha","raw")
            if retry and prior.get("state")=="ok" and not refresh_sha:
                current[key]={k:v for k,v in prior.items() if k!="fresh_recovery"}
            else:
                tasks.append((p,key,prior))
    def check(job):
        p,key,prior=job
        before=time.monotonic()
        if before>=deadline:
            return p,key,dict(state="pending",errors=prior.get("errors",0))
        age=None
        extra={}
        try:
            body,age=fetch(hosts[key]+"/"+quote(p))
            actual=digest(body)
            result="ok" if actual==hashes[p] else "mismatch"
            extra["http"]=200
            if result=="mismatch":
                extra["observed_sha256"]=actual
                for lag,known in enumerate(report["past_hashes"],1):
                    if known.get(p)==actual:
                        extra["lag"]=lag
                        break
        except (OSError,subprocess.SubprocessError) as exc:
            extra["error"]=error_type(exc)
            if isinstance(exc,HTTPFailure):
                extra["http"]=exc.code
            result="unavailable"
        row = transition(prior,result,timestamp(),round((time.monotonic()-before)*1000),age)
        row.update(extra)
        if result=="ok" and key in ("pinned","fastly_sha"):
            row["first_match"]=prior.get("first_match") or row["time"]
            row["matches"]=min(2,prior.get("matches",int(prior.get("state") in ("ok","confirming")))+1)
            if dynamic_sha and row["matches"]==1:
                row["state"]="confirming"
            if row["state"]=="ok":
                row["ready_at"]=prior.get("ready_at") or row["time"]
        if "recovery_seconds" in row:
            row["fresh_recovery"] = True
        return p,key,row
    backlog = refresh_backlog(old, paths, time.time()) if retry and dynamic_sha and purge else []
    report["branch_refresh_candidates"] = backlog
    queue = [p for p in paths if purge and (p in backlog or needs_refresh(p))]
    gated = collections.defaultdict(list)
    confirmations = []

    # Reserve independent capacity for immutable snapshots even when purges stall.
    slots=max(1,workers//2)
    with (concurrent.futures.ThreadPoolExecutor(5) as purges,
          concurrent.futures.ThreadPoolExecutor(slots) as snapshots,
          concurrent.futures.ThreadPoolExecutor(1) as timer,
          concurrent.futures.ThreadPoolExecutor(max(1,workers-slots)) as pool):
        def submit(job):
            executor=snapshots if job[1] in ("pinned","fastly_sha") else pool
            return executor.submit(check,job)

        def record(future):
            p,key,row=future.result()
            report["measurements"][p][key]=row
            if confirm_after is not None and row["state"]=="confirming":
                matched_at=dt.datetime.fromisoformat(row["time"]).timestamp()
                confirmations.append((matched_at+confirm_after,(p,key,row)))

        # SHA and Raw do not depend on the branch cache. Drain refreshes in
        # bounded batches and reduce concurrency immediately on throttling.
        futures=[]
        pinned=[]
        for job in tasks:
            if job[0] in queue and job[1] in ("gcore","fastly","cdn"):
                gated[job[0]].append(job)
            else:
                futures.append(submit(job))
                if job[1] in ("pinned","fastly_sha"):
                    pinned.append(futures[-1])
        def snapshot_retry(initial):
            if retry or snapshot_after is None:
                return []
            due=dt.datetime.fromisoformat(release).timestamp()+snapshot_after
            failed=[]
            for future in initial:
                p,key,row=future.result()
                if row["state"] in ("mismatch","unavailable"):
                    failed.append((p,key,row))
            delay=max(0,due-time.time())
            if not failed or time.monotonic()+delay+24>=deadline:
                return []
            time.sleep(delay)
            return [submit(job) for job in failed]

        # The single timer never occupies a probe worker or waits for a purge.
        checkpoint=timer.submit(snapshot_retry,pinned)
        width=5
        strikes=0
        while queue:
            if strikes>=3 or time.monotonic()+16>=deadline:
                for path in queue:
                    report["purge"].setdefault(path,"deferred")
                    futures.extend(map(submit,gated[path]))
                break
            batch,queue=queue[:width],queue[width:]
            limited=False
            for path,state in zip(batch,purges.map(refresh,batch)):
                attempts[path]=attempts.get(path,0)+1
                report["purge"][path]=state
                limited |= state in ("throttled","error")
                futures.extend(map(submit,gated[path]))
            if limited:
                width=max(1,width//2)
                strikes+=1
                if queue:
                    time.sleep(2**strikes)
            else:
                width=min(5,width+1)
                strikes=0
        for future in concurrent.futures.as_completed(futures):
            record(future)
        extra=checkpoint.result()
        for future in extra:
            record(future)
        report["snapshot_rechecks"]=len(extra) if not retry else old.get("snapshot_rechecks",0)
        # Only repeat the first matching responses, within this release.
        second=[]
        for due,job in sorted(confirmations,key=lambda item:item[0]):
            delay=max(0,due-time.time())
            if time.monotonic()+delay+24>=deadline:
                break
            time.sleep(delay)
            second.append(submit(job))
        for future in second:
            record(future)
    if dynamic_sha:
        snapshot_preference(report, old.get("sha_preference",{}) if retry else {})
    report["quick_checks"]=len(second)
    report["checked_at"]=timestamp()
    summarize(report)
    snapshot_times(report)
    return report


def snapshot_times(report):
    try:
        published=dt.datetime.fromisoformat(report["release"]).timestamp()
    except (ValueError,TypeError):
        return
    for k in ("pinned","fastly_sha"):
        rows={p:m[k] for p,m in report["measurements"].items()}
        def elapsed(t):
            return round(max(0,dt.datetime.fromisoformat(t).timestamp()-published),2)
        first=[elapsed(r["first_match"]) for r in rows.values() if r.get("first_match")]
        ready={p:elapsed(r.get("ready_at",r["time"])) for p,r in rows.items() if r.get("state")=="ok" and r.get("time")}
        core=report["core_files"]
        report["health"][k].update(first_match_s=min(first,default=min(ready.values(),default=None)),
            core_ready_s=max(ready[p] for p in core) if core and all(p in ready for p in core) else None,
            all_ready_s=max(ready.values()) if ready and len(ready)==len(rows) else None)


def checkpoint(report,old,retry,run_id):
    """Record actual checks, not scheduled requests, in the current release only."""
    base=dt.datetime.fromisoformat(report["release"])
    start=dt.datetime.fromisoformat(report["started_at"])
    elapsed=int((start-base).total_seconds())
    previous=old.get("checkpoints",[]) if retry else []
    accounted={m for row in previous for m in [row["minute"],*row["merged"]]}
    due=[m for m in MINUTES if m*60<=elapsed and m not in accounted] if retry else []
    minute=due[-1] if due else (None if retry else 0)
    moves=collections.Counter()
    if retry:
        for p in report["measurements"]:
            before,after=smart.order(old,p)[0],smart.order(report,p)[0]
            if before!=after:
                moves[before+"->"+after]+=1
    row=dict(minute=minute,merged=due[:-1],started=report["started_at"],finished=report["checked_at"],
             delay_s=elapsed-minute*60 if minute is not None else None,run=run_id,
             switches=dict(moves),preferred=report["preferred"],
             confirmed={k:sum(v[k].get("matches",0)>=2 for v in report["measurements"].values())
                        for k in ("pinned","fastly_sha")})
    report["checkpoints"]=[*previous,row]
    finished=(dt.datetime.fromisoformat(report["checked_at"])-base).total_seconds()
    report["check_schedule"]={str(m):("checked" if any(x["minute"]==m for x in report["checkpoints"])
        else "merged" if any(m in x["merged"] for x in report["checkpoints"])
        else "covered_on_completion" if m*60<=finished
        else "all_ready" if all(x["ok"]==x["total"] for x in report["health"].values())
        else "pending") for m in MINUTES}
    return row


def history(previous,report):
    now=dt.datetime.fromisoformat(report["checked_at"])
    lower=now-dt.timedelta(days=30)
    keep=[x for x in previous if lower<=dt.datetime.fromisoformat(x["time"])<now]
    keep.append(dict(time=report["checked_at"],release=report["release"],revision=report["revision"],
                     checkpoint=(report.get("checkpoints") or [None])[-1],health=report["health"],preferred=report["preferred"],recoveries=report.get("recoveries",{})))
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
