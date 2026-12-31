"""Retention budget for automatically discovered feeds. Manual feeds are separate."""
import math
import os
import time
from collections import Counter

DEFAULT = 500
MAXIMUM = 800
STEP = 50


def plan(requested, previous, times, demand, now=None):
    base = min(MAXIMUM, max(0, requested))
    slot = int(os.getenv("STREAMTV_SLOT") or 0)
    remaining = int(slot - (time.time() if now is None else now)) if slot else None
    probe = times.get("probe_wall")
    last = previous.get("upstream_capacity", {})
    limit, reason = base, "fixed"
    # Non-default CLI values are explicit limits. Never grow on a manual dry run.
    if base == DEFAULT:
        limit = min(MAXIMUM, max(DEFAULT, last.get("auto_limit", DEFAULT)))
        reason = "hold"
        if remaining is not None and probe is not None:
            if remaining < 360 or probe >= 1500:
                limit = max(DEFAULT, limit - STEP)
                reason = "pressure"
            elif remaining >= 900 and 0 < probe <= 1200 and demand >= limit * .9:
                limit = min(MAXIMUM, limit + STEP)
                reason = "headroom" if limit < MAXIMUM else "ceiling"
    return dict(auto_limit=limit, base=base, maximum=MAXIMUM, reason=reason,
                remaining_seconds=remaining, probe_seconds=probe, eligible=demand)


def metrics(manual, kept, old_auto, hits, budget):
    retained = set(kept) - manual
    enrolled = manual | retained
    contributors = {u for u,n in hits.items() if u and n > 0}
    total = len(enrolled)
    capacity = len(manual) + budget["auto_limit"]
    detail = dict(budget, manual=len(manual), auto=len(retained), total_limit=capacity,
                  added=len(retained - old_auto), removed=len(old_auto - retained),
                  contributing=len(contributors), outside=len(contributors - enrolled),
                  utilization_pct=round(100 * total / capacity, 2) if capacity else 0)
    return dict(active_upstreams=len(contributors & enrolled), total_upstreams=total,
                upstream_capacity=detail)


def quality(batch, passed, normalize, source_id):
    # Exclusive means no other source supplied this normalized channel.
    owners = {}
    hd, ipv6 = Counter(), Counter()
    for entry in passed:
        sources = entry.source_urls or ([entry.source_url] if entry.source_url else [])
        if not sources or entry.is_adult:
            continue
        key = normalize(entry.name)
        sole = next(iter(sources)) if len(sources) == 1 else None
        if key:
            if key not in owners:
                owners[key] = sole
            elif owners[key] != sole:
                owners[key] = None
        if entry.height >= 1080:
            hd.update(sources)
    for entry in getattr(batch, "family_results", {}).get(6, ([], []))[1]:
        ipv6.update(entry.source_urls or ([entry.source_url] if entry.source_url else []))
    unique = Counter(u for u in owners.values() if u)
    prior = getattr(batch,"hosts",{})
    new_unique = Counter(u for name,u in owners.items() if u and prior and name not in prior)
    domestic = Counter()
    memory = getattr(batch,"domestic_memory",())
    if memory:
        import regional
        for e in passed:
            if not e.is_adult and regional.route_id(e.url) in memory:
                domestic.update(e.source_urls or ([e.source_url] if e.source_url else []))
    def weight(n):
        return min(1, math.log1p(n) / math.log(21))
    def rank(url):
        health = batch.scores.get(source_id(url), 0)
        old = getattr(batch,"old",{}).get(source_id(url),{})
        stable = min(1,old.get("stable",0))
        value = (.49*health + .15*weight(unique[url]) + .07*weight(hd[url]) +
                 .08*weight(ipv6[url]) + .08*weight(new_unique[url]) +
                 .07*stable + .06*weight(domestic[url]))
        return value * (.65 if url in batch.copies else 1)
    return rank
