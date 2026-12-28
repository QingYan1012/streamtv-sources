"""UTC release slots for the four Beijing updates. No external dependencies."""
import datetime as dt
import json
import os
from pathlib import Path
import sys
import time

PERIOD = 6 * 3600
OFFSET = 3600 + 37 * 60
LEAD = 105 * 60


def target(now):
    return (int(now) + LEAD - OFFSET) // PERIOD * PERIOD + OFFSET


def due(now, previous):
    slot = target(now)
    published = dt.datetime.fromisoformat(previous["updated_at"]).timestamp()
    return slot if published < slot else None


def publish_time(slot, now, previous):
    if now < slot or target(now) != slot or due(now, previous) != slot:
        raise ValueError("Early, superseded or already published release")
    return dt.datetime.fromtimestamp(now, dt.timezone.utc).isoformat()


def reusable(artifacts, name, base, now, run_id):
    for item in artifacts:
        run = item.get("workflow_run") or {}
        if (item.get("name") != name or item.get("expired") or not run.get("id")
                or str(run["id"]) == str(run_id) or run.get("head_branch") != "main"
                or not run.get("repository_id") or run["repository_id"] != run.get("head_repository_id")
                or run.get("head_sha") != base):
            continue
        created = dt.datetime.fromisoformat(item["created_at"]).timestamp()
        if 0 <= now-created <= LEAD:
            return str(run["id"])
    return ""


def find_prepared(slot, base):
    """Only reuse trusted main artifacts for the exact same inputs and slot."""
    import hashlib
    import subprocess
    import urllib.parse
    settings = [os.environ.get(k,"") for k in ("INPUT_DISCOVER","INPUT_WORKERS","INPUT_MAX","HK_NODE_ENABLED","REGION_REPO")]
    key = hashlib.sha256(json.dumps(settings).encode()).hexdigest()[:20]
    name = f"release-{slot}-{base}-{key}"
    repo = os.environ["GITHUB_REPOSITORY"]
    run = os.environ["GITHUB_RUN_ID"]
    reuse = ""
    if os.getenv("GITHUB_REF") == "refs/heads/main":
        try:
            def query(url):
                return json.loads(subprocess.check_output(["gh","api","repos/"+repo+url],timeout=10))
            artifacts = query("/actions/artifacts?name="+urllib.parse.quote(name))["artifacts"]
            candidate = reusable(artifacts,name,base,time.time(),run)
            if candidate:
                previous = query("/actions/runs/"+candidate)
                if (previous["path"] == ".github/workflows/sync-sources.yml"
                        and previous["event"] in ("schedule","push","workflow_dispatch")
                        and previous["status"] == "completed" and previous["head_sha"] == base):
                    reuse = candidate
        except (OSError, subprocess.SubprocessError, ValueError, KeyError):
            print("No verified reusable bundle. Starting a fresh build.")
    with open(os.environ["GITHUB_OUTPUT"],"a",encoding="utf8") as out:
        print("artifact="+name,file=out)
        print("reuse="+reuse,file=out)


def main():
    path = Path("status.json")
    if sys.argv[1] == "watch":
        # An early standby run can bridge a delayed cron trigger without starting collection early.
        now = time.time()
        upcoming = target(now) + PERIOD
        delay = upcoming - LEAD - now
        if 0 < delay <= 36*60 and not due(now, json.loads(path.read_bytes())):
            time.sleep(delay + 1)
        return
    if sys.argv[1] == "gate":
        slot = due(time.time(), json.loads(path.read_text(encoding="utf-8")))
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            print(f"slot={slot or ''}", file=out)
            if not slot:
                import mirror_health
                report = Path("docs/dashboard/delivery.json")
                data = json.loads(report.read_bytes()) if report.exists() else {}
                if (data.get("release")==json.loads(path.read_bytes()).get("updated_at")
                        and mirror_health.retry_due(data,time.time())):
                    print("recheck=true",file=out)
            if slot:
                print("Catching up" if slot < time.time() else "Preparing",
                      dt.datetime.fromtimestamp(slot, dt.timezone.utc).isoformat())
        return
    slot = int(sys.argv[2])
    if sys.argv[1] == "lookup":
        find_prepared(slot,sys.argv[3])
        return
    if sys.argv[1] == "wait":
        delay = slot - time.time()
        if delay > LEAD:
            raise ValueError("Invalid release slot")
        if delay > 0:
            time.sleep(delay)
        return
    if sys.argv[1] not in ("stage", "stamp"):
        raise ValueError("Unknown command")
    import dashboard
    import sync
    old = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    status = json.loads(path.read_text(encoding="utf-8"))
    staging = sys.argv[1] == "stage"
    now = time.time()
    # A preview stays on the runner. Stamp revalidates the clock at the gate.
    if staging and (target(now) != slot or due(now,old) != slot):
        raise ValueError("Superseded or duplicate preparation")
    actual = publish_time(slot, slot if staging else now, old)
    history = Path("docs/dashboard/history.json")
    backup = Path(sys.argv[3]).with_name("prior-history.json")
    if staging:
        backup.write_bytes(history.read_bytes() if history.exists() else b"[]")
    elif backup.is_file():
        if int(now)==slot and status["updated_at"]==publish_time(slot,slot,old):
            # The preview is already correct to the published second.
            return
        history.write_bytes(backup.read_bytes())
    if staging or not backup.is_file():
        status["prepared_at"] = status["updated_at"]
    status["updated_at"] = actual
    status["release_slot"] = dt.datetime.fromtimestamp(slot, dt.timezone.utc).isoformat()
    previous = Path(sys.argv[3]).with_name("previous.m3u")
    if previous.is_file() and (staging or not backup.is_file()):
        status["changes"] = dashboard.changes(previous, Path("live.m3u"))
    status["lag_seconds"] = max(0, int(dt.datetime.fromisoformat(status["updated_at"]).timestamp()-slot))
    if "changes" in status and old.get("published_streams"):
        status["retention_pct"] = round(100*(1-status["changes"]["removed"]/old["published_streams"]),2)
    path.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dashboard.build(Path("."), status)
    sync._update_readmes(Path("."), status)


if __name__ == "__main__":
    main()
