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
    return subprocess.check_output(["curl","--silent","--fail","--location","--proto","=https",
                                    "--connect-timeout","4","--max-time","12",url],timeout=15)


def save_report(root, status, report):
    import sync
    folder = root/"docs/dashboard"
    target = folder/"delivery.json"
    history = folder/"mirror-history.json"
    previous = json.loads(history.read_bytes()) if history.is_file() else []
    mh.rank(report,previous)
    history.write_text(json.dumps(mh.history(previous,report),ensure_ascii=False,separators=(",",":"))+chr(10),encoding="utf8")
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+chr(10),encoding="utf8")
    sync._update_readmes(root,status)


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
                     retry=retry,purge=request,budget=420 if retry else 540)
    save_report(root,status,report)
    if report["failures"]:
        print("::warning::CDN pending or different:",len(report["failures"]), "See docs/dashboard/delivery.json")
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf8") as out:
        print("Gcore CDN", report["total"]-len(report["failures"]),"/",report["total"],file=out)
        for name,reason in report["failures"].items():
            print("-",name,reason,file=out)


if __name__ == "__main__":
    main()
