"""Family-specific verification for public, non-adult subscription entries."""
import asyncio
import v6_policy as policy
import copy
import ipaddress
import json
import time
from collections import Counter, defaultdict
from urllib.parse import urlsplit

import v4_engine as engine
from source_insights import source_set, read, save


KEYS = ("cn_ipv6_best", "cn_ipv6_hq", "cn_ipv6_cctv", "cn_ipv6_satellite",
        "cn_ipv6_local", "overseas_ipv6", "dualstack_best")


def connectivity(results=None):
    outcomes=policy.parallel([("2400:3200::1",443),("2606:4700:4700::1111",443)])
    if results is not None:
        results.extend(outcomes)
    return "ok" in outcomes


def family(host):
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return None
    if ip.version == 6 and ip.ipv4_mapped:
        return 4
    return ip.version


def literal(url):
    return "://[" in url and family(urlsplit(url).hostname) == 6


def pool_for(api, version):
    # Reuse the existing DNS and private-address filters. Each redirect,
    # variant and media request goes through a separate family-only pool.
    class FamilyPool(api.AsyncHttpPool):
        async def _resolve(self, host, port):
            addresses = await super()._resolve(host, port)
            selected = [s for s in addresses if family(s) == version and
                        not (":" in s and version == 4)]
            if not selected:
                raise OSError("no public address in requested family")
            return selected
    return FamilyPool(max_per_host=5)


def initial(batch, api, entries):
    online = batch.v6_online if hasattr(batch,"v6_online") else api._can_connect_v6()
    groups = defaultdict(list)
    hosts = Counter()
    ratings = batch.family_history.get("sources", {})
    for entry in entries:
        if not entry.url.startswith(("https://", "http://")):
            continue
        host = urlsplit(entry.url).hostname
        if not host or "%" in host:
            continue
        try:
            urlsplit(entry.url).port
        except ValueError:
            continue
        version = family(host)
        if version == 4 and (hosts[host] >= 4 or len(groups[4]) >= 512):
            continue
        if version is None and hosts[host] >= 3:
            continue
        if api.is_adult_entry(entry) or api.is_ad_entry(entry) or api.is_invalid_or_private_stream(entry.url):
            continue
        if version!=6:
            hosts[host] += 1
        groups[version].append(entry)
    def priority(e):
        quality = max((ratings.get(engine.url_stability_id(u), .5) for u in source_set(e)), default=.5)
        history=batch.family_history.get("routes",{}).get(engine.url_stability_id(e.url),0)
        return (-history.bit_count(), api.normalize_name(e.name) not in batch.gaps,-quality,
                (int(engine.url_stability_id(e.url)[:8],16)+batch.epoch*2654435761) % 2**32)
    # Rotate domain samples without inferring AAAA support from the URL path.
    names = sorted(groups[None], key=priority)
    groups[4].sort(key=priority)
    direct = sorted(unique(groups[6]), key=priority)
    # Avoid exhausting the scan on many variants of one channel.
    seen = Counter()
    def turn(entry):
        key=api.normalize_name(entry.name)
        seen[key]+=1
        return seen[key]
    direct.sort(key=turn)
    batch.v6_candidates = []
    for e in direct:
        if api.classify_language(e)=="zh":
            batch.v6_candidates.append(copy.copy(e))
            if len(batch.v6_candidates)==3600:
                break
    sample = names[:512] + [e for e in names[512:] if "ipv6" in urlsplit(e.url).hostname][:128]
    domain_sample=policy.distribute(api,sample,len(sample))
    if not online and getattr(batch,"v6_diagnostics",None):
        batch.v6_sample=policy.sample(direct)
        online=bool(batch.v6_sample["outcomes"].get("ok"))
    # The normal queue remains independent. Try AAAA-only media when the
    # external controls fail but the runner has a plausible IPv6 route.
    net=getattr(batch,"v6_network",{})
    limited=not online and net.get("global_addresses") and net.get("default_route")
    six=policy.distribute(api,direct,2400)
    candidates=domain_sample+six if online else (domain_sample[:64]+six[:32] if limited else [])
    if getattr(batch,"v6_adapter",None) is not None and not online:
        candidates=sample+six
    batch.family_inputs = {
        4:[copy.copy(e) for e in groups[4][:128]+sample[:128]],
        6:[copy.copy(e) for e in candidates],
    }
    batch.v6_online = online
    return online


