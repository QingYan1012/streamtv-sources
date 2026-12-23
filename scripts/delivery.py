"""Compare the public Gcore endpoint to the exact publication, including nested playlists."""
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
from urllib.parse import quote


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


def verify(root, repo, branch, *, delays=(8,30,60), budget=530, fetch=request, pause=time.sleep):
    base = "/gh/" + quote(repo) + "@" + quote(branch, safe="") + "/"
    expected = {name:hashlib.sha256((root/name).read_bytes()).digest() for name in files(root)}
    deadline = time.monotonic()+budget
    failures = dict.fromkeys(expected, "pending")

    def check(item):
        name, previous = item
        if time.monotonic() >= deadline:
            return name, previous
        path = base + quote(name)
        try:
            body = fetch("https://gcore.jsdelivr.net"+path)
            if hashlib.sha256(body).digest() == expected[name]:
                return name, None
            return name, "mismatch"
        except (OSError, subprocess.SubprocessError):
            return name, "unavailable"

    def purge(name):
        if time.monotonic() < deadline:
            try:
                fetch("https://purge.jsdelivr.net"+base+quote(name))
            except (OSError, subprocess.SubprocessError):
                pass

    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for delay in delays:
            if not failures or time.monotonic() >= deadline:
                break
            list(pool.map(purge, failures))
            pause(min(delay, max(0, deadline-time.monotonic())))
            failures = {k:v for k,v in pool.map(check, failures.items()) if v}
            print("CDN checked",len(expected)-len(failures),"/",len(expected),flush=True)
    return {"total":len(expected),"failures":failures}


def main():
    import sync
    root = Path(".")
    status = json.loads(Path("status.json").read_bytes())
    report = verify(root,os.environ["GITHUB_REPOSITORY"],os.environ["GITHUB_REF_NAME"])
    report.update(release=status["updated_at"],checked_at=dt.datetime.now(dt.timezone.utc).isoformat())
    target = root/"docs/dashboard/delivery.json"
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+chr(10),encoding="utf8")
    sync._update_readmes(root,status)
    if report["failures"]:
        print("::warning::CDN pending or different:",len(report["failures"]), "See docs/dashboard/delivery.json")
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf8") as out:
        print("Gcore CDN", report["total"]-len(report["failures"]),"/",report["total"],file=out)
        for name,reason in report["failures"].items():
            print("-",name,reason,file=out)


if __name__ == "__main__":
    main()
