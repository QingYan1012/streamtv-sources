"""Current-batch recovery only. Previous packs are candidate lists, never proof of playback."""
import asyncio
from collections import Counter
import time
from urllib.parse import urlsplit

import channel_guard
import v4_engine as engine

PACKS = ("domestic", "domestic_hq", "domestic_stable")
DROP = 20


def shrinking(before, after):
    return [key for key in PACKS if before.get(key,0) and
            after.get(key,0)*100 <= before[key]*(100-DROP)]


def prior_candidates(root, rows, policy, api):
    """Keep the shared indices consistent. Private node receives indices, not historic outcomes."""
    prior = {}
    counts = {}
    for key in PACKS:
        path = root/"playlists"/(key+".m3u")
        if not path.exists():
            continue
        urls = set()
        for name,url,_ in channel_guard.records(path.read_text(encoding="utf8"),engine):
            if url in urls or api.is_invalid_or_private_stream(url):
                continue
            entry = api.ChannelEntry(name,url,api.infer_group(name,""))
            if api.is_ad_entry(entry) or api.is_adult_entry(entry):
                continue
            urls.add(url)
            prior.setdefault(url, (entry,set()))[1].add(key)
        counts[key] = len(urls)
    if not prior or not rows or not policy.get("scheduled"):
        return {}
    # Do not displace a current signed address with an expired token.
    fingerprints = {channel_guard.fingerprint(r[1]) for r in rows}
    extra = []
    for u,(e,keys) in sorted(prior.items(),key=lambda item:-len(item[1][1])):
        if len(extra)>=min(4000,120000-len(rows)):
            break
        uid = channel_guard.fingerprint(u)
        if uid not in fingerprints:
            extra.append([e.name,u,e.group,"",""])
            fingerprints.add(uid)
    n = policy["scheduled"]
    active = rows[:n]+extra
    # Rotate historical backups into the first part of the scan without starving new channels.
    preferred = [r for r in active if r[1] in prior]
    preferred.sort(key=lambda r:-len(prior[r[1]][1]))
    rest = iter(r for r in active if r[1] not in prior)
    merged = []
    for r in preferred:
        merged.append(r)
        other = next(rest,None)
        if other is not None:
            merged.append(other)
    merged.extend(rest)
    rows[:n] = merged
    policy.update(scheduled=len(merged),history_extra=len(extra),history_priority=len(preferred))
    indices = {key:[] for key in PACKS}
    for i,row in enumerate(merged):
        if row[1] in prior:
            for key in prior[row[1]][1]:
                indices[key].append(i)
    return dict(before=counts,indices=indices)


def indexed(request):
    rows = request["items"]
    groups = request.get("recovery",{}).get("indices",{})
    return {k:{rows[i][1] for i in groups.get(k,[]) if type(i) is int and 0<=i<len(rows)}
            for k in PACKS}


def plan(request, all_items, checked, passed, api):
    historical = indexed(request)
    old = request.get("recovery",{}).get("before",{})
    good = {e.url for e in passed}
    def projected_count(entries):
        # Match regional packaging's per-channel ceiling before deciding whether to recover.
        counts = Counter(api._channel_profile(e.name)[0] for e in entries
                         if not api.is_ad_entry(e) and not api.is_adult_entry(e))
        return sum(min(20 if name.startswith("cctv") else 5,n) for name,n in counts.items())
    projected = dict(domestic=projected_count(passed),
                     domestic_hq=projected_count(e for e in passed if api.is_high_bitrate_entry(e)),
                     domestic_stable=projected_count(e for e in passed if e.url in historical["domestic_stable"]))
    trigger = shrinking(old,projected)
    attempted = {e.url for e in checked}
    rescue, regular = [], []
    for e in all_items:
        if e.url in good:
            continue
        if trigger and any(e.url in historical[k] for k in trigger):
            rescue.append(e)
        elif e.url not in attempted:
            regular.append(e)
    rescue.sort(key=lambda e:(e.url in attempted,e.url not in historical["domestic_stable"],
                              e.url not in historical["domestic_hq"]))
    return trigger, rescue, regular