async def check(api, entries, version, deadline, diagnostics=None):
    if not entries or time.monotonic() >= deadline:
        return [], []
    pool = pool_for(api, version)
    budget = engine.ProbeBudget(deadline,retry_limit=48 if version==6 else 0)
    try:
        # Hosts without this family are ineligible, not broken streams.
        eligible = set()
        gate = asyncio.Semaphore(24)
        async def resolve(host):
            async with gate:
                if time.monotonic()>=deadline:
                    return
                try:
                    await pool._resolve(host,443)
                except OSError as exc:
                    if diagnostics is not None:
                        key="no_aaaa" if "requested family" in str(exc) else "dns_failure"
                        diagnostics[key]=diagnostics.get(key,0)+1
                    return
                eligible.add(host)
        hosts={urlsplit(e.url).hostname for e in entries}
        await asyncio.gather(*(resolve(h) for h in hosts if family(h) is None))
        entries=[e for e in entries if family(urlsplit(e.url).hostname)==version
                 or urlsplit(e.url).hostname in eligible]
        if diagnostics is not None:
            diagnostics.update(domain_hosts=len(hosts)-sum(family(h) is not None for h in hosts),
                               resolved_hosts=len(eligible),eligible=len(entries))
        for e in entries:
            # Reset resolution hints supplied by playlists before media checks.
            e.height=e.fps=e.bitrate_kbps=0
            e.resolution=""
        passed = await api.probe_streams_async(entries, timeout=2.8, concurrency=32,
                                              log_progress=False, pool=pool, budget=budget)
        if diagnostics is not None:
            diagnostics.update(failures=dict(budget.failures),retries=0,recovered=0)
            if budget.timeouts and time.monotonic()+3<deadline:
                retry=engine.ProbeBudget(deadline)
                failed=set(budget.timeouts)
                recovered=await api.probe_streams_async([copy.copy(e) for e in entries[:budget.started] if e.url in failed],
                    timeout=2.8,concurrency=12,log_progress=False,pool=pool,budget=retry)
                passed.extend(recovered)
                diagnostics.update(retries=retry.started,recovered=len(recovered))
        return entries[:budget.started], [e for e in passed if not api.is_adult_entry(e) and not api.is_ad_entry(e)]
    finally:
        await pool.close()


def probe(api, batch, deadline):
    return asyncio.run(run(api,batch,deadline))


async def run(api, batch, deadline):
    until = min(deadline, time.monotonic()+90)
    batch.v6_checks={}
    # Optional trusted async adapter with the same media-check contract as check.
    # Nothing is loaded from upstream feeds or environment-provided code.
    adapter=getattr(batch,"v6_adapter",None) if not batch.v6_online else None
    async def verify():
        if adapter is None:
            return await check(api,batch.family_inputs[6],6,until,batch.v6_checks)
        try:
            async with asyncio.timeout(max(.01,until-time.monotonic())):
                tested,good=await adapter(api,batch.family_inputs[6],6,until,batch.v6_checks)
                offered={e.url for e in batch.family_inputs[6]}
                if not {e.url for e in good}<={e.url for e in tested}<=offered:
                    raise ValueError("Unexpected IPv6 adapter result")
                batch.v6_checks["adapter"]=True
                return tested,good
        except (OSError,TimeoutError,ValueError):
            batch.v6_checks["adapter_error"]=True
            return [],[]
    results = await asyncio.gather(check(api,batch.family_inputs[4],4,until),verify())
    if not batch.v6_online and results[1][0]:
        failures=batch.v6_checks.get("failures",{})
        if results[1][1] or failures.get("media") or failures.get("http"):
            batch.v6_online=True
        else:
            batch.v6_checks["inconclusive"]=len(results[1][0])
            results[1]=([],[])
    return dict(zip((4,6),results))


