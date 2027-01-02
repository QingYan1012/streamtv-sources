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


def request_order(entries, known, identify, bucket, normalize, weak=(), epoch=0, stats=None, uncovered=()):
    # Resolve the best address before reserving a channel's first position.
    queues = [deque() for _ in range(5)]
    best = {}
    items = []
    for e in entries:
        channel = normalize(e.name)
        uid = identify(e.url)
        focus = bucket(e) in ("cctv","satellite","local") or "卫视" in e.name
        lane = 0 if uid in known else 1 if focus else 2
        if uid in weak:
            lane = 3
        if (channel not in best or lane < best[channel][0] or
                lane == best[channel][0] and uid in uncovered and identify(best[channel][1].url) not in uncovered):
            best[channel] = lane, e
        items.append((e,channel,lane,uid))
    deferred = []
    for e,channel,lane,uid in items:
        first, leader = best[channel]
        if e is not leader:
            if lane == 3 and first == 0 and (int(uid,16)+epoch)%4:
                deferred.append(e)
                continue
            lane = 3
        elif lane == 3:
            lane = 2
        if e is leader and uid in uncovered and lane!=0 and uid not in weak:
            lane = 4
        queues[lane].append(e)
    if stats is not None:
        stats.update(distinct_channels=len(best), weak_deferred=len(deferred),
                     scheduled=len(items)-len(deferred), known_first=len(queues[0]), overseas_unchecked=len(queues[4]))
    while any(queues):
        for i in ((0,1,4,2,0,1,4,2) if any(queues[j] for j in (0,1,2,4)) else (3,)):
            if queues[i]:
                yield queues[i].popleft()
    # Keep the complete shared index for overseas measurements and old nodes.
    yield from deferred


def weak_domestic(root, now):
    path = root/"playlists"/".quality-domestic.json"
    if not path.is_file():
        return set()
    history = json.loads(path.read_bytes())
    window = sum(1 << i for i,t in enumerate(history.get("times", [])[:128])
                 if 0 <= now-t <= 14*86400)
    return {uid for uid,(checked,passed) in history.get("routes",{}).items()
            if (checked & window).bit_count() >= 4 and not passed & checked & window}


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
        audit.update(tuning=domestic.get("tuning",{}),checked=len(domestic["checked"]), passed=len(domestic["hits"]),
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
    scheduled = (stages or {}).get("domestic_policy",{}).get("scheduled",0)
    audit.update(scheduled=scheduled, coverage_pct=round(100*audit.get("checked",0)/scheduled,2) if scheduled else None,
                 outcome="adopted" if audit["accepted"] else "rejected" if domestic else (stages or {}).get("relay","missing"))
    status["domestic_receipt"] = audit
