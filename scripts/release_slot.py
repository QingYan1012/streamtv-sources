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
            if slot:
                print("Catching up" if slot < time.time() else "Preparing",
                      dt.datetime.fromtimestamp(slot, dt.timezone.utc).isoformat())
        return
    slot = int(sys.argv[2])
    if sys.argv[1] == "wait":
        delay = slot - time.time()
        if delay > LEAD:
            raise ValueError("Invalid release slot")
        if delay > 0:
            time.sleep(delay)
        return
    if sys.argv[1] != "stamp":
        raise ValueError("Unknown command")
    import dashboard
    import sync
    old = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    status = json.loads(path.read_text(encoding="utf-8"))
    status["prepared_at"] = status["updated_at"]
    status["updated_at"] = publish_time(slot, time.time(), old)
    status["release_slot"] = dt.datetime.fromtimestamp(slot, dt.timezone.utc).isoformat()
    previous = Path(sys.argv[3]).with_name("previous.m3u")
    if previous.is_file():
        status["changes"] = dashboard.changes(previous, Path("live.m3u"))
    status["lag_seconds"] = max(0, int(dt.datetime.fromisoformat(status["updated_at"]).timestamp()-slot))
    if "changes" in status and old.get("published_streams"):
        status["retention_pct"] = round(100*(1-status["changes"]["removed"]/old["published_streams"]),2)
    path.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dashboard.build(Path("."), status)
    sync._update_readmes(Path("."), status)


if __name__ == "__main__":
    main()
