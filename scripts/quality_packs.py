"""Build derivative subscriptions from the same checked public release."""
from collections import Counter,defaultdict
import re
import os
import time
from urllib.parse import urlsplit

import channel_catalog as catalog
import source_insights as insights
import source_watch
import v4_engine as engine

LABELS={
    "best_one": "一台一源|One per channel|各局 1 回線|채널당 1개",
    "best_three": "一台三源|Up to three hosts|各局最大 3 回線|채널당 최대 3개",
    "ultra_stable": "极致稳定|Long-term stable|長期安定|장기 안정",
    "low_latency": "低延迟|Low latency|低遅延|저지연",
    "verified_hd": "实测高清|Verified HD|検証済み HD|검증 HD",
    "verified_4k": "实测 4K|Verified 4K|検証済み 4K|검증 4K",
    "tv_compatible": "电视兼容|TV compatibility|テレビ向け|TV 호환",
    "low_bandwidth": "低带宽|Low bandwidth|低帯域|저대역폭",
    "epg_verified": "节目单匹配|EPG matched|番組表対応|편성표 연결",
    "multi_host": "多主机容灾|Multiple hosts|複数ホスト|다중 호스트",
    "official": "官方域名直连|Approved official hosts|公式ドメイン|공식 도메인",
    "new_verified": "新增优选|New picks|新規厳選|신규 추천"
}
GRADES={"S+":95,"S":90,"A":80,"B":70,"C":60,"D":0}


def grade(value):
    return next(k for k,v in GRADES.items() if value>=v)


def score(e,streak,media,multiple,matched,trust):
    # 25 media, 25 continuity, 15 measured quality, 10 response,
    # 10 moving image, 5 host diversity, 5 guide and 5 source trust.
    delay=e.latency_ms
    speed=0 if not delay else 10 if delay<=500 else 8 if delay<=1000 else 5 if delay<=2000 else 2
    decoded=media.get("decoded",False)
    h=media.get("height",0) if decoded else 0
    picture=15 if h>=2160 else 12 if h>=1080 else 8 if h>=720 else 4 if h else 0
    motion=10 if decoded and media.get("paired") and not media["flags"] else 5 if decoded and not media["flags"] else 0
    return min(100,25+min(25,streak*4)+picture+speed+motion+5*multiple+5*matched+round(5*min(1,max(0,trust))))


def location(e,sources):
    for u in sorted(sources):
        if u.startswith(catalog.BASE):
            m=re.fullmatch(r"([a-z]+)/([a-z]+)\.txt",u[len(catalog.BASE):])
            if m:
                return m.groups()
    area=next((slug for slug,label,pattern in engine.PROVINCE_SPECS if pattern.search(e.name)), "")
    return area,next((x for x,s in (("telecom","电信"),("unicom","联通"),("mobile","移动"),
                       ("broadent","广电"),("education","教育网")) if s in e.name+e.group),"")


FIELDS="score grade streak epg hosts source latency area isp codec verified country fault standard".split()


def attributes(values):
    # One compact versioned extension, retaining all standard M3U attributes.
    tokens=[str(values.get(k,"")) for k in FIELDS]
    body="|".join(v if re.fullmatch(r"[\w.+@:-]{1,120}",v) else "" for v in tokens)
    return ' x-q="1|'+body.rstrip("|")+'"'