def unique(entries):
    seen = set()
    for e in entries:
        sp = urlsplit(e.url)
        addr = sp.hostname
        if family(addr)==6:
            addr = ipaddress.ip_address(addr).compressed
        key = (sp.scheme,addr,sp.port or (443 if sp.scheme=="https" else 80),sp.path,sp.query)
        if key not in seen:
            seen.add(key)
            yield e


def provider_hints(entries):
    # Labels are supplied by upstream playlists. They do not prove ASN ownership.
    counts=Counter()
    for e in entries:
        label=(e.name+" "+e.group).lower()
        matched=[k for k,terms in (("telecom",("电信","china telecom")),
                 ("unicom",("联通","china unicom")),("mobile",("移动","china mobile")),
                 ("education",("教育网","cernet"))) if any(t in label for t in terms)]
        counts[matched[0] if len(matched)==1 else "unknown"]+=1
    return dict(counts)


def measure(batch):
    old = batch.family_history
    stats = {}
    state = dict(sources=dict(old.get("sources",{})), routes={})
    for v in (4,6):
        tested, good = batch.family_results[v]
        online = v == 4 or batch.v6_online
        stats[str(v)] = dict(state="unsupported" if not online else "checked" if tested else "deferred",
            queued=len(batch.family_inputs[v]), tested=len(tested), passed=len(good),
            pct=round(100*len(good)/len(tested),2) if tested else None)
    tested, good = batch.family_results[6]
    good_urls = {e.url for e in good}
    scores = Counter()
    counts = Counter()
    routes = state["routes"]
    # Untested routes retain their last observations. Keep only current candidates.
    active={engine.url_stability_id(e.url) for e in batch.v6_candidates+batch.family_inputs[6]}
    routes.update({k:mask for k,mask in old.get("routes",{}).items() if k in active or not tested})
    for e in tested:
        key = engine.url_stability_id(e.url)
        hit = int(e.url in good_urls)
        routes[key] = ((old.get("routes",{}).get(key,0)<<1)|hit)&255
        for url in source_set(e):
            uid = engine.url_stability_id(url)
            counts[uid] += 1
            scores[uid] += hit
    for uid,n in counts.items():
        state["sources"][uid] = round(.6*state["sources"].get(uid,.5)+.4*scores[uid]/n,4)
    stats["6"].update(connectivity=getattr(batch,"v6_diagnostics",[]),stable=sum(routes[engine.url_stability_id(e.url)].bit_count()>=3 for e in good) if tested else None,
                      sources=sum(n>0 for n in scores.values()))
    trend = [x for x in old.get("trend",[]) if x["slot"]<batch.epoch][-6:]
    trend.append(dict(slot=batch.epoch,v4=stats["4"]["pct"],v6=stats["6"]["pct"]))
    stats["trend"]=state["trend"]=trend
    stats["6"].update(network=getattr(batch,"v6_network",{}),sample=getattr(batch,"v6_sample",{}),
        checks=getattr(batch,"v6_checks",{}),alert=len(trend)>=2 and all(x["v6"] is None for x in trend[-2:]),
        discovery_sample=getattr(batch,"discovery_sample",{}),
        node="adapter" if getattr(batch,"v6_checks",{}).get("adapter") else "actions",ranking=sorted((dict(source=k[:12],tested=n,passed=scores[k],
            pct=round(100*scores[k]/n,2)) for k,n in counts.items()),
            key=lambda x:(-x["passed"],-x["pct"]))[:10])
    if len(state["sources"])>3000:
        state["sources"]=dict(sorted(state["sources"].items(),key=lambda item:-item[1])[:3000])
    save(batch.family_path,state)
    return stats, routes


