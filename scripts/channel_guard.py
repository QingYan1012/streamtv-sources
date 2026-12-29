"""Shared playlist checks. Only fingerprints and categories survive a release."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import re
import unicodedata
from urllib.parse import unquote_plus, urlsplit

# An attribution on a real channel is not itself a reason to reject the route.
_CREDIT = re.compile(r"\s+[-|·]\s*(?:https?://)?github\.com/[\w.-]+(?:/[\w.-]+)?/?\s*$",re.I)
_SEPARATORS = re.compile(r"[\s\W_]+",re.UNICODE)
_TRANSLATE = str.maketrans("廣購訂閱閲請販賣網維護時間掃碼聯繫羣賞", "广购订阅阅请贩卖网维护时间扫码联系群赏")
_PROMO = re.compile(
    r"广告|推广码|扫码关注|关注公众号|添加微信|微信群|微信号|加群|qq群|售后qq|打赏长久|"
    r"订阅我就|免费订阅|请勿贩卖|官网地址|官网更新|^分享更新$|^公告栏?$|"
    r"维护时间20\d\d|频道添加教程|频道登录教程|添加频道教程|购买壮阳药|官方旗舰店|"
    r"加微咨询|防失联|永久地址|下载本软件|代理招募|扫码购买|欢迎订阅|联系客服")
_SHOP = re.compile(r"购物|电视导购|佰乐购|直播带货|^hsn$|^shoptv$|^shoplc$|"
                   r"^qvc(?:[123]?(?:mirror\d+|unitedstates|uk|italia|japan|de)?)$|"
                   r"^(?:(?:gem|lottehome|gongyounghome|hyundaihome|shinsegaetv|加拿大the|home|tv|the)?"
                   r"shopping(?:live|nt|network|channel|shop)?)$")
_TEST = re.compile(r"^(?:测试|测试频道|九屏测试|测试画面|信号测试|彩条测试|testcard|testpattern)\d{0,3}$")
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


def clean(name):
    return _CREDIT.sub("",name).strip() or name


@lru_cache(65536)
def reason(name):
    if not name:
        return ""
    label = _SEPARATORS.sub("",unicodedata.normalize("NFKC",name).translate(_TRANSLATE)).casefold()
    if _TEST.fullmatch(label):
        return "test"
    if _SHOP.search(label):
        return "shopping"
    if _PROMO.search(label):
        return "promo"
    return ""


@lru_cache(65536)
def explicit(name):
    return bool(_EXPLICIT.search(_SEPARATORS.sub("",unicodedata.normalize("NFKC",name)).casefold()))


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
        if kind!="adult":
            _retired.add(url)
        key=fingerprint(url)
        if kind!="adult" or key not in _memory:
            _memory[key]=kind
    return kind


def load(root):
    path=root/_PATH
    _memory.clear()
    _retired.clear()
    if path.is_file():
        _memory.update(json.loads(path.read_bytes()))


def save(root):
    path=root/_PATH
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(_memory,sort_keys=True,separators=(",",":"))+"\n",encoding="utf8")
    return dict(Counter(_memory.values()))


def media_ad(entry,budget,label,check):
    """Carry ad service-name evidence back from isolated probe workers."""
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
        if api._is_ad_str(e.resolved_url,True) or blocked(e.resolved_url):
            _memory[fingerprint(e.url)]="promo"
        if not api.is_ad_entry(e):
            keep.append(e)
    for e in entries:
        if blocked(e.url):
            stability.pop(api.v4_engine.url_stability_id(e.url),None)
    save(root)
    return [e for e in keep if not blocked(e.url)]


def blocked(url):
    return known(url) in ("promo","test","shopping")


def adult(name,url):
    return explicit(name) or catalog(name,url) or known(url)=="adult"


def begin(root,engine):
    load(root)
    # Bootstrap from the last official feed, including names removed upstream.
    previous=root/"live.m3u"
    if previous.is_file():
        for name,url,_ in records(previous.read_text(encoding="utf8",errors="replace"),engine):
            observe(name,url)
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
        kind=known(url)
        if kind:
            stability.pop(engine.url_stability_id(url),None)
            if kind=="adult":
                entry.is_adult=True
                entry._clean=False
            else:
                del entries[url]
    save(root)


def final_check(root,engine):
    """Do not release a pack containing a known blocked route after aliasing."""
    files=[root/"live.m3u",root/"adult.m3u",*(root/"playlists").rglob("*.m3u")]
    for path in files:
        if not path.is_file():
            continue
        restricted=path==root/"adult.m3u"
        for name,url,_ in records(path.read_text(encoding="utf8"),engine):
            if reason(name) or blocked(url) or (not restricted and adult(name,url)):
                raise ValueError(f"Blocked route in {path.name}: {fingerprint(url)[:12]}")
        txt=path.with_suffix(".txt")
        if txt.is_file():
            for line in txt.read_text(encoding="utf8").splitlines():
                name,_,url=line.partition(",")
                if not url.startswith(("http://","https://")):
                    continue
                if reason(name) or blocked(url) or (not restricted and adult(name,url)):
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