def package(api,root,batch,entries,args,epg):
    if batch is None:
        return epg
    config=batch.policy
    available,labels=catalog.guides(root/"epg.xml.gz")
    groups=defaultdict(list)
    stats=Counter(matched=0,before=0)
    logos={}
    previous=batch.previous_names
    channels=batch.catalog[0]
    stats["catalog_channels"]=len(channels)
    for e in entries:
        guide,standard=catalog.match(e,batch.catalog,available,labels)
        stats["before"]+=int(e.tvg_id in available)
        if guide:
            e.tvg_id=guide
            stats["matched"]+=1
        elif standard and not e.tvg_id:
            e.tvg_id=standard
        # Distinct editions are independent identities, even with the same name.
        identity=(standard or api.normalize_name(catalog.key(e.name)),e.tvg_id if "@" in (e.tvg_id or "") else "")
        if e.tvg_logo and e.tvg_logo.startswith("https://") and not api.is_invalid_or_private_stream(e.tvg_logo):
            logos.setdefault(identity,e.tvg_logo)
        groups[identity].append((e,guide,standard))
    api._RENDER_FAST.clear()
    api._PKG_CACHE.clear()
    packs={k:[] for k in LABELS}
    grades,regions,providers,sources=Counter(),Counter(),Counter(),Counter()
    top=[]
    threshold=GRADES.get(config["min_grade"],70)
    for identity,items in groups.items():
        hosts={urlsplit(e.url).hostname for e,_,_ in items}
        multiple=len(hosts)>1
        ranked=[]
        for e,guide,standard in items:
            host=urlsplit(e.url).hostname
            origin=insights.source_set(e)
            sources.update({source_watch.repository(u) for u in origin} - {insights.OWN})
            area,isp=location(e,origin)
            if area:
                regions[area]+=1
            if isp:
                providers[isp]+=1
            if not e.tvg_logo and identity in logos:
                e.tvg_logo=logos[identity]
                stats["repaired_logos"]+=1
            streak=engine.url_success_streak(e.url,api._STABILITY_MAP)
            media=batch.media.get(e.url,{})
            flags=media.get("flags",[])
            verified=bool(media.get("decoded") and not {"black","static","corrupt"}.intersection(flags) and not media.get("repeat"))
            height=media.get("height",0) if verified else 0
            if height and media.get("width"):
                e.height=height
                e.resolution=f"{media['width']}x{height}"
            trust=max((batch.scores.get(engine.url_stability_id(u),.5) for u in origin),default=.5)
            if host in config["prefer_hosts"]:
                trust=1
            value=score(e,streak,media,multiple,bool(guide),trust)
            label=grade(value)
            grades[label]+=1
            codec=media.get("codec","") if verified else ""
            official=host in config["official_hosts"] and urlsplit(e.resolved_url or e.url).hostname in config["official_hosts"]
            kind="official" if official else "unicast" if any(u.startswith(catalog.BASE) for u in origin) else "community"
            attrs=attributes(dict(score=value,grade=label,streak=streak,codec=codec,epg=int(bool(guide)),
                             area=area,isp=isp,hosts=len(hosts),source=kind,standard=standard if standard!=e.tvg_id else "",
                             country=channels.get(standard,{}).get("country",""),verified=height or "",
                             latency=e.latency_ms or "",fault=media.get("repeat") or (flags[0] if flags else "")))
            e._m3u=api._fmt_m3u(e).replace("#EXTINF:-1","#EXTINF:-1"+attrs,1)
            # Keep uncertain items out of recommendations without banning the whole host.
            if media.get("repeat") or {"black","static","corrupt"}.intersection(flags) or media.get("decoded") is False:
                stats["withheld"]+=1
                continue
            if engine.is_audio_stream(e.name,e.group,e.url):
                continue
            ranked.append((value,e,host))
            # Evidence-specific lists still accept a confirmed, newly discovered
            # stream before it has accumulated seven releases of history.
            if guide:
                packs["epg_verified"].append(e)
            if streak>=config["stable_rounds"]:
                packs["ultra_stable"].append(e)
            fast=0<(e.latency_ms or 0)<=config["low_latency_ms"]
            tests={
                "low_latency":fast and (value>=threshold or verified or streak>=3),
                "verified_hd":height>=1080,"verified_4k":height>=2160,
                "tv_compatible":codec=="h264" and media.get("audio") in ("aac","mp2","mp3") and 0<height<=1080,
                "low_bandwidth":verified and 0<media.get("kbps",0)<=config["low_bandwidth_kbps"],
                "official":official,
                "new_verified":bool(previous) and api.normalize_name(e.name) not in previous and verified}
            for k,ok in tests.items():
                if ok:
                    packs[k].append(e)
        ranked.sort(key=lambda x:(-x[0],x[1].latency_ms or 99999,x[1].url))
        distinct={}
        for value,e,host in ranked:
            distinct.setdefault(host,e)
        best=list(distinct.values())[:3]
        if best:
            packs["best_one"].append(best[0])
            packs["best_three"].extend(best)
            top.append((ranked[0][0],len(distinct),best[0].name))
        if len(best)>=2:
            packs["multi_host"].extend(best)
    batch.extra={}
    for key,items in packs.items():
        path=root/"playlists"/key
        url=f"https://gcore.jsdelivr.net/gh/{args.repo}@{args.branch}/playlists/{key}.m3u"
        api.atomic_write_text(path.with_suffix(".m3u"),api.render_m3u(items,url,epg[0]))
        api.atomic_write_text(path.with_suffix(".txt"),api.render_txt(items))
        batch.extra[key]=dict(streams=len(items),subscription_url=url)
    stats.update(lines=len(entries),channels=len(groups),multi=len(packs["multi_host"]),best=len(packs["best_one"]))
    missing_path=root/"playlists/.channel-outages.json"
    outages=insights.read(missing_path,{})
    seen={api.normalize_name(e.name) for e in entries}
    ids={insights.review_key(n) for n in seen}
    recovered=[batch.epoch-start for uid,start in outages.items() if uid in ids]
    pending={uid:start for uid,start in outages.items() if uid not in ids and 0<=batch.epoch-start<120}
    for name in previous-seen:
        pending.setdefault(insights.review_key(name),batch.epoch)
    insights.save(missing_path,pending)
    stats["missing"]=len(pending)
    stats["returned"]=len(recovered)
    stats["return_hours"]=round(6*sum(recovered)/len(recovered),1) if recovered else None
    point=dict(epoch=batch.epoch,slot=int(os.getenv("STREAMTV_SLOT") or time.time()),matched=stats["matched"],lines=len(entries),recommended=len(top),
               decoded=batch.deep.get("decoded",0),isolated=batch.deep.get("suspect",0),
               capacity=batch.capacity["auto_limit"],admitted=len(batch.promoted),returned=len(recovered),missing=len(pending))
    path=root/"playlists/.quality-history.json"
    trend=[p for p in insights.read(path,[]) if batch.epoch-120<p["epoch"]<batch.epoch]+[point]
    insights.save(path,trend)
    batch.summary["quality"]=dict(stats,deep=batch.deep,grades=dict(grades),regions=dict(regions),
        providers=dict(providers),leaders=sorted(top,reverse=True)[:15],
        sources=sources.most_common(20),
        trend=trend,watch=len(batch.unicast),mirror=batch.mirror,capacity=batch.capacity)
    return epg