def check_pair(key,entries,m3u,txt):
    expected=[e.url for e in entries]
    feeds=[line for line in m3u.splitlines() if line and not line.startswith("#")]
    plain=[line.partition(",")[2] for line in txt.splitlines() if line and not line.endswith(",#genre#")]
    if expected!=feeds or expected!=plain or m3u.count("#EXTINF:")!=len(expected):
        raise ValueError(f"Inconsistent IPv6 subscription: {key}")


def publish(api, batch, cats, repo, branch, epg, performance):
    def allowed(e):
        return not api.is_ad_entry(e) and not api.is_adult_entry(e)
    batch.v6_candidates=[e for e in batch.v6_candidates if allowed(e)]
    batch.family_results={v:(tested,[e for e in good if allowed(e)])
                          for v,(tested,good) in batch.family_results.items()}
    stats, bits = measure(batch)
    def score(e):
        return (-bits.get(engine.url_stability_id(e.url),0).bit_count(),-min(e.height,2160),
                -(e.bitrate_kbps or 0), e.latency_ms or 99999, e.url)
    def best(entries,limit=3):
        counts = Counter()
        for e in sorted(unique(entries),key=score):
            name = api.normalize_name(e.name)
            if counts[name]<limit:
                counts[name]+=1
                yield e
    lists={k:[] for k in KEYS}
    six = batch.family_results[6][1]
    chinese = [e for e in six if api.classify_language(e)=="zh"]
    for e in best(chinese):
        lists["cn_ipv6_best"].append(e)
        bucket = api.classify_cn_bucket(e)
        if bucket=="cctv":
            lists["cn_ipv6_cctv"].append(e)
        elif "卫视" in e.name or e.group=="卫视频道":
            lists["cn_ipv6_satellite"].append(e)
        elif bucket=="local":
            lists["cn_ipv6_local"].append(e)
        if e.height>=1080:
            lists["cn_ipv6_hq"].append(e)
    lists["overseas_ipv6"]=list(best(e for e in six if api.classify_language(e)!="zh"))
    lists["dualstack_best"]=list(unique([*best(batch.family_results[4][1],1), *best(six,1)]))
    # The full list is explicitly a candidate catalogue, never an input to ranking.
    full = batch.v6_candidates
    lists["cn_ipv6"]=list(unique([*chinese,*full]))
    candidates=lists["cn_ipv6"]
    stats["6"].update(candidates=len(candidates),
        candidate_channels=len({api.normalize_name(e.name) for e in candidates}),
        verified_channels=len({api.normalize_name(e.name) for e in six}) if stats["6"]["tested"] else None,
        candidate_sources=len({u for e in candidates for u in source_set(e)}),
        provider_hints=provider_hints(candidates),
        verified_provider_hints=provider_hints(six) if stats["6"]["tested"] else None)
    stats["6"].update(coverage=policy.breakdown(api,six),queued_mix=policy.breakdown(api,batch.family_inputs[6]),
                      scanned_mix=policy.breakdown(api,batch.family_results[6][0]))
    metadata=policy.retain(api,batch.root,lists,stats["6"],allowed)
    for key,entries in lists.items():
        entries.sort(key=lambda e:(api.GROUP_ORDER.get(e.group,999),api.normalize_name(e.name),score(e)))
        stem = batch.root/"playlists"/key
        url = f"https://gcore.jsdelivr.net/gh/{repo}@{branch}/playlists/{key}.m3u"
        m3u,txt=api.render_m3u(entries,url,epg),api.render_txt(entries)
        if key in KEYS and "ipv6" in key:
            check_pair(key,entries,m3u,txt)
        api.atomic_write_text(stem.with_suffix(".m3u"),m3u)
        api.atomic_write_text(stem.with_suffix(".txt"),txt)
        cats[key]=dict(streams=len(entries),subscription_url=url,**metadata.get(key,{}))
    performance["families"]=stats
    batch.times["total"]=round(time.monotonic()-batch.start,2)
