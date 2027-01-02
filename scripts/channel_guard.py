"""Shared playlist checks. Only fingerprints and categories survive a release."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import os
import time
from html import unescape
import re
import unicodedata
from urllib.parse import unquote_plus, urlsplit

# An attribution on a real channel is not itself a reason to reject the route.
_CREDIT = re.compile(r"\s+[-|·]\s*(?:https?://)?github\.com/[\w.-]+(?:/[\w.-]+)?/?\s*$",re.I)
_SEPARATORS = re.compile(r"[\s\W_]+",re.UNICODE)
_TRANSLATE = str.maketrans("廣購訂閱閲請販賣網維護時間掃碼聯繫羣賞", "广购订阅阅请贩卖网维护时间扫码联系群赏")
_PROMO = re.compile(
    r"广告|扫码进群|扫码加微|扫描二维码|二维码推广|扫码领|博彩|真人赌场|体育投注|下注送彩金|包治百病|特效神药|招商加盟|直播源教程|推广码|扫码关注|关注公众号|添加微信|微信群|微信号|加群|qq群|售后qq|打赏长久|"
    r"订阅我就|免费订阅|请勿贩卖|官网地址|官网更新|^分享更新$|^公告栏?$|"
    r"维护时间20\d\d|频道添加教程|频道登录教程|添加频道教程|购买壮阳药|官方旗舰店|"
    r"加微咨询|防失联|永久地址|下载本软件|代理招募|扫码购买|欢迎订阅|联系客服")
_SHOP = re.compile(r"购物|电视导购|佰乐购|直播带货|^hsn$|^shoptv$|^shoplc$|"
                   r"^qvc(?:[123]?(?:mirror\d+|unitedstates|uk|italia|japan|de)?)$|"
                   r"^(?:(?:gem|lottehome|gongyounghome|hyundaihome|shinsegaetv|加拿大the|home|tv|the)?"
                   r"shopping(?:live|nt|network|channel|shop)?)$")
_TEST = re.compile(r"^(?:test|測試|測試頻道|测试|测试频道|九屏测试|测试画面|信号测试|彩条测试|testcard|testpattern)\d{0,3}$")
_EXPLICIT = re.compile(r"fc2ppv\d{5,}|^carib(?:pr)?\d{9}|天然むすめ|^heyzo\d{3,}|"
                       r"成人视频|成人影片|性激情|性交|强奸|強姦|淫乱|自慰|情趣用品|av女优|av女優|"
                       r"色情片|裸聊|一本道|pornhub|xvideos|sexcam|爆乳|巨乳|无码|無碼|麻豆传媒")
_CATALOG = re.compile(r"^(?:JD[A-Z]{0,4}|QD[A-Z]{0,4}|XK[A-Z]{0,3}|FSOG|GDCM|QQOG|IPX|IPZZ|"
                      r"FSDSS|CAWD|PRED|JUL|SSIS|SONE|STARS|TZ|PS|HPP)[-_. ]?\d{3,6}[._ -]",re.I)
_SIGNED = re.compile(r"(?i)[?&](?:token|auth_key|expires|signature|sign|wstime|wssecret|timestamp)=")
_VOLATILE = {"token","auth_key","expires","signature","sign","wstime","wssecret","timestamp"}
_PATH = "playlists/.channel-memory.json"
_memory = {}
_retired=set()



_REVIEW="playlists/.channel-review.json"
_review={}
_prior=set()
_initial=set()


def slot():
    return int(os.getenv("STREAMTV_SLOT") or time.time())//21600


def merge_review(items):
    until=slot()+2
    for key,why in items.items():
        if key not in _memory:
            _review[key]=[until,why]


def suspect(entry,budget,why):
    key=fingerprint(entry.url)
    merge_review({key:why})
    if hasattr(budget,"review_routes"):
        budget.review_routes[key]=why
    return True


def fault(status,data):
    if status in (401,403):
        return "access_denied"
    if status==451:
        return "region_or_legal"
    if status>=400:
        return "http"
    return "restricted_media" if data else "empty"


def inspect_response(entry,budget,url,data,api):
    # Never learn a shared segment host or an encryption key.
    if url and (api._is_ad_str(url,True) or blocked(url)):
        return suspect(entry,budget,"redirect")
    if url and (known(url)=="adult" or api.is_adult_url(url)) and not api.is_adult_entry(entry):
        return suspect(entry,budget,"restricted")
    if b"#EXT-X-KEY" in data and re.search(rb'KEYFORMAT="(?:com\.apple\.streamingkeydelivery|urn:uuid:|com\.microsoft\.playready)',data):
        return suspect(entry,budget,"drm")
    if not data.lstrip(b"\xef\xbb\xbf \t\r\n").startswith(b"#EXTM3U") or b"#EXTINF:" not in data or b"#EXT-X-BYTERANGE" in data:
        return False
    segments=re.findall(rb"(?m)^#EXTINF:([0-9.]+)[^\n]*\n(?:#[^\n]*\n)*([^#\r\n][^\r\n]*)",data)
    if len(segments)>=6:
        urls=[s.strip() for _,s in segments]
        if len(set(urls))<=2 and urls[:4]==urls[2:6]:
            return suspect(entry,budget,"loop")
    if segments and b"#EXT-X-ENDLIST" in data:
        try:
            seconds=sum(float(d) for d,_ in segments)
        except ValueError:
            return False
        if 0<seconds<=60:
            return suspect(entry,budget,"clip")
    return False


def audit(api,text):
    """Classify metadata before discovery discards unsuitable candidates."""
    rows={}
    if "#EXTINF" in text.upper():
        def channels():
            for chunk in api._EXTINF_NORM_RE.sub("#EXTINF:",text).split("#EXTINF:")[1:]:
                header,_,tail=chunk.partition("\n")
                raw,group=_extract_m3u_rest(tail,"")
                if raw and (c:=api._parse_m3u_pair(header.rstrip("\r"),group,raw)):
                    meta=api.v4_engine.split_extinf(header)[0]
                    yield c[1],(c[0],c[4],api._fast_attr(meta,meta.lower(),"group-title") or group)
        entries=channels()
    else:
        def plain():
            group=""
            for line in text.splitlines():
                name,_,tail=line.strip().partition(",")
                if tail.strip()=="#genre#":
                    group=name
                elif tail.strip().lower().startswith(("http://","https://")):
                    for raw in tail.split("#"):
                        if url:=api.normalize_stream_url(raw.strip()):
                            yield url,(name,group)
        entries=plain()
    for url,labels in entries:
        kind=next((reason(n) or "promo" for n in labels if n and api._is_ad_str(n)),"")
        if not kind and api._is_ad_str(url,True):
            kind="promo"
        if not kind and (any(explicit(n) or api.is_adult_url(n) for n in labels if n)
                         or api.is_adult_url(url) or catalog(labels[0],url)):
            kind="adult"
        key=fingerprint(url)
        if kind:
            remember(key,kind,url)
        rows[key]=_memory.get(key) or kind or rows.get(key,"")
    counts=Counter(rows.values())
    return dict(total=len(rows),blocked=sum(counts[k] for k in ("promo","shopping","test")),
                adult=counts["adult"])


def remember(key,kind,url):
    if kind!="adult":
        _retired.add(url)
    if (key in _prior or key in _review) and key not in _memory:
        merge_review({key:"conflict"})
    elif kind!="adult" or key not in _memory:
        _memory[key]=kind


def summary(feeds):
    return dict(sources=len(feeds),new=len(_memory.keys()-_initial),quarantine=len(_review),
                **{k:sum(row[k] for row in feeds.values()) for k in ("total","blocked","adult")})


def clean(name):
    return _CREDIT.sub("",name).strip() or name


@lru_cache(65536)
def reason(name):
    if not name:
        return ""
    label = _SEPARATORS.sub("",unicodedata.normalize("NFKC",unescape(name)).translate(_TRANSLATE)).casefold()
    if _TEST.fullmatch(label):
        return "test"
    if _SHOP.search(label):
        return "shopping"
    if _PROMO.search(label):
        return "promo"
    return ""


@lru_cache(65536)
def explicit(name):
    return bool(_EXPLICIT.search(_SEPARATORS.sub("",unicodedata.normalize("NFKC",unescape(name))).casefold()))


def catalog(name,url):
    # A code alone could be a station ID. Require a matching VOD path too.
    if not _CATALOG.match(name):
        return False
    u=urlsplit(url)
    return ((u.hostname=="t33.cdn2020.com" and u.path.startswith("/video/")) or
            (u.hostname in ("vip1.slbfsl.com","vip2.slbfsl.com") and re.match(r"^/20\d{6}/",u.path)))


def fingerprint(url):
    # Preserve stream selectors, path case, ports and query order. Do not
    # generalise signed URLs where the entire stream ID may be in the token.
    key=url.partition("#")[0]
    if "?" in key and _SIGNED.search(key):
        base,_,query=key.partition("?")
        fields=[kv for kv in query.split("&") if unquote_plus(kv.partition("=")[0]).lower() not in _VOLATILE]
        if fields or len(base.split("/"))>4:
            key=base+("?"+"&".join(fields) if fields else "")
    return sha256(key.encode()).hexdigest()


def known(url):
    return _memory.get(fingerprint(url),"") if _memory and url else ""


def observe(name,url):
    kind=reason(name)
    if not kind and (explicit(name) or catalog(name,url)):
        kind="adult"
    if kind:
        remember(fingerprint(url),kind,url)
    return kind


def load(root):
    path=root/_PATH
    _memory.clear()
    _prior.clear()
    _initial.clear()
    _review.clear()
    review=root/_REVIEW
    if review.is_file():
        now=slot()
        _review.update({k:v for k,v in json.loads(review.read_bytes()).items() if v[0]>now})
    _retired.clear()
    if path.is_file():
        _memory.update(json.loads(path.read_bytes()))
    _initial.update(_memory)


def save(root):
    path=root/_PATH
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(_memory,sort_keys=True,separators=(",",":"))+"\n",encoding="utf8")
    (root/_REVIEW).write_text(json.dumps(_review,sort_keys=True)+"\n",encoding="utf8")
    return dict(Counter(_memory.values()))


def media_ad(entry,budget,label,check):
    """Carry ad service-name evidence back from isolated probe workers."""
    if label and not check(label):
        import v4_engine as engine
        for identity in (engine.extract_cctv_id,engine.extract_sat_province):
            a,b=identity(entry.name),identity(label)
            if a and b and a!=b:
                return suspect(entry,budget,"identity")
        if explicit(label):
            return suspect(entry,budget,"restricted")
    if not label or not check(label):
        return False
    key=fingerprint(entry.url)
    _memory[key]="promo"
    if budget is not None and hasattr(budget,"blocked_routes"):
        budget.blocked_routes.add(key)
    return True


def merge_evidence(keys):
    for key in keys:
        _memory[key]="promo"


def verified(entries,root,stability,api):
    keep=[]
    for e in entries:
        if api._is_ad_str(e.resolved_url,True) or known(e.resolved_url) in ("promo","shopping","test"):
            _memory[fingerprint(e.url)]="promo"
        if not api.is_ad_entry(e):
            keep.append(e)
    for e in entries:
        if blocked(e.url):
            stability.pop(api.v4_engine.url_stability_id(e.url),None)
    save(root)
    return [e for e in keep if not blocked(e.url)]


def blocked(url):
    return known(url) in ("promo","test","shopping") or bool(url and _review and fingerprint(url) in _review)


def adult(name,url):
    return explicit(name) or catalog(name,url) or known(url)=="adult"


def begin(root,engine):
    load(root)
    # Bootstrap from the last official feed, including names removed upstream.
    previous=root/"live.m3u"
    if previous.is_file():
        for name,url,_ in records(previous.read_text(encoding="utf8",errors="replace"),engine):
            observe(name,url)
            if not known(url):
                _prior.add(fingerprint(url))
            if blocked(url):
                _retired.add(url)


def learn_entry(e):
    observe(e.name,e.url)
    e.name=clean(e.name)
    e.tvg_name=clean(e.tvg_name) if e.tvg_name else e.name
    return e


def prune(root,entries,stability,engine):
    # Resolve conflicts after all sources have been merged, regardless of order.
    for url in _retired:
        stability.pop(engine.url_stability_id(url),None)
    _retired.clear()
    for url in list(entries):
        entry=entries[url]
        kind="review" if blocked(url) else known(url)
        if kind:
            stability.pop(engine.url_stability_id(url),None)
            if kind=="adult":
                entry.is_adult=True
                entry._clean=False
            else:
                del entries[url]
    save(root)


def _violation(name, url, restricted):
    return reason(name) or ("blocked" if blocked(url) else
                            "adult" if not restricted and adult(name,url) else "")


def after_aliases(root,entries):
    # Inspect both rendered labels before measuring contributions or generating derivatives.
    suspect_keys = set()
    for entry in entries:
        for name in (entry.name, entry.name.replace(",", " ")):
            why = _violation(name,entry.url,False)
            if why:
                key = fingerprint(entry.url)
                suspect_keys.add(key)
                if why != "blocked":
                    _memory[key] = why
                break
    if not suspect_keys:
        return entries
    keep = [e for e in entries if fingerprint(e.url) not in suspect_keys]
    if not keep or len(keep)<.9*len(entries):
        raise ValueError("Excessive post-alias quarantine")
    save(root)
    print("Alias quarantine", len(suspect_keys),sorted(k[:12] for k in suspect_keys)[:10],flush=True)
    return keep


def _packs(root):
    return [root/"live.m3u",root/"adult.m3u",*(root/"playlists").rglob("*.m3u")]


def repair(root,status,api,engine):
    """Collect evidence across aliases before changing either playlist format."""
    evidence = {}
    for path in _packs(root):
        restricted = path == root/"adult.m3u"
        if not path.is_file():
            continue
        def inspect(name,url):
            why = _violation(name,url,restricted)
            if why:
                key = fingerprint(url)
                if key not in evidence or why not in ("adult","blocked"):
                    evidence[key] = (why,path.relative_to(root).as_posix())
        for name,url,_ in records(path.read_text(encoding="utf8"),engine):
            inspect(name,url)
        txt = path.with_suffix(".txt")
        if txt.exists():
            for line in txt.read_text(encoding="utf8").splitlines():
                name,_,url = line.partition(",")
                if url.startswith(("http://","https://")):
                    inspect(name,url)
    if not evidence:
        return
    for key,(why,source) in evidence.items():
        if why != "blocked":
            _memory[key] = why
    status["filter_memory"] = save(root)
    status["quarantine"] = dict(count=len(evidence), reasons=dict(Counter(x[0] for x in evidence.values())),
        examples=[dict(pack=source,reason=why,id=k[:12]) for k,(why,source) in list(evidence.items())[:20]])
    print("Final quarantine",json.dumps(status["quarantine"]),flush=True)
    for path in _packs(root):
        if not path.is_file():
            continue
        restricted = path == root/"adult.m3u"
        def reject(url):
            issue = evidence.get(fingerprint(url))
            return issue and (not restricted or issue[0]!="adult")
        text = path.read_text(encoding="utf8")
        blocks = list(records(text,engine))
        kept = [(n,u,c) for n,u,c in blocks if not reject(u)]
        if len(kept)!=len(blocks):
            if len(blocks)!=text.count("#EXTINF:"):
                raise ValueError("Malformed pack during quarantine: "+path.name)
            if path==root/"live.m3u" and (not kept or len(kept)<.9*len(blocks)):
                raise ValueError("Excessive main playlist quarantine")
            api.atomic_write_text(path,text.partition("#EXTINF:")[0]+"".join("#EXTINF:"+c for _,_,c in kept))
            channels = len({api._channel_profile(n)[0] for n,_,_ in kept})
            if path.parent==root:
                info = status.setdefault("adult",{}) if restricted else status
                info.update(published_streams=len(kept),unique_channels=channels)
                if not restricted:
                    summary=status.get("performance",{}).get("contributions",{})
                    summary.update(published=len(kept))
                    summary.get("quality",{}).update(lines=len(kept))
            else:
                cats=status.setdefault("categories",{})
                if path.parent.name=="provinces":
                    cats=cats.setdefault("provinces",{})
                cats.setdefault(path.stem,{}).update(streams=len(kept),channels=channels)
        txt = path.with_suffix(".txt")
        if txt.exists():
            lines = txt.read_text(encoding="utf8").splitlines()
            clean_lines = [line for line in lines if not reject(line.partition(",")[2].strip())]
            if len(clean_lines)!=len(lines):
                api.atomic_write_text(txt,"\n".join(clean_lines)+"\n")


def finish(root,status,api,engine):
    try:
        final_check(root,engine)
    except ValueError as exc:
        if not str(exc).startswith("Blocked route in "):
            raise
        repair(root,status,api,engine)
        final_check(root,engine)


def final_check(root,engine):
    """Do not release a pack containing a known blocked route after aliasing."""
    files=_packs(root)
    for path in files:
        if not path.is_file():
            continue
        restricted=path==root/"adult.m3u"
        for name,url,_ in records(path.read_text(encoding="utf8"),engine):
            if _violation(name,url,restricted):
                raise ValueError(f"Blocked route in {path.name}: {fingerprint(url)[:12]}")
        txt=path.with_suffix(".txt")
        if txt.is_file():
            for line in txt.read_text(encoding="utf8").splitlines():
                name,_,url=line.partition(",")
                if not url.startswith(("http://","https://")):
                    continue
                if _violation(name,url,restricted):
                    raise ValueError(f"Blocked route in {txt.name}: {fingerprint(url)[:12]}")


def records(text,engine):
    for chunk in text.split("#EXTINF:")[1:]:
        header,_,tail=chunk.partition("\n")
        name=engine.split_extinf(header)[1].strip()
        url=next((x.strip() for x in tail.splitlines() if x.startswith(("http://","https://"))),"")
        if url:
            yield name,url,chunk


def clean_retained(root,status,keys,api,engine):
    """Sanitise old regional packs even when their original node is paused."""
    load(root)
    removed=0
    for key in keys:
        stem=root/"playlists"/key
        m3u=stem.with_suffix(".m3u")
        if not m3u.exists():
            continue
        text=m3u.read_text(encoding="utf8")
        blocks=[]
        dropped=set()
        renamed={}
        channels=set()
        for name,url,chunk in records(text,engine):
            if reason(name) or blocked(url) or adult(name,url) or api.is_adult_url(name) or api._is_ad_str(name):
                dropped.add(url)
                continue
            label=clean(name)
            if label!=name:
                renamed[name]=label
                head,_,body=chunk.partition("\n")
                chunk=head.replace(name,label)+"\n"+body
            channels.add(api.normalize_name(label))
            blocks.append("#EXTINF:"+chunk)
        if not dropped and not renamed:
            continue
        api.atomic_write_text(m3u,text.partition("#EXTINF:")[0]+"".join(blocks))
        txt=stem.with_suffix(".txt")
        if txt.exists():
            lines=[]
            for line in txt.read_text(encoding="utf8").splitlines():
                n,sep,u=line.partition(",")
                if u.strip() not in dropped:
                    lines.append(renamed.get(n,n)+sep+u)
            api.atomic_write_text(txt,"\n".join(lines)+"\n")
        status["categories"].setdefault(key,{}).update(streams=len(blocks),channels=len(channels))
        removed+=len(dropped)
    status["filter_memory"]=save(root)
    status["regional_removed"]=removed


def _extract_m3u_rest(rest: str, extgrp: str) -> tuple[str, str]:
    for ln in ([u_fast] if ("#" not in rest and "\n" not in (u_fast := rest.strip()) and u_fast) else (r.strip() for r in rest.splitlines() if r.strip())):
        if ln.startswith(("http://", "https://", "HTTP://", "HTTPS://")): return ln, extgrp
        extgrp = ln[8:].strip() if (ln[0] == "#" and ln[:8].upper() == "#EXTGRP:") else extgrp
    return "", extgrp
