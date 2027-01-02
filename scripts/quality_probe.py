"""Extra bounded checks run only in the scheduled preparation process."""
import asyncio
from collections import Counter
import hashlib
import json
import os
import subprocess
import time
from urllib.parse import urlsplit

import channel_guard as guard
from source_insights import read,save
import v4_engine as engine


def inspect(raw):
    args=["ffprobe","-v","error","-protocol_whitelist","pipe","-show_entries",
          "stream=codec_type,codec_name,width,height,bit_rate,avg_frame_rate","-of","json","pipe:0"]
    try:
        result=subprocess.run(args,input=raw,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                              timeout=2,env={k:v for k,v in os.environ.items() if "TOKEN" not in k})
        streams=json.loads(result.stdout).get("streams",[])
        video=next((x for x in streams if x.get("codec_type")=="video"),{})
        audio=next((x for x in streams if x.get("codec_type")=="audio"),{})
        a,b=video.get("avg_frame_rate","0/1").split("/")
        return dict(codec=video.get("codec_name",""),audio=audio.get("codec_name",""),
                    width=int(video.get("width",0)),height=int(video.get("height",0)),
                    fps=round(int(a)/max(1,int(b)),1),kbps=int(video.get("bit_rate","0"))//1000)
    except (OSError,subprocess.TimeoutExpired,ValueError,TypeError):
        return {}


def evidence(raw,other,decoded,flags,inspect_frames):
    info=dict(inspect(raw))
    info.update(decoded=decoded,flags=list(flags))
    if other:
        ok,warnings=inspect_frames(other)
        info["paired"]=ok
        both=sorted({"black","static"} & set(flags) & set(warnings))
        if decoded and ok and both:
            info["repeat"]=both[0]
        if decoded and ok and len(raw)>65536 and raw==other:
            info["repeat"]="loop"
    return info


def choose(api,batch,entries):
    groups=[[],[],[]]
    for e in entries:
        if api.is_ad_entry(e) or api.is_adult_entry(e) or engine.is_audio_stream(e.name,e.group,e.url):
            continue
        k=api.normalize_name(e.name)
        tier=0 if guard.fingerprint(e.url) in batch.visual_pending or k in batch.gaps or not batch.hosts.get(k) else 1 if e.height>=1080 or "央视" in e.group or "卫视" in e.name else 2
        groups[tier].append(e)
    limit=min(100,max(0,int(batch.policy["deep_samples"])))
    for g in groups:
        g.sort(key=lambda e:(guard.fingerprint(e.url) in batch.visual_pending,hashlib.blake2s(f"{batch.epoch}:{e.url}".encode(),digest_size=8).digest()))
    selected=[]
    hosts=Counter()
    names=set()
    while len(selected)<limit and any(groups):
        for g in (groups[0],groups[1],groups[0],groups[2]):
            if not g or len(selected)>=limit:
                continue
            e=g.pop()
            host=urlsplit(e.url).hostname
            name=api.normalize_name(e.name)
            if hosts[host]<3 and name not in names:
                hosts[host]+=1
                names.add(name)
                selected.append(e)
    return selected


def recheck_new(api,batch,entries,deadline):
    """Verify new channel representatives with a new pool, within the slot budget."""
    if not os.getenv("STREAMTV_STAGE") or not batch.hosts:
        return entries
    remaining = min(40,deadline-time.monotonic()-12)
    if remaining < 14:
        return entries
    candidates = {}
    by_host = Counter()
    for entry in entries:
        key = api.normalize_name(entry.name)
        if key in batch.hosts or key in candidates or api.is_adult_entry(entry) or api.is_ad_entry(entry):
            continue
        host = urlsplit(entry.url).hostname
        if by_host[host]>=12:
            continue
        candidates[key] = entry
        by_host[host]+=1
        if len(candidates)>=768:
            break
    if not candidates:
        return entries
    import copy
    budget = engine.ProbeBudget(time.monotonic()+remaining-10)
    checked = asyncio.run(api.probe_streams_async([copy.copy(e) for e in candidates.values()],
                          timeout=3,concurrency=64,log_progress=False,budget=budget))
    confirmed = {e.url for e in checked}
    failed = set(budget.dispatched)-confirmed
    batch.summary["new_recheck"] = dict(checked=len(budget.dispatched),confirmed=len(confirmed),withheld=len(failed))
    return [entry for entry in entries if entry.url not in failed]


def sample(api,batch,entries,deadline):
    batch.media={}
    batch.deep={}
    if not os.getenv("STREAMTV_STAGE") or not int(os.getenv("STREAMTV_SLOT") or 0):
        return
    end=min(deadline,time.monotonic()+min(60,max(0,batch.policy["deep_seconds"])))
    if end-time.monotonic()<10:
        batch.deep={"deferred":True}
        return
    path=batch.root/"playlists/.visual-review.json"
    past=read(path,{})
    batch.visual_pending=set(past)
    selected=choose(api,batch,entries)
    selected.sort(key=lambda e:guard.fingerprint(e.url) not in batch.visual_pending)
    rows=[[e.name,e.url,e.group] for e in selected]
    details={}
    batch.deep=asyncio.run(api.regional.decode_sample(rows,[[i] for i in range(len(rows))],end,evidence=details))
    # Repeated visuals across distinct names are review evidence, not a host ban.
    frames=Counter(x["visual"] for x in details.values() if x.get("visual"))
    current={k:v for k,v in past.items() if batch.epoch-v[0]<28}
    for i,data in details.items():
        url=rows[i][1]
        batch.media[url]=data
        key=guard.fingerprint(url)
        signature=data.get("visual")
        if signature and signature in batch.policy.get("blocked_frames",[]):
            guard.merge_evidence([key])
            data["repeat"]="known_ad"
        elif signature and frames[signature]>=3 and "static" in data.get("flags",[]):
            data["repeat"]="shared_static"
        reason=data.get("repeat")
        if reason:
            previous=past.get(key)
            if previous and previous[1]==reason and 0<batch.epoch-previous[0]<28:
                guard.merge_review({key:reason})
            current[key]=[batch.epoch,reason]
        elif data.get("decoded") and data.get("paired"):
            current.pop(key,None)
    save(path,current)
    batch.deep["suspect"]=len(current)
    batch.deep["duplicates"]=sum(n for n in frames.values() if n>=3)
    batch.deep["sample_pct"]=round(100*batch.deep["decoded"]/batch.deep["attempts"],2) if batch.deep["attempts"] else None
    batch.deep["codecs"]=dict(Counter(d.get("codec","unknown") for d in details.values()))
