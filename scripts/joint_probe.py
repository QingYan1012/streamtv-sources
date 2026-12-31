"""Helpers for mainland relay scheduling and comparable regional metrics."""
from collections import deque
from datetime import datetime
import json
import time


def recent_domestic(root, now):
    path = root/"playlists"/".quality-domestic.json"
    if not path.is_file():
        return set()
    history = json.loads(path.read_bytes())
    window = sum(1 << i for i,t in enumerate(history.get("times", [])[:128])
                 if 0 <= now-t <= 14*86400)
    return {uid for uid,(checked,passed) in history.get("routes",{}).items()
            if checked & passed & window and passed & (checked & -checked)}


def request_order(entries, known, identify, bucket, normalize):
    # The domestic node may exhaust its budget. Cover different stations first,
    # reserving room for new Chinese feeds and general exploration.
    queues = [deque(), deque(), deque()]
    seen = set()
    for e in entries:
        channel = normalize(e.name)
        known_good = identify(e.url) in known
        focus = bucket(e) in ("cctv","satellite","local") or "卫视" in e.name
        lane = 0 if known_good else 1 if focus else 2
        if channel in seen:
            lane = 2
        elif lane != 2:
            seen.add(channel)
        queues[lane].append(e)
    while any(queues):
        for i in (0,1,1,2):
            if queues[i]:
                yield queues[i].popleft()


def regional_votes(rows, hits, stable, votes, identify):
    # Within the same quality tier prefer repeated local success over a single cross-node win.
    return {rows[i][1]: votes[rows[i][1]] + 2*int(identify(rows[i][1]) in stable)
            for i in hits}


def compare(hits, other, other_checked):
    # An untested route on the other node is not evidence of regional exclusivity.
    different = hits.keys() - other.keys()
    return dict(shared=len(hits.keys() & other.keys()),
                exclusive=len(different & other_checked),
                peer_unchecked=len(different - other_checked))


def receipt(status, stages, domestic, valid, foreign):
    cn = status["regions"]["domestic"]
    audit = dict(job=(stages or {}).get("job"), sent=(stages or {}).get("sent"),
                 downloads=(stages or {}).get("downloads"), accepted="domestic" in valid,
                 returned=domestic is not None, state=cn["state"])
    if domestic:
        audit.update(checked=len(domestic["checked"]), passed=len(domestic["hits"]),
                     measured_at=cn.get("checked_at") if audit["accepted"] else None)
    if cn.get("checked_at"):
        when = (stages or {}).get("slot") or time.time()
        audit["age_at_slot_seconds"] = max(0, int(when-datetime.fromisoformat(cn["checked_at"]).timestamp()))
    if "domestic" in valid and "overseas" in valid:
        a, b = valid["domestic"][0], valid["overseas"][0]
        cn["comparison"] = compare(a,b,set(foreign["checked"]))
        status["regions"]["overseas"]["comparison"] = compare(b,a,set(domestic["checked"]))
    audit["subscriptions"] = {k:status["categories"][k]["streams"]
                              for k in ("domestic","domestic_hq","domestic_stable")
                              if k in status["categories"] and "streams" in status["categories"][k]}
    status["domestic_receipt"] = audit