def run(request,items,seconds,limit,api):
    """Bound both phases by the existing scan deadline, preserving decode/upload time."""
    end = time.monotonic()+seconds
    original = list(items)
    historical = indexed(request)
    for e in items:
        if e.url in historical["domestic"]:
            e._probe_tier = 0
    reserve = min(120,seconds//12) if seconds>=360 and any(historical.values()) else 0
    ok,stats = engine.run_probes(items,api.probe_streams_async,4,limit,end-reserve,mainland=limit>48)
    if not reserve or end-time.monotonic()<12:
        return ok,stats
    trigger,rescue,regular = plan(request,original,items,ok,api)
    if not rescue and not regular:
        return ok,stats
    # Share the final window among hosts. Even if no shrinkage, use it for uncovered routes.
    # Cover missing channels before spending the rest of the window on duplicate addresses.
    represented = {api.normalize_name(e.name) for e in ok}
    first,duplicates = [],[]
    for entry in regular:
        key = api.normalize_name(entry.name)
        (duplicates if key in represented else first).append(entry)
        represented.add(key)
    queue = rescue+first+duplicates
    for e in queue:
        e._probe_tier = 0 if e.url in historical["domestic_stable"] else 1
    engine.spread_hosts(queue,256)
    budget = engine.ProbeBudget(end-12)
    started = time.monotonic()
    budget.activity = []
    budget.mainland = True
    speed = min(limit,32 if stats.get("probe_feedback",{}).get("network",0)>3 else 48)
    try:
        extra = asyncio.run(api.probe_streams_async(queue,timeout=3.5,concurrency=speed,budget=budget,log_progress=False))
    except OSError:
        extra = []
    old = {e.url for e in items}
    ids = {e.url for e in rescue}
    issued = set(budget.dispatched)-budget.unreached
    new = issued-old
    added = [e for e in queue if e.url in new]
    items.extend(added)
    ok.extend(extra)
    tune = stats["probe_tuning"]
    tune["network"] = dict(Counter(tune.get("network",{}))+budget.metrics)
    tune["network"]["extra_channels"] = len({api.normalize_name(e.name) for e in extra}-
        {api.normalize_name(e.name) for e in ok[:len(ok)-len(extra)]})
    duration = max(0,time.monotonic()-started)
    primary = max(0,started-(end-seconds))
    import probe_tuning
    activity = probe_tuning.activity_stats(budget.activity)
    if activity and "mean_x100" in tune:
        tune["peak"] = max(tune["peak"],activity["peak"])
        tune["mean_x100"] = round((tune["mean_x100"]*primary+activity["mean_x100"]*duration)/max(.001,primary+duration))
    tune["rescue"] = dict(triggered=len(trigger), checked=len(issued & ids),
                          recovered=sum(e.url in ids for e in extra), additional=len(added),
                          retries=len(issued & old))
    stats["probe_failures"] = dict(Counter(stats["probe_failures"])+Counter(budget.failures))
    return ok,stats


def audit(root,status,previous):
    from source_insights import read,save
    def counts(s):
        return {k:s.get("categories",{}).get(k,{}).get("streams",0) for k in PACKS}
    before,after = counts(previous),counts(status)
    receipt = status["domestic_receipt"]
    record = dict(job=receipt["job"],adopted=receipt["accepted"],before=before,after=after,
                  checked=receipt.get("checked",0),passed=receipt.get("passed",0),
                  rescue=receipt.get("tuning",{}).get("rescue",{}),
                  below=shrinking(before,after) if receipt["accepted"] else [])
    path = root/"playlists"/".domestic-trend.json"
    history = [x for x in read(path,[]) if x.get("job")!=record["job"]]
    if record["job"]:
        save(path,(history+[record])[-28:])
    status["domestic_guard"] = record
    if record["below"]:
        print("::warning::Domestic subscriptions still below 80% after fresh checks:",record["below"],flush=True)
