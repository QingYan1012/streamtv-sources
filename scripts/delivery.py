"""Compare the public Gcore endpoint to the exact publication, including nested playlists."""
import json
import os
from pathlib import Path
import subprocess
import time
import sys
import mirror_health as mh


def files(root):
    names = ["live.m3u","live.txt","adult.m3u","adult.txt","epg.xml.gz","epg_upstream.txt",
             "status.json","upstream.txt","index_pages.txt"]
    for p in (root/"playlists").rglob("*"):
        rel = p.relative_to(root)
        if p.suffix in (".m3u",".txt") and not any(s.startswith(".") for s in rel.parts):
            names.append(rel.as_posix())
    return sorted(name for name in names if (root/name).is_file() and not (root/name).is_symlink())


def request(url):
    raw = subprocess.check_output(["curl","-sSL","--proto","=https","--write-out","\n%{http_code}",
                                    "--connect-timeout","4","--max-time","12",url],timeout=15)
    body,_,code=raw.rpartition(b"\n")
    if code!=b"200":
        raise mh.HTTPFailure(int(code))
    return body


def save_report(root, status, report, old=None, retry=False):
    import sync
    folder = root/"docs/dashboard"
    target = folder/"delivery.json"
    history = folder/"mirror-history.json"
    previous = json.loads(history.read_bytes()) if history.is_file() else []
    mh.rank(report,previous)
    if old is not None:
        mh.checkpoint(report,old,retry,os.getenv("GITHUB_RUN_ID"))
    history.write_text(json.dumps(mh.history(previous,report),ensure_ascii=False,separators=(",",":"))+chr(10),encoding="utf8")
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+chr(10),encoding="utf8")
    sync._update_readmes(root,status)


def timing_history(previous,status,env):
    release=status["updated_at"]
    prior=previous.get("timings",[])
    if previous.get("release")==release or any(row["release"]==release for row in prior):
        return prior
    perf=status.get("performance",{})
    row=dict(perf.get("seconds",{}),release=release,
             new_per_min=perf.get("contributions",{}).get("new_routes_per_minute"))
    for name in ("wait","push"):
        value=env.get(name.upper()+"_MS","")
        if value.isdigit():
            row[name]=int(value)/1000
    return [*prior[-6:],row]


def main():
    root = Path(".")
    status = json.loads(Path("status.json").read_bytes())
    repo,branch = os.environ["GITHUB_REPOSITORY"],os.environ["GITHUB_REF_NAME"]
    previous = json.loads((root/"docs/dashboard/delivery.json").read_bytes()) if (root/"docs/dashboard/delivery.json").exists() else {}
    retry = "--recheck" in sys.argv
    if retry:
        if previous.get("release") != status["updated_at"] or not mh.retry_due(previous,time.time()):
            return
        revision = previous["revision"]
    else:
        revision = subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
    contents = {p:(root/p).read_bytes() for p in files(root)}
    report = mh.scan(contents,repo,branch,revision,status["updated_at"],previous,
                     retry=retry,dynamic_sha=True,purge=request,confirm_after=60,snapshot_after=90,budget=420 if retry else 540)
    report["timings"]=timing_history(previous,status,os.environ)
    save_report(root,status,report,previous,retry)
    if report["failures"]:
        print("::warning::CDN pending or different:",len(report["failures"]), "See docs/dashboard/delivery.json")
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf8") as out:
        print("Checkpoint",json.dumps(report["checkpoints"][-1]),file=out)
        print("SHA 90s rechecks",report["snapshot_rechecks"],file=out)
        print("Quick confirmations",report["quick_checks"],file=out)
        for key,stats in report["health"].items():
            print("-",key,stats["match_pct"],"% matched,",stats["eligible_pct"],"% eligible",file=out)
        print("Gcore CDN", report["total"]-len(report["failures"]),"/",report["total"],file=out)
        for name,reason in report["failures"].items():
            print("-",name,reason,file=out)


if __name__ == "__main__":
    main()
