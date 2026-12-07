#!/usr/bin/env python3
"""High-throughput async IPTV & EPG XMLTV aggregator, 2-hop segment prober, deduplicator & packager."""

from __future__ import annotations

import argparse, asyncio, bisect, collections, concurrent.futures, datetime as dt, functools
import ipaddress, json, multiprocessing as mp, os, re, socket, ssl, time, urllib.error, urllib.parse, urllib.request, zlib
from dataclasses import make_dataclass
from pathlib import Path
try:
    import resource as _res
    if (_rl := _res.getrlimit(_res.RLIMIT_NOFILE))[0] < min(_rl[1], 65536):
        _res.setrlimit(_res.RLIMIT_NOFILE, (min(_rl[1], 65536), _rl[1]))
except Exception:  # noqa: BLE001
    pass
USER_AGENT, TS_PACKET_SIZE, TS_SYNC_BYTE, TS_NULL_PID = "StreamTV-Aggregator/2.0", 188, 0x47, 0x1FFF
DEFAULT_EPG_URL = "https://epg.51zmt.top:8000/e.xml.gz,https://live.fanmingming.cn/e.xml,https://epg.112114.xyz/pp.xml.gz"
DISCOVERY_MARKER, INDEX_DISCOVERY_MARKER, EPG_DISCOVERY_MARKER = "# --- Auto-discovered GitHub IPTV sources ---", "# --- Auto-discovered public index pages ---", "# --- Auto-discovered public EPG XMLTV sources ---"
_UNIFIED_LOGO_BASE, _UNIFIED_LOGO_INDEX = "https://cdn.jsdelivr.net/gh/fanmingming/live@main/tv", {}
GROUP_ORDER = {"央视频道": 0, "卫视频道": 1, "4K/超高清": 2, "影视剧场": 3, "体育赛事": 4, "少儿动画": 5, "新闻财经": 6, "音乐综艺": 7, "港澳台频道": 8, "地方频道": 9, "国际频道": 10, "其他频道": 11}
CURATED_GITHUB_REPOS = ("best-fan/iptv-sources", "zilong7728/Collect-IPTV", "Hawaiine/Oasisic-IPTV", "yifoo/autoiptv", "yuanzl77/IPTV", "suxuang/myIPTV", "vbskycn/iptv", "fanmingming/live", "Guovin/iptv-api", "joevess/IPTV", "ssili126/tv", "YanG-1989/m3u", "BurningC4/Chinese-IPTV", "YueChan/Live", "Meroser/IPTV", "Kimentanm/aptv", "CCSH/IPTV", "lqtv/lqtv.github.io", "akiralereal/iptv", "2010dainifei/IPTV", "walke2019/MYIPTV", "lzp1314/hd-iptv", "zwc456baby/iptv_alive", "suijiafeng/iptv-aggregator", "peterHchina/iptv", "nut7nan/my-tv-sources", "Alan08Xb/IPTV-sources", "luanmuc/tv-live", "iptv-org/iptv", "Free-TV/IPTV", "iptv-org/epg", "erwcc/epg")
DISCOVERY_QUERIES = ("iptv 直播源 in:name,description,readme", "iptv m3u in:name,description,readme", "iptv m3u cn in:name,description", "cctv 4k iptv m3u in:name,description,readme", "iptv-api in:name,description", "iptv ipv4 ipv6 m3u txt in:name,description", "tvbox live m3u in:name,description,readme", "影视仓 直播源 in:name,description,readme", "m3u8 live tv streams in:name,description", "free tv iptv m3u in:name,description", "japan korea iptv m3u in:name,description,readme", "jp iptv m3u8 in:name,description,readme", "kr iptv m3u8 in:name,description,readme", "iptv-org in:name,description", "epg xmltv in:name,description,readme", "epg 节目单 xml in:name,description,readme")
WEB_SEARCH_QUERIES = ("iptv m3u8 直播源", "EXTM3U CCTV m3u", "iptv playlist m3u github gitlab", "tvbox live.txt 直播源", "free iptv m3u8 streams", "日本 テレビ m3u8 iptv", "한국 TV m3u8 iptv", "xmltv epg.xml.gz 节目单", "x-tvg-url epg xml iptv")
FORGE_SEARCH_TERMS, GITHUB_TOPICS = ("iptv", "m3u", "m3u8", "tvbox", "xmltv", "epg"), ("iptv", "m3u", "m3u8", "iptv-channels", "iptv-playlist", "iptv-m3u", "live-tv", "tvbox", "xmltv", "epg")
ChannelEntry = make_dataclass("ChannelEntry", ["name", "url", "group", ("tvg_id", str, ""), ("tvg_name", str, ""), ("tvg_logo", str, ""), ("latency_ms", int | None, None), ("is_adult", bool, False), ("source_url", str, ""), ("source_urls", set[str] | None, None), ("resolved_url", str, ""), ("bitrate_kbps", int, 0), ("height", int, 0), ("fps", int, 0), ("resolution", str, "")], slots=True)
_CTRL_RE, _MULTI_SLASH_RE, _EXTINF_NORM_RE = re.compile(r"[\x00-\x20\x7f]"), re.compile(r"/{2,}"), re.compile(r"(?i)#extinf:?")
_CCTV_LOGO_RE = re.compile(r"^cctv(\d+\+?)(?:综合|财经|综艺|中文国际|体育赛事|体育|电影|国防军事|军事农业|电视剧|纪录|科教|戏曲|社会与法|新闻|少儿|音乐|奥林匹克|农业农村)?(?:频道|台)?$")
_CCTV_ULTRA_RE = re.compile(r"^cctv[\s\-_]*(4k|8k)(?:\b|[\s\-_(（\[ultra超高清hd]*$)", re.I)
_TAG_STRIP_RE = re.compile(r"[\(\[（【]\s*(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080[pi]|720[pi]|576[pi]|480[pi]|360p|240p|hevc|h\.?26[45]|hdr|sdr|[56]0fps|\d{1,2}m|s|\d{3,4})\s*[\)\]）】]|\b(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080[pi]|720[pi]|576[pi]|480[pi]|360p|240p|hevc|h\.?26[45]|hdr|sdr|[56]0fps)\b|超高清|全高清|超蓝光|蓝光|超清|标清|高清|极清|原画|高码率|高码", re.I)
_BRACKET_ANY_RE, _NON_ALNUM_RE = re.compile(r"\[[^\]]*\]"), re.compile(r"[\s\-_.()\[\]]+")
_BITRATE_MBPS_RE, _BITRATE_KBPS_RE = re.compile(r"(?:^|[^0-9a-z])(\d{1,2}(?:\.\d+)?)\s*m(?:bps)?(?:[^0-9a-z]|$)"), re.compile(r"(?:^|[^0-9])([2-9]\d{3}|[1-5]\d{4})\s*k(?:bps)?(?:[^0-9a-z]|$)")
_FPS_RE, _URL_4K_RE, _URL_1080_RE = re.compile(r"(?:^|[^0-9])(50|60|100|120)\s*(?:fps|帧)"), re.compile(r"/4k|cctv4k|2160p"), re.compile(r"cctv\d+\+?hd|_hd\b|/1080p|8000|4500|/fhd")
_QUALITY_HINTS = ((re.compile(r"(?:^|[^a-z0-9])(?:8k|4320p|7680x4320)(?:[^a-z0-9]|$)"), None, 4320, "7680x4320", 36000), (re.compile(r"(?:^|[^a-z0-9])(?:4k|2160p|3840x2160|uhd)(?:[^a-z0-9]|$)|超高清"), _URL_4K_RE, 2160, "3840x2160", 18000), (re.compile(r"(?:^|[^a-z0-9])(?:1080[pi]|1920x1080|fhd|full ?hd|hevc|h\.?265|hdr)(?:[^a-z0-9]|$)|全高清|超蓝光|蓝光|原画|极清|高码"), _URL_1080_RE, 1080, "1920x1080", 4500), (re.compile(r"(?:^|[^a-z0-9])(?:720p|1280x720)(?:[^a-z0-9]|$)|高清|超清"), None, 720, "1280x720", 2200))
_AD_LIT_RE = re.compile(r"广告|购物|商城|直播带货|卖货|淘宝|拼多多|京东购物|微信号|微信群|公众号|qq群|加群|刷单|兼职|博彩|棋牌|新葡京|威尼斯人|太阳城|彩票|六合彩|私服|外挂|代练|招商|加盟|男科|妇科|防迷路|永久地址|最新地址|备用网址|试看频道|测试频道|温馨提示|频道公告|扫码|联系客服")
_AD_URL_RE = re.compile(r"taobao\.com|pinduoduo\.com|jd\.com/ad|guanggao|/ad/|/ads/|promo|banner")
_ADULT_CN_RE = re.compile(r"成人|福利|伦理|午夜|情色|十八禁|里番|无码|無碼|有码|有碼|三级|色情|小屁孩|🈲|二本道|三本道|一本道|松视|潘多拉欧美|粉红台|惊艳台|玩美台|18岁|18歲|包皮|屁股|高潮|自慰|性爱|性愛|做爱|做愛|口交|肛交|巨乳|大奶|内射|內射|潮吹|熟女|乱伦|亂倫|调教|調教|女优|女優|麻豆|糖心|抖阴|抖陰|作弊秘书|作弊秘書|白妻|娇小青少年|嬌小青少年|乱搞")
_ADULT_ASCII_RE = re.compile(r"adultiptv|redtraffic|mycamtv|chaturbate|stripchat|bongacams|onlyfans|pornhub|xvideos|redtube|brazzers|playboy|penthouse|fluxuslust|ddyunbo|18\+|\b(?:xxx|porn|nsfw|adult|hentai|erotic|jav|milf|sex|cam4|creampie|creampied|blowjob|handjob|threesome|cuckold|interracial|bigtits|bigdick|bigass|fetish|bdsm|pornstar|uncensored|ph[0-9a-f]{10,})\b")
_GROUP_RULES = ((re.compile(r"cctv|cgtn|央视"), "央视频道"), (re.compile(r"(?:^|[^a-z0-9])(?:4k|8k|uhd)(?:[^a-z0-9]|$)|超高清"), "4K/超高清"), (re.compile(r"卫视"), "卫视频道"), (re.compile(r"翡翠|明珠|凤凰|香港|澳门|台湾|东森|中天|纬来|民视|台视|中视|华视|三立|年代|八大|爱尔达|无线|tvb|viutv|rthk|tvbs|hoy"), "港澳台频道"), (re.compile(r"少儿|卡通|动漫|动画|金鹰|卡酷|炫动|优漫|嘉佳|哈哈"), "少儿动画"), (re.compile(r"体育|足球|篮球|高尔夫|网球|台球|电竞|赛事"), "体育赛事"), (re.compile(r"影院|剧场|电影|戏曲|梨园|动作|喜剧|经典|家庭影"), "影视剧场"), (re.compile(r"新闻|财经|资讯|纪实|探索|科教|法治|军事|国防"), "新闻财经"), (re.compile(r"音乐|综艺|娱乐|相声|歌舞|生活|美食|旅游"), "音乐综艺"), (re.compile(r"\b(?:bbc|cnn|nhk|kbs|sbs|mbc|arirang|dw|france|jazeera|bloomberg|cna|discovery|natgeo|fox|hbo)\b"), "国际频道"), (re.compile(r"北京|上海|天津|重庆|广东|广州|深圳|珠江|江苏|南京|浙江|杭州|山东|青岛|四川|成都|湖北|武汉|湖南|长沙|河南|郑州|河北|辽宁|沈阳|吉林|黑龙江|陕西|西安|福建|厦门|江西|安徽|合肥|云南|贵州|广西|海南|山西|甘肃|青海|宁夏|新疆|西藏|内蒙"), "地方频道"))
_JA_RE, _KO_RE = re.compile(r"[\u3040-\u30ff]|\b(?:jp|jpn|japan|nhk|fuji|asahi|tv tokyo)\b"), re.compile(r"[\uac00-\ud7af]|\b(?:kr|kor|korea|kbs|sbs|mbc|jtbc|tvn|arirang)\b|韩国")
_ZH_CHAR_RE, _EN_NAME_RE = re.compile(r"[\u4e00-\u9fff]"), re.compile(r"\b(?:bbc|cnn|cnbc|bloomberg|fox|hbo|espn|discovery|natgeo|english)\b")
_EN_GROUP_RE = re.compile(r"^(?:us|uk|gb|ca|au|nz|ie|sg)(?:_|$)|^(?:news|entertainment|movies|series|sports|music|kids|documentary|comedy|education|lifestyle|business|science|culture|religious|shop|auto|travel|cooking|outdoor|weather|legislative|classic|family|animation)(?:;|$)")
_CN_FRIENDLY_HINTS, _IPV4_HOST_RE = ("mursor", "ottiptv", "miguvideo", "myalicdn", "jdshipin", "jsdelivr", "chinamobile", "cctv", "cztv"), re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}$")
_VOLATILE_QUERY_KEYS = frozenset({"tm", "t", "timestamp", "wstime", "txtime", "expires", "_t"})
_GBK_CODES, _GBK_LETTERS = (0xB0A1, 0xB0C5, 0xB2C1, 0xB4EE, 0xB6EA, 0xB7A2, 0xB8C1, 0xB9FE, 0xBBF7, 0xBFA6, 0xC0AC, 0xC2E8, 0xC4C3, 0xC5B6, 0xC5BE, 0xC6DA, 0xC8BB, 0xC8F6, 0xCBFA, 0xCDDA, 0xCEF4, 0xD1B9, 0xD4D1), "abcdefghjklmnopqrstwxyz"
_CGNAT_NET, _BENCH_NET = ipaddress.ip_network("100.64.0.0/10"), ipaddress.ip_network("198.18.0.0/15")
_STREAM_BW_RE, _STREAM_RES_RE = re.compile(r"(?:AVERAGE-BANDWIDTH|BANDWIDTH)=(\d+)", re.I), re.compile(r"RESOLUTION=(\d+)x(\d+)", re.I)
_STREAM_FPS_RE, _EXTINF_DUR_RE, _STATS_BLOCK_RE = re.compile(r"FRAME-RATE=([\d.]+)", re.I), re.compile(r"#EXTINF:\s*([\d.]+)", re.I), re.compile(r"<!-- STATS_START -->.*?<!-- STATS_END -->", re.DOTALL)
_EPG_CH_RE, _EPG_DISP_RE, _EPG_PROG_RE, _EPG_ATTR_RE = re.compile(r'<channel\s+[^>]*?id=["\']([^"\']+)["\'][^>]*>.*?</channel>', re.S), re.compile(r"<display-name[^>]*>(.*?)</display-name>", re.S), re.compile(r"<programme\s+([^>]+)>.*?</programme>", re.S), re.compile(r'(\b(?:channel|start|stop))\s*=\s*["\']([^"\']+)["\']')

def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    (tmp := path.with_name(f".{path.name}.{os.getpid()}.tmp")).write_bytes(data)
    os.replace(tmp, path)
def atomic_write_text(path: Path, content: str) -> None:
    atomic_write_bytes(path, content.encode("utf-8"))
@functools.lru_cache(maxsize=16384)
def is_public_ip(ip_str: str) -> bool:
    try:
        addr = ipaddress.ip_address(ip_str.strip("[]").split("%", 1)[0])
        addr = addr.ipv4_mapped if isinstance(addr, ipaddress.IPv6Address) and addr.ipv4_mapped is not None else addr
        return not (addr.is_private or addr.is_loopback or addr.is_link_local or addr.is_multicast or addr.is_reserved or addr.is_unspecified or (isinstance(addr, ipaddress.IPv4Address) and (addr in _CGNAT_NET or addr in _BENCH_NET)))
    except ValueError:
        return False
@functools.lru_cache(maxsize=65536)
def infer_hint_quality(name: str, raw_url: str) -> tuple[int, int, int, str]:
    tl_low, url_low = f"{name} {raw_url.split('$', 1)[1] if '$' in raw_url else ''}".lower(), raw_url.lower()
    hay_low, fps = f"{tl_low} {url_low}", (int(m_fps.group(1)) if (m_fps := _FPS_RE.search(f"{tl_low} {url_low}")) else 0)
    height, res, kbps = next(((h, r, kb) for nr, ur, h, r, kb in _QUALITY_HINTS if nr.search(tl_low) or (ur and ur.search(url_low))), (0, "", 0))
    m_m = _BITRATE_MBPS_RE.search(tl_low)
    kbps = max(kbps, pk) if (m_m and 1000 <= (pk := int(float(m_m.group(1)) * 1000)) <= 100000) else (max(kbps, int(m_k.group(1))) if (m_k := _BITRATE_KBPS_RE.search(hay_low)) else kbps)
    kbps = max(kbps, 6000) if fps >= 50 else kbps
    return (kbps, 1080, fps, res or "1920x1080") if (kbps >= 3500 and height < 1080) else (kbps, height, fps, res)
def is_high_bitrate_entry(entry: ChannelEntry) -> bool:
    return entry.bitrate_kbps >= 2500 or entry.height >= 1080 or entry.fps >= 50
@functools.lru_cache(maxsize=65536)
def normalize_stream_url(raw_url: str) -> str:
    u = (bp.strip() if ("$" in (u0 := raw_url.strip()) and (bp := u0.split("$", 1)[0]).startswith(("http://", "https://", "HTTP://", "HTTPS://"))) else u0).split("#", 1)[0]
    if _CTRL_RE.search(u):
        return ""
    try:
        sp = urllib.parse.urlsplit(u)
        if (scheme := sp.scheme.lower()) not in ("http", "https") or not sp.hostname or sp.username or sp.password:
            return ""
        h_fmt = f"[{host}]" if ":" in (host := sp.hostname.lower()) else host
        netloc = f"{h_fmt}:{sp.port}" if sp.port and not ((scheme == "http" and sp.port == 80) or (scheme == "https" and sp.port == 443)) else h_fmt
        return urllib.parse.urlunsplit((scheme, netloc, _MULTI_SLASH_RE.sub("/", sp.path) or "/", sp.query, ""))
    except ValueError:
        return ""
def _safe_iri_to_uri(url: str) -> str:
    if not url or "," in url or "|" in url or not (norm := normalize_stream_url(url)):
        return ""
    sp = urllib.parse.urlsplit(norm)
    return "" if ((host := sp.hostname or "") in ("example.com", "www.example.com") or any(ord(c) > 127 for c in host)) else urllib.parse.urlunsplit((sp.scheme, sp.netloc, urllib.parse.quote(urllib.parse.unquote(sp.path), safe="/:@&+$,;-_.!~*'()"), urllib.parse.quote(urllib.parse.unquote(sp.query), safe="=:&?/+$,;-_.!~*'()"), ""))
def _resolved_dedup_key(url: str) -> str:
    if "?" not in (norm := normalize_stream_url(url) or url):
        return norm
    sp = urllib.parse.urlsplit(norm)
    return urllib.parse.urlunsplit((sp.scheme, sp.netloc, sp.path, urllib.parse.urlencode([(k, v) for k, v in urllib.parse.parse_qsl(sp.query, keep_blank_values=True) if k.lower() not in _VOLATILE_QUERY_KEYS]), ""))
@functools.lru_cache(maxsize=65536)
def is_invalid_or_private_stream(url: str) -> bool:
    if not (norm := normalize_stream_url(url)) or not (host := (urllib.parse.urlsplit(norm).hostname or "").strip(".")) or host == "localhost" or host.endswith((".local", ".localhost", ".internal", ".lan")):
        return True
    try:
        ipaddress.ip_address(host.split("%", 1)[0])
        return not is_public_ip(host)
    except ValueError:
        return False
def canonicalize_upstream_url(url: str) -> str:
    u = next(((tail if (tail := u0[len(p):]).startswith("http") else f"https://{tail.lstrip('/')}") for p in ("https://gh-proxy.com/", "https://gh-proxy.org/", "https://gh.bravetimes.cn/", "https://mirror.ghproxy.com/", "https://ghproxy.net/", "https://ghproxy.com/") if (u0 := url.strip()).startswith(p)), url.strip())
    for rx, rep in ((r"^https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/refs/heads/([^/]+)/(.+)$", r"https://raw.githubusercontent.com/\1/\2/\3/\4"), (r"^https?://github\.com/([^/]+)/([^/]+)/(?:blob|raw)/(?:refs/heads/)?([^/]+)/(.+)$", r"https://raw.githubusercontent.com/\1/\2/\3/\4"), (r"^https?://gitlab\.com/(.+?)/-/blob/([^/]+)/(.+)$", r"https://gitlab.com/\1/-/raw/\2/\3"), (r"^https?://codeberg\.org/([^/]+/[^/]+)/src/branch/([^/]+)/(.+)$", r"https://codeberg.org/\1/raw/branch/\2/\3")):
        u = re.sub(rx, rep, u)
    return f"https://raw.githubusercontent.com/{jsd[1]}/{jsd[2]}/{jsd[3]}/{jsd[4]}" if (jsd := re.match(r"^https?://(?:gcore|fastly|cdn)\.jsdelivr\.net/gh/([^/]+)/([^@]+)@([^/]+)/(.+)$", u)) else u
def dedupe_upstream_urls(urls: list[str]) -> list[str]:
    canon = list(dict.fromkeys(s for u in urls if u.strip() and (s := _safe_iri_to_uri(canonicalize_upstream_url(u)))))
    m3u_stems = {u.rsplit(".", 1)[0].lower() for u in canon if u.lower().endswith((".m3u", ".m3u8"))}
    return [u for u in canon if "/radio/" not in (low := u.lower()) and "radio" not in (fn := low.rsplit("/", 1)[-1]) and fn not in ("fm.m3u", "fm.txt") and not (low.endswith(".txt") and u.rsplit(".", 1)[0].lower() in m3u_stems)]
def dedupe_epg_urls(urls: list[str], *, own_repo: str = "") -> list[str]:
    own_low = own_repo.lower()
    canon = [s for u in urls for p in u.split(",") if p.strip() and (s := _safe_iri_to_uri(canonicalize_upstream_url(p))) and not is_invalid_or_private_stream(s) and (not own_low or own_low not in s.lower())]
    return [u for u in dict.fromkeys(canon) if not u.lower().split("?", 1)[0].endswith((".m3u", ".m3u8", ".txt", ".jar", ".apk", ".zip", ".png", ".jpg", ".json", ".html"))]
@functools.lru_cache(maxsize=65536)
def _hanzi_initial(ch: str) -> str:
    if "a" <= ch <= "z" or "A" <= ch <= "Z":
        return ch.lower()
    try:
        return (_GBK_LETTERS[bisect.bisect_right(_GBK_CODES, code) - 1] if len(b := ch.encode("gbk")) == 2 and 0xB0A1 <= (code := b[0] * 256 + b[1]) <= 0xD7F9 else ch) if "\u4e00" <= ch <= "\u9fff" else ""
    except UnicodeEncodeError:
        return ch
@functools.lru_cache(maxsize=32768)
def natural_pinyin_sort_key(name: str) -> tuple:
    cleaned = _BRACKET_ANY_RE.sub(" ", _TAG_STRIP_RE.sub(" ", name)).strip()
    return (tuple(t for p in re.split(r"([0-9]+)", cleaned) if p and (t := ((0, int(p)) if (p.isascii() and p.isdigit()) else (1, "".join(_hanzi_initial(c) for c in p))))[1] != ""), name.lower())
@functools.lru_cache(maxsize=32768)
def normalize_name(name: str) -> str:
    if "伴音" in (t := name.strip()) or "半音" in t or "支持" in t:
        return _NON_ALNUM_RE.sub("", t.lower())
    if m_u := _CCTV_ULTRA_RE.match(t):
        return f"cctv{m_u.group(1).lower()}"
    norm = _NON_ALNUM_RE.sub("", _BRACKET_ANY_RE.sub(" ", _TAG_STRIP_RE.sub(" ", t)).lower()) or t.lower()
    if norm in ("cctv4美洲", "cctv4中文国际美洲", "cctv4欧洲", "cctv4中文国际欧洲", "cctv4亚洲", "cctv4中文国际亚洲"):
        return "cctv4america" if "美洲" in norm else ("cctv4europe" if "欧洲" in norm else "cctv4asia")
    return f"cctv{m_c.group(1)}" if (m_c := _CCTV_LOGO_RE.match(norm)) else (norm[:-1] if norm.endswith("卫视台") else norm)
@functools.lru_cache(maxsize=32768)
def clean_channel_name(name: str) -> str:
    if (m_u := _CCTV_ULTRA_RE.match(t := name.strip())) and "伴音" not in t and "半音" not in t:
        return f"CCTV-{m_u.group(1).upper()}"
    cleaned = re.sub(r"[\s\-_]+$", "", re.sub(r"\s+", " ", _TAG_STRIP_RE.sub(" ", t))).strip()
    return f"CCTV-{m_n.group(1)}" if ("伴音" not in cleaned and "半音" not in cleaned and (m_n := _CCTV_LOGO_RE.match(_NON_ALNUM_RE.sub("", cleaned.lower())))) else (cleaned or t)
@functools.lru_cache(maxsize=65536)
def _is_ad_str(s: str, is_url: bool = False) -> bool:
    return bool((_AD_URL_RE if is_url else _AD_LIT_RE).search(s.lower()))
@functools.lru_cache(maxsize=65536)
def is_adult_url(s: str) -> bool:
    return bool(_ADULT_ASCII_RE.search(low := s.lower()) or (not low.isascii() and _ADULT_CN_RE.search(low)))
def is_ad_entry(entry: ChannelEntry) -> bool:
    return _is_ad_str(entry.name) or _is_ad_str(entry.group) or _is_ad_str(entry.url, True)
def is_adult_entry(entry: ChannelEntry) -> bool:
    return entry.is_adult or is_adult_url(entry.name) or is_adult_url(entry.group) or is_adult_url(entry.url)
@functools.lru_cache(maxsize=32768)
def infer_group(name: str, existing: str) -> str:
    low, ex = name.lower(), existing.strip()
    return next((grp for rx, grp in _GROUP_RULES if rx.search(low)), ex if (ex and "://" not in ex and len(ex) <= 32 and ex.lower() not in ("undefined", "general", "未分组")) else "其他频道")
@functools.lru_cache(maxsize=32768)
def _classify_lang_pair(name: str, group: str) -> str:
    if _JA_RE.search(low := f"{name} {group}".lower()) or _KO_RE.search(low):
        return "ja" if _JA_RE.search(low) else "ko"
    if _ZH_CHAR_RE.search(low) or (group in GROUP_ORDER and group != "国际频道") or group.startswith(("cn_", "tw_", "hk_")):
        return "zh"
    return "en" if (_EN_GROUP_RE.match(group.strip().lower()) or _EN_NAME_RE.search(low)) else "multi"
def classify_language(entry: ChannelEntry) -> str:
    return _classify_lang_pair(entry.name, entry.group)
def classify_cn_bucket(entry: ChannelEntry) -> str:
    return "cctv" if (entry.group == "央视频道" or any(k in entry.name.upper() for k in ("CCTV", "CGTN", "风云", "兵器", "怀旧剧场", "第一剧场", "世界地理", "文化精品"))) else ("local" if (entry.group in ("卫视频道", "地方频道") or "卫视" in entry.name) else "third")
@functools.lru_cache(maxsize=32768)
def unified_logo_for(name: str) -> str:
    if "伴音" in name or "半音" in name or "支持" in name:
        return ""
    if (norm := normalize_name(name)) in _UNIFIED_LOGO_INDEX:
        return _UNIFIED_LOGO_INDEX[norm]
    return f"{_UNIFIED_LOGO_BASE}/{norm.upper()}.png" if norm in ("cctv4k", "cctv8k") else (f"{_UNIFIED_LOGO_BASE}/CCTV{m.group(1)}.png" if (m := _CCTV_LOGO_RE.match(norm)) else (f"{_UNIFIED_LOGO_BASE}/CGTN.png" if norm.startswith("cgtn") else (f"{_UNIFIED_LOGO_BASE}/{urllib.parse.quote(norm)}.png" if ("卫视" in norm and len(norm) <= 8) else "")))
def _quality_tier(e: ChannelEntry) -> int:
    return 0 if (e.height >= 2160 or e.bitrate_kbps >= 12000) else (1 if (e.bitrate_kbps >= 5000 or (e.height >= 1080 and e.fps >= 50)) else (2 if (e.bitrate_kbps >= 2500 or e.height >= 1080) else (3 if (e.bitrate_kbps >= 1200 or e.height >= 720) else 4)))
@functools.lru_cache(maxsize=65536)
def _url_net_flags(url: str) -> tuple[int, int]:
    if (rest := url[p + 3:] if (p := url.find("://")) >= 0 else url).startswith("["):
        return 1, 1
    return 0, (0 if (_IPV4_HOST_RE.match(rest.split("/", 1)[0].split(":", 1)[0]) is not None or any(h in url.lower() for h in _CN_FRIENDLY_HINTS)) else 1)
def _route_priority_key(entry: ChannelEntry) -> tuple[int, int, int, int, int, int]:
    is_v6, cn_pen = _url_net_flags(entry.url)
    lat, tier = (entry.latency_ms if entry.latency_ms is not None else 999999), _quality_tier(entry)
    return (1 if lat > 2400 else 0, tier, 0 if tier == 0 else is_v6, cn_pen, -(entry.bitrate_kbps // 400), lat)
def _package_subset(entries: list[ChannelEntry], *, max_per_channel: int, group_order: dict[str, int]) -> tuple[list[ChannelEntry], int]:
    grouped: dict[str, list[ChannelEntry]] = collections.defaultdict(list)
    for e in entries:
        grouped[normalize_name(e.name)].append(e)
    buckets: list[tuple[tuple, list[ChannelEntry]]] = []
    for key, grp_entries in grouped.items():
        routes = sorted(grp_entries, key=_route_priority_key)
        unified = unified_logo_for(routes[0].name)
        best_logo = unified or next((r.tvg_logo for r in routes if r.tvg_logo and "gitee.com" not in r.tvg_logo.lower() and "imgur.com" not in r.tvg_logo.lower()), "")
        picked = routes[: (max(max_per_channel, 20) if (routes[0].group == "央视频道" or key.startswith("cctv")) else max_per_channel)]
        for r in picked:
            r.tvg_logo = best_logo if (best_logo and (unified or not r.tvg_logo or "imgur.com" in r.tvg_logo.lower() or "gitee.com" in r.tvg_logo.lower())) else ("" if (not best_logo and r.tvg_logo and "imgur.com" in r.tvg_logo.lower()) else r.tvg_logo)
            r.name, r.tvg_name = clean_channel_name(r.name), clean_channel_name(r.tvg_name or r.name)
        head = picked[0]
        buckets.append(((group_order.get(head.group, 99), head.group, int("伴音" in head.name or "半音" in head.name or "支持" in head.name), natural_pinyin_sort_key(normalize_name(head.name))), picked))
    return [r for _, picked in sorted(buckets, key=lambda item: item[0]) for r in picked], len(grouped)
def render_m3u(entries: list[ChannelEntry], sub_url: str, epg_url: str = DEFAULT_EPG_URL) -> str:
    hdr = f'#EXTM3U x-tvg-url="{epg_url}" url-tvg="{epg_url}"\n#EXT-X-SUB-URL="{sub_url}"'
    body = [f"#EXTINF:-1 {' '.join(x for x in (f'tvg-id=\"{e.tvg_id}\"' if e.tvg_id else '', f'tvg-name=\"{e.tvg_name}\"' if e.tvg_name else '', f'tvg-logo=\"{e.tvg_logo}\"' if e.tvg_logo else '', f'x-bitrate=\"{e.bitrate_kbps}kbps\"' if e.bitrate_kbps > 0 else '', f'x-resolution=\"{e.resolution}\"' if e.resolution else '', f'group-title=\"{e.group}\"') if x)},{e.name}\n{e.url}" for e in entries]
    return "\n".join([hdr, *body]) + "\n"
def render_txt(entries: list[ChannelEntry]) -> str:
    lines, cur_grp = [], None
    for e in entries:
        lines.extend((*(("",) if lines else ()), f"{e.group},#genre#")) if e.group != cur_grp else None
        cur_grp, _ = e.group, lines.append(f"{e.name},{e.url}")
    return "\n".join(lines) + "\n"
def write_categorized_playlists(root: Path, entries: list[ChannelEntry], *, repo: str, branch: str, epg_url: str = DEFAULT_EPG_URL) -> dict[str, dict[str, object]]:
    (out_dir := root / "playlists").mkdir(parents=True, exist_ok=True)
    buckets: dict[str, list[ChannelEntry]] = {k: [] for k in ("zh", "en", "ja", "ko", "multi", "cn", "cn_ipv4", "cn_hq", "cn_cctv", "cn_local", "cn_third")}
    for e in entries:
        buckets[lang := classify_language(e)].append(e)
        if lang == "zh" and not any(bh in e.url.lower() for bh in ("youtube.com", "youtu.be", "twitch.tv", "pluto.tv", "samsungtvplus")):
            buckets["cn"].append(e)
            buckets["cn_ipv4"].extend((e,) if "://[" not in e.url else ())
            buckets["cn_hq"].extend((e,) if is_high_bitrate_entry(e) else ())
            buckets[f"cn_{classify_cn_bucket(e)}"].append(e)
    stats: dict[str, dict[str, object]] = {}
    for k, subset in buckets.items():
        m3u_url = f"https://gcore.jsdelivr.net/gh/{repo}@{branch}/playlists/{k}.m3u"
        atomic_write_text(out_dir / f"{k}.m3u", render_m3u(subset, sub_url=m3u_url, epg_url=epg_url))
        atomic_write_text(out_dir / f"{k}.txt", render_txt(subset))
        stats[k] = {"streams": len(subset), "subscription_url": m3u_url}
    return stats
def _fast_attr(meta: str, low_meta: str, key_eq: str) -> str:
    return meta[start:end].strip() if (idx := low_meta.find(key_eq)) >= 0 and (end := meta.find('"', start := idx + len(key_eq))) >= start else ""
@functools.lru_cache(maxsize=65536)
def _parse_m3u_pair(inf_body: str, extgrp: str, url_line: str) -> tuple[str, str, str, str, str, str, int, int, int, str] | None:
    if not (norm_u := normalize_stream_url(url_line)):
        return None
    meta, _, tail = inf_body.partition(",")
    name, low_m = (tail.strip() or norm_u), (meta.lower() if '"' in meta else "")
    grp, (kbps, h, fps, res) = infer_group(name, (_fast_attr(meta, low_m, 'group-title="') if low_m else "") or extgrp), infer_hint_quality(name, url_line)
    if not low_m:
        return (name, norm_u, grp, "", name, "", kbps, h, fps, res)
    kbps = max(kbps, int(x_br[:-4])) if ((x_br := _fast_attr(meta, low_m, 'x-bitrate="')).lower().endswith("kbps") and x_br[:-4].isascii() and x_br[:-4].isdigit()) else kbps
    res, h = (x_res, max(h, int(hp)) if ((hp := x_res.lower().split("x", 1)[1]).isascii() and hp.isdigit()) else h) if "x" in (x_res := _fast_attr(meta, low_m, 'x-resolution="')) else (res, h)
    return (name, norm_u, grp, _fast_attr(meta, low_m, 'tvg-id="'), _fast_attr(meta, low_m, 'tvg-name="') or name, _fast_attr(meta, low_m, 'tvg-logo="'), kbps, h, fps, res)
def _extract_m3u_rest(rest: str, extgrp: str) -> tuple[str, str]:
    if "#" not in rest and "\n" not in (u_fast := rest.strip()):
        return u_fast, extgrp
    for raw in rest.splitlines():
        if (ln := raw.strip()):
            if ln[0] == "#" and ln[:8].upper() == "#EXTGRP:":
                extgrp = ln[8:].strip()
            elif ln.startswith(("http://", "https://", "HTTP://", "HTTPS://")):
                return ln, extgrp
    return "", extgrp
def parse_playlist(text: str) -> list[ChannelEntry]:
    t, entries = text.lstrip("\ufeff"), []
    if "#EXTINF:" in t or "#extinf" in t.lower():
        norm_txt, extgrp = (_EXTINF_NORM_RE.sub("#EXTINF:", t) if ("#extinf" in t or "#EXTINF " in t or "#EXTINF:" not in t) else t), ""
        for chunk in norm_txt.split("#EXTINF:")[1:]:
            if (nl := chunk.find("\n")) >= 0:
                url_ln, extgrp = _extract_m3u_rest(chunk[nl + 1:], extgrp)
                if url_ln and (core := _parse_m3u_pair(chunk[:nl].rstrip("\r"), extgrp, url_ln)):
                    entries.append(ChannelEntry(*core[:6], None, False, "", None, "", *core[6:]))
        return entries
    cur_grp = "其他频道"
    for raw in t.splitlines():
        if (line := raw.strip()) and line[0] != "#" and "," in line:
            left, _, right = line.partition(",")
            left, right = left.strip(), right.strip()
            if right == "#genre#":
                cur_grp = left or "其他频道"
            elif right.startswith(("http://", "https://", "HTTP://", "HTTPS://")):
                entries.extend(ChannelEntry(left, u, infer_group(left, cur_grp), "", left, "", None, False, "", None, "", *infer_hint_quality(left, c)) for c in right.split("#") if (u := normalize_stream_url(c)))
    return entries
def _merge_entry(by_url: dict[str, ChannelEntry], e: ChannelEntry) -> ChannelEntry | None:
    if is_invalid_or_private_stream(e.url) or is_ad_entry(e):
        return None
    if (ex := by_url.get(e.url)) is None:
        by_url[e.url] = e
        return e
    ex.source_urls = ({ex.source_url} if ex.source_url else set()) if ex.source_urls is None else ex.source_urls
    ex.source_urls.update((*(u for u in (e.source_url,) if u), *(e.source_urls or ())))
    ex.tvg_logo, ex.tvg_id, ex.resolution, ex.is_adult = ex.tvg_logo or e.tvg_logo, ex.tvg_id or e.tvg_id, ex.resolution or e.resolution, (ex.is_adult or e.is_adult)
    ex.bitrate_kbps, ex.height, ex.fps = max(ex.bitrate_kbps, e.bitrate_kbps), max(ex.height, e.height), max(ex.fps, e.fps)
    return ex
def ingest_playlist(text: str, by_url: dict[str, ChannelEntry], *, source_url: str = "", is_adult: bool = False, seen_chunks: dict[str, ChannelEntry | None] | None = None) -> int:
    t = text.lstrip("\ufeff")
    if seen_chunks is not None and "#EXTINF:" in t and "#EXTGRP:" not in t and "#extgrp:" not in t:
        raw_cnt = 0
        for chunk in t.split("#EXTINF:")[1:]:
            if chunk in seen_chunks:
                raw_cnt += 1
                if (ex := seen_chunks[chunk]) is not None:
                    if source_url and source_url != ex.source_url:
                        ex.source_urls = ({ex.source_url} if ex.source_url else set()) if ex.source_urls is None else ex.source_urls
                        ex.source_urls.add(source_url)
                    ex.is_adult = ex.is_adult or is_adult
            elif (nl := chunk.find("\n")) >= 0 and (url_ln := _extract_m3u_rest(chunk[nl + 1:], "")[0]) and (core := _parse_m3u_pair(chunk[:nl].rstrip("\r"), "", url_ln)):
                raw_cnt += 1
                seen_chunks[chunk] = _merge_entry(by_url, ChannelEntry(*core[:6], None, is_adult, source_url, None, "", *core[6:]))
        return raw_cnt
    parsed = parse_playlist(t)
    for e in parsed:
        e.source_url, e.is_adult = source_url, (e.is_adult or is_adult)
        _merge_entry(by_url, e)
    return len(parsed)
def has_non_null_ts_packet(data: bytes) -> bool:
    if (n := len(data)) < TS_PACKET_SIZE * 2 or (start := next((i for i in range(min(n - TS_PACKET_SIZE, TS_PACKET_SIZE * 3)) if data[i] == TS_SYNC_BYTE and data[i + TS_PACKET_SIZE] == TS_SYNC_BYTE), -1)) < 0:
        return False
    for idx in range(start, min(n - TS_PACKET_SIZE + 1, start + TS_PACKET_SIZE * 16), TS_PACKET_SIZE):
        if data[idx] != TS_SYNC_BYTE:
            return False
        if (((data[idx + 1] & 0x1F) << 8) | data[idx + 2]) != TS_NULL_PID:
            return True
    return False
def _ts_has_hevc(data: bytes) -> bool:
    return (idx := data.find(b"\x47")) >= 0 and any(data[off] == TS_SYNC_BYTE and (b"\x24\xe0" in (pkt := data[off : off + TS_PACKET_SIZE]) or b"\x24\xe1" in pkt) for off in range(idx, min(len(data) - TS_PACKET_SIZE + 1, idx + TS_PACKET_SIZE * 32), TS_PACKET_SIZE))
def _verify_media_payload(data: bytes, content_type: str) -> bool:
    if not data or len(data) < 564 or "html" in (low_ct := content_type.lower()) or "json" in low_ct or data.lstrip()[:32].lower().startswith((b"<!doctype", b"<html", b"{", b"[", b"<?xml")):
        return False
    return has_non_null_ts_packet(data) or data[:3] == b"FLV" or any(b in data[:64] for b in (b"ftyp", b"styp", b"moof", b"sidx")) or (len(data) >= 2048 and ((data[0] == 0xFF and (data[1] & 0xF0) == 0xF0) or any(k in low_ct for k in ("video/", "audio/", "mpegurl", "octet-stream"))))
@functools.lru_cache(maxsize=2048)
def _inspect_media_chunk(data: bytes, content_type: str) -> tuple[bool, bool]:
    return (ok := _verify_media_payload(data, content_type)), (ok and _ts_has_hevc(data))
@functools.lru_cache(maxsize=4096)
def _parse_hls_raw(m3u8_text: str) -> tuple[str | None, float, int, int, int, str]:
    if any(k in (up_all := (text := m3u8_text.lstrip("\ufeff")).upper()) for k in ("METHOD=SAMPLE-AES", "COM.WIDEVINE", "STREAMINGKEYDELIVERY")):
        return None, 0.0, 0, 0, 0, ""
    variants, segs, p_inf, p_dur, tot_dur = [], [], None, 0.0, 0.0
    for raw in text.splitlines():
        if not (line := raw.strip()):
            continue
        if (up := line.upper()).startswith("#EXT-X-STREAM-INF:"):
            p_inf = line
        elif up.startswith("#EXTINF:"):
            p_dur = float(m_d.group(1)) if (m_d := _EXTINF_DUR_RE.match(line)) else 0.0
        elif line[0] != "#":
            if ":" in line.split("/", 1)[0] and not line.lower().startswith(("http://", "https://")):
                p_inf = None
            elif p_inf is not None:
                bws, (w, h) = [int(x) for x in _STREAM_BW_RE.findall(p_inf)], ((int(m_r[1]), int(m_r[2])) if (m_r := _STREAM_RES_RE.search(p_inf)) else (0, 0))
                variants.append((h, (max(bws) // 1000) if bws else 0, int(round(float(m_f[1]))) if (m_f := _STREAM_FPS_RE.search(p_inf)) else 0, f"{w}x{h}" if w and h else "", line))
                p_inf = None
            else:
                segs.append((line, p_dur))
                tot_dur, p_dur = tot_dur + p_dur, 0.0
    if variants:
        h, kb, fp, rs, u = max(variants, key=lambda v: (v[0], v[1], v[2]))
        return u, 0.0, kb, h, fp, rs
    return (*(segs[-2] if len(segs) >= 2 else segs[0]), 0, 0, 0, "") if (segs and not ("#EXT-X-ENDLIST" in up_all and len(segs) <= 3 and 0.0 < tot_dur < 25.0)) else (None, 0.0, 0, 0, 0, "")
def _safe_urljoin(base: str, rel: str) -> str:
    try:
        return urllib.parse.urljoin(base, rel)
    except ValueError:
        return ""
def _select_best_hls_target(m3u8_text: str, base_url: str) -> tuple[str | None, float, int, int, int, str]:
    rel, dur, kb, h, fp, rs = _parse_hls_raw(m3u8_text)
    return (res_u, dur, kb, h, fp, rs) if (rel and (res_u := _safe_urljoin(base_url, rel)).startswith(("http://", "https://"))) else (None, 0.0, 0, 0, 0, "")
def _parse_total_segment_bytes(hdrs: dict[str, str]) -> int:
    return int(tail) if ((cr := hdrs.get("content-range", "")) and (tail := cr.rsplit("/", 1)[-1].strip()).isascii() and tail.isdigit()) else (int(cl) if ((cl := hdrs.get("content-length", "").strip()).isascii() and cl.isdigit()) else 0)
def _decompress_body(raw: bytes, encoding: str, max_bytes: int) -> bytes:
    enc = encoding.lower().strip()
    for wb in (((31,) if enc != "deflate" else (15, -15)) if (enc in ("gzip", "x-gzip", "deflate") or (not enc and raw[:2] == b"\x1f\x8b")) else ()):
        try:
            return zlib.decompressobj(wb).decompress(raw, max_bytes)
        except zlib.error:
            continue
    return raw[:max_bytes]
@functools.lru_cache(maxsize=65536)
def _prep_http_url(url: str) -> tuple[str, tuple[str, str, int], str, bytes, bytes] | None:
    if not (safe := _safe_iri_to_uri(url)) or is_invalid_or_private_stream(safe):
        return None
    sp = urllib.parse.urlsplit(safe)
    scheme, host, netloc = sp.scheme, (sp.hostname or "").lower(), sp.netloc.lower()
    port, target = (sp.port or (443 if scheme == "https" else 80)), f"{sp.path or '/'}{f'?{sp.query}' if sp.query else ''}"
    host_h = f"{f'[{host}]' if ':' in host else host}:{port}" if ((scheme == "http" and port != 80) or (scheme == "https" and port != 443)) else (f"[{host}]" if ":" in host else host)
    base = f"GET {target} HTTP/1.1\r\nHost: {host_h}\r\nUser-Agent: {USER_AGENT}\r\nAccept: */*\r\nAccept-Encoding: gzip, deflate\r\nConnection: keep-alive\r\n"
    return safe, (scheme, host, port), netloc, (base + "\r\n").encode("latin-1"), base.encode("latin-1")

class AsyncHttpPool:
    def __init__(self, *, max_per_host: int = 32, max_idle_total: int = 384, verify_ssl: bool = False) -> None:
        self._idle: collections.OrderedDict[tuple[str, str, int], list[tuple[asyncio.StreamReader, asyncio.StreamWriter, float]]] = collections.OrderedDict()
        self._idle_n, self._dns_ex = 0, concurrent.futures.ThreadPoolExecutor(max_workers=64)
        self._sems, self._dns, self._dns_locks, self._stats, self._inflight = {}, {}, {}, {}, {}
        self._max_per_host, self._max_idle_total = max_per_host, max_idle_total
        ctx = ssl.create_default_context()
        if not verify_ssl:
            ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
        self._ssl = ctx
    def is_dead_host(self, netloc: str) -> bool:
        return bool((st := self._stats.get(netloc)) and st[0] == 0 and st[1] >= 10)
    async def _resolve(self, host: str, port: int) -> str:
        clean = host.strip("[]")
        try:
            ipaddress.ip_address(clean.split("%", 1)[0])
            if not is_public_ip(clean):
                raise PermissionError(f"blocked private IP: {clean}")
            return clean
        except ValueError:
            pass
        if clean not in self._dns:
            async with self._dns_locks.setdefault(clean, asyncio.Lock()):
                if clean not in self._dns:
                    try:
                        async with asyncio.timeout(2.0):
                            infos = await asyncio.get_running_loop().run_in_executor(self._dns_ex, socket.getaddrinfo, clean, port, 0, socket.SOCK_STREAM)
                    except Exception:  # noqa: BLE001
                        infos = []
                    self._dns[clean] = ips = [sa[0] for *_, sa in infos if is_public_ip(sa[0])]
                    if infos and not ips:
                        raise PermissionError(f"SSRF blocked private DNS for {clean}")
        if not (ips := self._dns.get(clean)):
            raise OSError(f"DNS lookup failed: {clean}")
        return ips[0]
    async def _acquire(self, key: tuple[str, str, int], timeout: float) -> tuple[asyncio.StreamReader, asyncio.StreamWriter, bool]:
        if q := self._idle.get(key):
            now = time.monotonic()
            while q:
                r, w, ts = q.pop()
                self._idle_n -= 1
                if now - ts < 15.0 and not w.is_closing() and not r.at_eof():
                    return r, w, True
                w.close()
        scheme, host, port = key
        ip, s_ctx = await self._resolve(host, port), (self._ssl if scheme == "https" else None)
        sni = host.strip("[]") if (s_ctx and not _IPV4_HOST_RE.match(host) and ":" not in host) else ("" if s_ctx else None)
        async with asyncio.timeout(timeout):
            r, w = await asyncio.open_connection(ip, port, ssl=s_ctx, server_hostname=sni, limit=65536)
        return r, w, False
    def _release(self, key: tuple[str, str, int], r: asyncio.StreamReader, w: asyncio.StreamWriter) -> None:
        q = self._idle.setdefault(key, [])
        if len(q) >= self._max_per_host or w.is_closing() or r.at_eof():
            w.close()
            return
        while self._idle_n >= self._max_idle_total and self._idle:
            ok, oq = next(iter(self._idle.items()))
            if oq:
                oq.pop(0)[1].close()
                self._idle_n -= 1
            self._idle.pop(ok, None) if not oq else None
        q.append((r, w, time.monotonic()))
        self._idle.move_to_end(key)
        self._idle_n += 1
    async def close(self) -> None:
        for q in self._idle.values():
            while q:
                q.pop()[1].close()
        for t in self._inflight.values():
            t.cancel() if not t.done() else None
        self._idle.clear()
        self._inflight.clear()
        self._idle_n = 0
        self._dns_ex.shutdown(wait=False, cancel_futures=True)
    async def _fetch_raw(self, cur: str, *, timeout: float, max_bytes: int, use_range: bool) -> tuple[int, dict[str, str], bytes, str]:
        for _ in range(5):
            if (prep := _prep_http_url(cur)) is None:
                raise ValueError(f"blocked URL: {cur}")
            safe, key, netloc, req_plain, req_pfx = prep
            if self.is_dead_host(netloc):
                raise TimeoutError("dead host")
            req_b = (req_pfx + f"Range: bytes=0-{max_bytes - 1}\r\n\r\n".encode("latin-1")) if use_range else req_plain
            async with self._sems.setdefault(netloc, asyncio.Semaphore(self._max_per_host)):
                status, hdrs, body = await self._req_once(key, netloc, req_b, timeout=timeout, max_bytes=max_bytes)
            if status in (301, 302, 303, 307, 308) and (loc := hdrs.get("location")):
                cur = urllib.parse.urljoin(safe, loc.strip())
                continue
            return status, hdrs, body, safe
        raise RuntimeError("too many redirects")
    async def fetch(self, url: str, *, timeout: float = 3.2, max_bytes: int = 8192, use_range: bool = False, shared: bool = False) -> tuple[int, dict[str, str], bytes, str]:
        if not shared:
            return await self._fetch_raw(url, timeout=timeout, max_bytes=max_bytes, use_range=use_range)
        self._inflight.clear() if len(self._inflight) > 16384 else None
        if (task := self._inflight.get(ck := (url, max_bytes, use_range))) is None:
            task = self._inflight[ck] = asyncio.create_task(self._fetch_raw(url, timeout=timeout, max_bytes=max_bytes, use_range=use_range))
            task.add_done_callback(lambda f, k=ck: (self._inflight.pop(k, None), f.exception()) if (not f.cancelled() and f.exception() is not None) else (self._inflight.pop(k, None) if f.cancelled() else None))
        return await asyncio.shield(task)
    async def _req_once(self, key: tuple[str, str, int], netloc: str, req_b: bytes, *, timeout: float, max_bytes: int) -> tuple[int, dict[str, str], bytes]:
        for attempt in range(2):
            w, pooled = None, False
            try:
                r, w, pooled = await self._acquire(key, timeout)
                async with asyncio.timeout(timeout):
                    w.write(req_b)
                    await w.drain()
                    raw_hdr = await r.readuntil(b"\r\n\r\n")
                    self._stats.setdefault(netloc, [0, 0])[0] += 1
                    lines = raw_hdr[:-4].decode("latin-1", errors="replace").split("\r\n")
                    status = int(parts[1]) if len(parts := lines[0].split(None, 2)) >= 2 and parts[1].isdigit() else 0
                    hdrs = {k.strip().lower(): v.strip() for ln in lines[1:] if ":" in ln for k, v in (ln.split(":", 1),)}
                    keep = "close" not in hdrs.get("connection", "").lower()
                    if status in (204, 304) or not (200 <= status < 300):
                        cl_n = 0 if status in (204, 304) else (int(cs) if (cs := hdrs.get("content-length", "")).isdigit() else -1)
                        if keep and 0 <= cl_n <= 4096:
                            await r.readexactly(cl_n) if cl_n > 0 else None
                            self._release(key, r, w)
                        else:
                            w.close()
                        return status, hdrs, b""
                    body, reuse = await self._read_body(r, hdrs, max_bytes=max_bytes)
                self._release(key, r, w) if (reuse and keep) else w.close()
                return status, hdrs, (_decompress_body(body, enc, max_bytes * 4) if (enc := hdrs.get("content-encoding", "")) else body)
            except PermissionError:
                w.close() if w else None
                raise
            except Exception:
                w.close() if w else None
                if pooled and attempt == 0:
                    continue
                self._stats.setdefault(netloc, [0, 0])[1] += 1
                raise
        raise TimeoutError("request failed")
    async def _read_body(self, r: asyncio.StreamReader, hdrs: dict[str, str], *, max_bytes: int) -> tuple[bytes, bool]:
        buf = bytearray()
        if "chunked" in hdrs.get("transfer-encoding", "").lower():
            while len(buf) < max_bytes and (sl := await r.readline()):
                if (sz := int(sl.split(b";", 1)[0].strip(), 16)) == 0:
                    await r.readline()
                    return bytes(buf), True
                buf.extend(await r.readexactly(want := min(sz, max_bytes - len(buf))))
                if want < sz:
                    return bytes(buf), False
                await r.readexactly(2)
            return bytes(buf), False
        if (cl_s := hdrs.get("content-length", "")).isdigit() and (cl := int(cl_s)) <= max_bytes:
            return (await r.readexactly(cl) if cl > 0 else b""), True
        while len(buf) < max_bytes and (piece := await r.read(min(8192, max_bytes - len(buf)))):
            buf.extend(piece)
        return bytes(buf), False

async def _probe_one_async(entry: ChannelEntry, pool: AsyncHttpPool, timeout: float) -> tuple[ChannelEntry, bool]:
    if "[not 24/7]" in (low_n := entry.name.lower()) or "[geo-blocked]" in low_n:
        return entry, False
    started, cur_url, seg_dur, resolved_first = time.monotonic(), entry.url, 0.0, ""
    try:
        async with asyncio.timeout(timeout * 2.2):
            for hop in range(3):
                use_rng, t0 = (hop > 0 and not cur_url.lower().split("?", 1)[0].endswith((".m3u8", ".m3u"))), time.monotonic()
                status, hdrs, chunk, final_u = await pool.fetch(cur_url, timeout=timeout, max_bytes=12288 if hop > 0 else 16384, use_range=use_rng, shared=(hop > 0))
                dt0, resolved_first = max(0.005, time.monotonic() - t0), (final_u if hop == 0 else resolved_first)
                if not (200 <= status < 300) or not chunk:
                    return entry, False
                if b"#EXTM3U" in chunk:
                    if hop == 2 or not (res_t := _select_best_hls_target(chunk.decode("utf-8-sig", errors="ignore"), final_u))[0]:
                        return entry, False
                    target, dur, kb, h, fp, rs = res_t
                    entry.bitrate_kbps, entry.height, entry.fps, entry.resolution, cur_url, seg_dur = max(entry.bitrate_kbps, kb), max(entry.height, h), max(entry.fps, fp), (entry.resolution or rs), (target or ""), dur
                    continue
                ok_m, is_hevc = _inspect_media_chunk(chunk, hdrs.get("content-type", ""))
                if not ok_m:
                    return entry, False
                if hop > 0 and seg_dur >= 0.4 and (tb := _parse_total_segment_bytes(hdrs)) >= 4096 and 120 <= (est := int((tb * 8) / (seg_dur * 1000.0))) <= 120_000:
                    entry.bitrate_kbps = max(entry.bitrate_kbps, est)
                if is_hevc:
                    entry.bitrate_kbps = max(entry.bitrate_kbps, 6500 if hop == 0 else entry.bitrate_kbps)
                    entry.height, entry.resolution = (1080, entry.resolution or "1920x1080") if entry.height < 1080 else (entry.height, entry.resolution)
                elif hop == 0 and len(chunk) >= 12288 and dt0 < 0.08 and entry.bitrate_kbps == 0:
                    entry.bitrate_kbps = 3200
                break
            else:
                return entry, False
        for min_kb, min_h, def_res in ((18000, 2160, "3840x2160"), (3500, 1080, "1920x1080"), (2000, 720, "1920x1080" if entry.height >= 1080 else "1280x720")):
            if entry.bitrate_kbps >= min_kb and (entry.height < min_h if min_h >= 1080 else entry.height == 0):
                entry.height, entry.resolution = min_h, entry.resolution or def_res
                break
        entry.resolved_url, entry.latency_ms = (normalize_stream_url(resolved_first or entry.url) or entry.url), int((time.monotonic() - started) * 1000)
        return entry, True
    except (Exception, asyncio.CancelledError):  # noqa: BLE001
        return entry, False
async def probe_streams_async(entries: list[ChannelEntry], *, timeout: float = 3.2, concurrency: int = 512, log_progress: bool = True, pool: AsyncHttpPool | None = None) -> list[ChannelEntry]:
    if not entries:
        return []
    asyncio.get_running_loop().set_exception_handler(lambda lp, ctx: None if isinstance(ctx.get("exception"), OSError) else lp.default_exception_handler(ctx))
    own_pool, active_pool = (pool is None), (pool or AsyncHttpPool(max_per_host=min(64, max(10, concurrency // 8)), verify_ssl=False))
    healthy, done, nxt, total = [], 0, 0, len(entries)
    async def _worker() -> None:
        nonlocal done, nxt
        while nxt < total:
            idx, nxt = nxt, nxt + 1
            ent, ok = await _probe_one_async(entries[idx], active_pool, timeout)
            done += 1
            healthy.append(ent) if ok else None
            print(f"[probe] {done}/{total} checked, healthy={len(healthy)}", flush=True) if (log_progress and (done % 2500 == 0 or done == total)) else None
    try:
        await asyncio.gather(*(_worker() for _ in range(min(total, max(16, concurrency)))))
    finally:
        await active_pool.close() if own_pool else None
    return healthy
def probe_stream(entry: ChannelEntry, timeout: float = 3.2) -> tuple[ChannelEntry, bool]:
    return (res[0], True) if (res := asyncio.run(probe_streams_async([entry], timeout=timeout, concurrency=16, log_progress=False))) else (entry, False)
def _probe_shard(args: tuple[list[ChannelEntry], float, int, bool]) -> list[ChannelEntry]:
    return asyncio.run(probe_streams_async(args[0], timeout=args[1], concurrency=args[2], log_progress=args[3]))
def probe_streams(entries: list[ChannelEntry], *, timeout: float = 3.2, concurrency: int = 256, log_progress: bool = True, executor: concurrent.futures.Executor | None = None) -> list[ChannelEntry]:
    n_procs = min(4, os.cpu_count() or 1)
    if (executor is None and n_procs <= 1) or len(entries) < 1024:
        return asyncio.run(probe_streams_async(entries, timeout=timeout, concurrency=concurrency, log_progress=log_progress))
    shards: list[list[ChannelEntry]] = [[] for _ in range(n_procs)]
    for e in entries:
        shards[zlib.adler32((e.url[p + 3:] if (p := e.url.find("://")) >= 0 else e.url).split("/", 1)[0].encode()) % n_procs].append(e)
    tasks = [(s, timeout, max(16, concurrency // max(1, sum(1 for x in shards if x))), log_progress) for s in shards if s]
    if executor is not None:
        return [e for part in executor.map(_probe_shard, tasks) for e in part]
    with concurrent.futures.ProcessPoolExecutor(max_workers=len(tasks), mp_context=mp.get_context("spawn")) as ex:
        return [e for part in ex.map(_probe_shard, tasks) for e in part]
class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req: urllib.request.Request, fp: object, code: int, msg: str, headers: object, newurl: str) -> urllib.request.Request | None:
        if not (safe := _safe_iri_to_uri(urllib.parse.urljoin(req.full_url, newurl.strip()))) or is_invalid_or_private_stream(safe):
            raise PermissionError(f"SSRF blocked redirect target: {newurl}")
        return super().redirect_request(req, fp, code, msg, headers, safe)  # type: ignore[arg-type]
_SAFE_OPENER = urllib.request.build_opener(_SafeRedirectHandler, urllib.request.HTTPSHandler(context=ssl.create_default_context()))
def _mirror_candidates(url: str) -> list[str]:
    if not (m := re.match(r"^https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$", url)):
        return [url]
    mirrors = [f"https://{c}.jsdelivr.net/gh/{m[1]}/{m[2]}@{m[3]}/{m[4]}" for c in ("gcore", "fastly", "cdn")]
    return [url, *mirrors] if os.environ.get("GITHUB_ACTIONS") else [*mirrors, url]
def fetch_text(url: str, timeout: float = 10.0, headers: dict[str, str] | None = None, max_bytes: int = 12 * 1024 * 1024) -> str:
    req_h, last_err = {"User-Agent": USER_AGENT, "Accept-Encoding": "gzip, deflate", "Connection": "close", **(headers or {})}, None
    for cand in _mirror_candidates(url):
        if not (safe := _safe_iri_to_uri(cand)) or is_invalid_or_private_stream(safe):
            last_err = ValueError(f"blocked URL: {cand}")
            continue
        try:
            deadline, buf = time.monotonic() + timeout * 2.0, bytearray()
            with _SAFE_OPENER.open(urllib.request.Request(safe, headers=req_h), timeout=timeout) as resp:
                if is_invalid_or_private_stream(resp.geturl() or safe) or (ct := (resp.headers.get("Content-Type") or "").lower()).startswith(("video/", "image/", "audio/mp", "audio/aac")):
                    raise ValueError(f"blocked target or binary media: {ct if 'ct' in locals() else ''}")
                while len(buf) < max_bytes:
                    if time.monotonic() > deadline:
                        raise TimeoutError("wall-clock read deadline exceeded")
                    if not (piece := resp.read(min(8192, max_bytes - len(buf)))):
                        break
                    buf.extend(piece)
                raw = _decompress_body(bytes(buf), resp.headers.get("Content-Encoding") or "", max_bytes)
            return raw.decode("utf-8-sig") if not isinstance(raw, str) else raw
        except UnicodeDecodeError:
            return raw.decode("gb18030", errors="replace")
        except Exception as exc:  # noqa: BLE001
            last_err = exc
    raise last_err or RuntimeError(f"Failed to fetch {url}")
def _safe_fetch(url: str, *, timeout: float = 10.0, headers: dict[str, str] | None = None, warn: str = "", max_bytes: int = 12 * 1024 * 1024) -> str:
    try:
        return fetch_text(url, timeout=timeout, headers=headers, max_bytes=max_bytes)
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] {warn}: {exc}") if warn else None
        return ""
def _json_obj(raw: str) -> object:
    try:
        return json.loads(raw) if raw else None
    except Exception:  # noqa: BLE001
        return None
def _fetch_repo_blobs(full_name: str, branches: list[str], headers: dict[str, str] | None = None) -> tuple[str, list[tuple[str, int]]]:
    for br in branches:
        for be in (("gh", "jsd") if (headers and headers.get("Authorization")) else ("jsd", "gh")):
            if be == "jsd" and isinstance(obj := _json_obj(_safe_fetch(f"https://data.jsdelivr.com/v1/package/gh/{full_name}@{br}/flat", timeout=8.0)), dict) and (files := obj.get("files")):
                return br, [(str(f.get("name", "")).lstrip("/"), int(f.get("size") or 2048)) for f in files if isinstance(f, dict)]
            if be == "gh" and isinstance(obj := _json_obj(_safe_fetch(f"https://api.github.com/repos/{full_name}/git/trees/{br}?recursive=1", timeout=10.0, headers=headers)), dict) and (tree := obj.get("tree")):
                return br, [(str(n.get("path") or ""), int(n.get("size") or 0)) for n in tree if isinstance(n, dict) and n.get("type") == "blob"]
    return branches[0], []
def load_unified_logo_index() -> dict[str, str]:
    global _UNIFIED_LOGO_INDEX
    if _UNIFIED_LOGO_INDEX:
        return _UNIFIED_LOGO_INDEX
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    _, blobs = _fetch_repo_blobs("fanmingming/live", ["main", "master"], headers={"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})})
    if mapping := {norm: f"{_UNIFIED_LOGO_BASE}/{'/'.join(urllib.parse.quote(p) for p in path[3:].split('/'))}" for path, _ in blobs if path.startswith("tv/") and path.lower().endswith((".png", ".jpg", ".jpeg", ".webp")) and (norm := normalize_name(path[3:].rsplit(".", 1)[0]))}:
        _UNIFIED_LOGO_INDEX = mapping
        unified_logo_for.cache_clear()
        print(f"[logo] loaded {len(mapping)} unified logos from fanmingming/live", flush=True)
    return _UNIFIED_LOGO_INDEX
def _is_playlist_candidate(path: str, size: int) -> bool:
    return 200 <= size <= 5 * 1024 * 1024 and (low := path.lower()).endswith((".m3u", ".m3u8", ".txt")) and not any(t in low for t in ("readme", "license", "requirements", "changelog", "contributing", "package", "tsconfig", ".github/", "node_modules/", "test/", "tests/", "doc/", "docs/"))
def _is_epg_candidate(path: str, size: int) -> bool:
    return 400 <= size <= 45 * 1024 * 1024 and (low := path.lower()).endswith((".xml", ".xml.gz")) and any(k in low for k in ("epg", "xmltv", "/e.xml", "e.xml", "pp.xml", "all.xml", "tv.xml", "guide")) and not any(b in low for b in ("pom.xml", "sitemap", "rss", "atom", "manifest", "strings.xml", "layout/", ".idea/", ".github/", "test/", "tests/"))
def _is_tvbox_cfg(path: str, size: int) -> bool:
    return 120 <= size <= 524288 and path.lower().rsplit("/", 1)[-1] in ("tvbox.json", "api.json", "live.json", "config.json", "box.json")
def extract_playlist_links(text: str, base_url: str) -> list[str]:
    direct = [m.strip().rstrip(".,;]") for m in re.findall(r'https?://[^\s"\'<>()\[\]`]+(?:\.(?:m3u8?|txt)(?:\?[^\s"\'<>()\[\]`]*)?|/raw/[^\s"\'<>()\[\]`]+)', text, flags=re.I)]
    rel = [u for r in re.findall(r'href=["\']([^"\']+\.(?:m3u8?|txt)(?:\?[^"\']*)?)["\']', text, flags=re.I) if not r.startswith(("http://", "https://")) and (u := _safe_urljoin(base_url, r))]
    tvbox = [u for blk in re.findall(r'"lives"\s*:\s*\[(.*?)\]', text, flags=re.S) for u in re.findall(r'"url"\s*:\s*"(https?://[^"\s]+)"', blk) if not u.lower().split("?", 1)[0].endswith((".jar", ".apk", ".zip", ".png", ".jpg", ".json"))] if '"lives"' in text else []
    return list(dict.fromkeys([*direct, *rel, *tvbox]))
def extract_epg_links(text: str, base_url: str = "") -> list[str]:
    tvg = [u.strip() for raw in re.findall(r'(?:x-tvg-url|url-tvg)\s*=\s*["\']([^"\']+)["\']', text[:8192], flags=re.I) for u in raw.split(",") if u.strip().startswith(("http://", "https://"))]
    tvbox = [u.strip() for u in re.findall(r'"epg"\s*:\s*"(https?://[^"\s{]+)"', text, flags=re.I) if "{" not in u and not u.endswith("=")]
    direct = [m.strip().rstrip(".,;]") for m in re.findall(r'https?://[^\s"\'<>()\[\]`]+\.xml(?:\.gz)?(?:\?[^\s"\'<>()\[\]`]*)?', text, flags=re.I) if any(k in m.lower() for k in ("epg", "xmltv", "/e.xml", "pp.xml", "all.xml", "tv.xml", "guide")) and not any(b in m.lower() for b in ("sitemap", "rss", "atom", "pom.xml"))]
    rel = [u for r in (re.findall(r'href=["\']([^"\']+\.xml(?:\.gz)?(?:\?[^"\']*)?)["\']', text, flags=re.I) if base_url else ()) if not r.startswith(("http://", "https://")) and any(k in r.lower() for k in ("epg", "xmltv", "e.xml", "pp.xml", "all.xml", "guide")) and (u := _safe_urljoin(base_url, r))]
    return list(dict.fromkeys([*tvg, *tvbox, *direct, *rel]))
def _extract_github_repos(text: str) -> list[str]:
    bad_o = {"topics", "search", "explore", "orgs", "settings", "features", "marketplace", "users", "groups", "dashboard", "help"}
    bad_r = {"issues", "pulls", "actions", "wiki", "releases", "blob", "tree", "-", "raw", "src", "commit", "commits"}
    specs = (("", "github\\.com"), ("gitlab:", "gitlab\\.com"), ("codeberg:", "codeberg\\.org"))
    return list(dict.fromkeys(f"{p}{o}/{r.removesuffix('.git')}" for p, h in specs for o, r in re.findall(rf"https?://{h}/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", text) if o.lower() not in bad_o and r.removesuffix(".git").lower() not in bad_r))
def is_curated_source(entries: list[ChannelEntry], *, sample_size: int = 12, min_ok: int = 2) -> bool:
    return len(entries) >= 10 and len(asyncio.run(probe_streams_async(entries[:: max(1, len(entries) // sample_size)][:sample_size], timeout=3.5, concurrency=12, log_progress=False))) >= min_ok
def discover_external_index_pages(pages: list[str], *, max_pages: int = 36, max_links: int = 180, page_hits: dict[str, list[str]] | None = None, epg_out: list[str] | None = None) -> tuple[list[str], list[str]]:
    playlists, repos, visited, q = [], [], set(), collections.deque((p, p, 0) for p in pages)
    while q and len(visited) < max_pages and len(playlists) < max_links:
        page, root_p, depth = q.popleft()
        if page in visited or not (visited.add(page) or (text := _safe_fetch(page, timeout=10.0, warn=f"index page skip {page}"))):
            continue
        epg_out.extend(extract_epg_links(text, page)[:12]) if epg_out is not None else None
        if "#EXTINF" in text or ",#genre#" in text:
            playlists.append(page)
            page_hits.setdefault(root_p, []).append(page) if page_hits is not None else None
            continue
        playlists.extend(found := extract_playlist_links(text, page)[:24])
        page_hits.setdefault(root_p, []).extend(found) if (page_hits is not None and found) else None
        repos.extend(_extract_github_repos(text))
        q.extend((sub, root_p, 1) for sub in (re.findall(r'href=["\'](https?://[^"\'#\s]+)["\']', text, flags=re.I) if depth == 0 else ()) if any(k in (low := sub.lower()) for k in ("iptv", "m3u", "live", "tv", "playlist", "zhibo", "tvbox", "epg", "xmltv")) and not low.endswith((".png", ".jpg", ".css", ".js", ".ico", ".svg", ".apk", ".zip")) and sub not in visited and len(q) < max_pages)
    return list(dict.fromkeys(playlists))[:max_links], list(dict.fromkeys(repos))
def discover_web_sources(*, max_results_per_query: int = 15, epg_out: list[str] | None = None) -> tuple[list[str], list[str], list[str]]:
    playlists, index_pages, repos = [], [], []
    hdrs = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}
    bad_hosts = ("duckduckgo.com", "google.com", "bing.com", "microsoft.com", "youtube.com", "bilibili.com", "zhihu.com")
    tasks = [*((f"https://github.com/topics/{t}", "topic") for t in GITHUB_TOPICS), *((f"https://www.bing.com/search?q={urllib.parse.quote(q)}&format=rss", "rss") for q in WEB_SEARCH_QUERIES), *((f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(q)}", "ddg") for q in WEB_SEARCH_QUERIES)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        fetched = list(ex.map(lambda it: (it[1], _safe_fetch(it[0], timeout=9.0, headers=hdrs)), tasks))
    for kind, body in fetched:
        if not body:
            continue
        if kind == "topic":
            repos.extend(_extract_github_repos(body)[:24])
            continue
        epg_out.extend(extract_epg_links(body)[:12]) if epg_out is not None else None
        raw_links = re.findall(r"<link>(https?://[^<\s]+)</link>", body) if kind == "rss" else [*(urllib.parse.unquote(u) for u in re.findall(r'uddg=([^&"\'>]+)', body)), *re.findall(r'https?://[^\s"\'<>()]+\.(?:m3u8?|txt|xml(?:\.gz)?)(?:\?[^\s"\'<>()]*)?', body, flags=re.I)]
        for lk in [x for x in dict.fromkeys(x.replace("&amp;", "&").strip() for x in raw_links) if x.startswith(("http://", "https://")) and not any(b in x.lower() for b in bad_hosts)][:max_results_per_query]:
            bp = (low := lk.lower()).split("?", 1)[0]
            epg_out.append(lk) if (epg_out is not None and bp.endswith((".xml", ".xml.gz"))) else (playlists.append(lk) if (bp.endswith((".m3u", ".m3u8", ".txt")) or "gist.githubusercontent.com/" in low) else (repos.extend(_extract_github_repos(lk)) if any(h in low for h in ("github.com/", "gitlab.com/", "codeberg.org/")) else index_pages.append(lk)))
    return list(dict.fromkeys(playlists)), list(dict.fromkeys(index_pages)), list(dict.fromkeys(repos))
def discover_public_forges(*, extra_repos: list[str] | None = None, max_files_per_repo: int = 5, max_total: int = 120, epg_out: list[str] | None = None) -> list[str]:
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    gh_hdrs = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})}
    gl_repos = {r[7:].lower(): (r[7:], "main") for r in (extra_repos or ()) if r.startswith("gitlab:")}
    cb_repos = {r[9:].lower(): (r[9:], "main") for r in (extra_repos or ()) if r.startswith("codeberg:")}
    g_arr = arr if isinstance(arr := _json_obj(_safe_fetch("https://api.github.com/gists/public?per_page=60", timeout=9.0, headers=gh_hdrs)), list) else ()
    candidates = []
    for f in (fv for g in g_arr if isinstance(g, dict) for fv in (g.get("files") or {}).values() if isinstance(fv, dict) and fv.get("raw_url")):
        fn, sz, ru = str(f.get("filename") or ""), int(f.get("size") or 512), str(f["raw_url"])
        candidates.append(ru) if _is_playlist_candidate(fn, sz) else (epg_out.append(ru) if (epg_out is not None and _is_epg_candidate(fn, sz)) else None)
    for q in FORGE_SEARCH_TERMS:
        if isinstance(gl_arr := _json_obj(_safe_fetch(f"https://gitlab.com/api/v4/projects?search={urllib.parse.quote(q)}&order_by=last_activity_at&per_page=10", timeout=9.0)), list):
            gl_repos.update({pns.lower(): (pns, str(p.get("default_branch") or "main")) for p in gl_arr if isinstance(p, dict) and (pns := str(p.get("path_with_namespace") or "")) and pns.lower() not in gl_repos})
        if isinstance(cb_obj := _json_obj(_safe_fetch(f"https://codeberg.org/api/v1/repos/search?q={urllib.parse.quote(q)}&limit=10", timeout=9.0)), dict):
            cb_repos.update({fn.lower(): (fn, str(p.get("default_branch") or "main")) for p in (cb_obj.get("data") or ()) if isinstance(p, dict) and (fn := str(p.get("full_name") or "")) and fn.lower() not in cb_repos})
    for pns, br in list(gl_repos.values())[:24]:
        if isinstance(gl_t := _json_obj(_safe_fetch(f"https://gitlab.com/api/v4/projects/{urllib.parse.quote(pns, safe='')}/repository/tree?recursive=true&per_page=100", timeout=9.0)), list):
            blobs = [str(n.get("path") or "") for n in gl_t if isinstance(n, dict) and n.get("type") == "blob"]
            candidates.extend(f"https://gitlab.com/{pns}/-/raw/{br}/{'/'.join(urllib.parse.quote(s) for s in p.split('/'))}" for p in [b for b in blobs if _is_playlist_candidate(b, 2048)][:max_files_per_repo])
            epg_out.extend(f"https://gitlab.com/{pns}/-/raw/{br}/{'/'.join(urllib.parse.quote(s) for s in p.split('/'))}" for p in [b for b in blobs if _is_epg_candidate(b, 4096)][:3]) if epg_out is not None else None
    for fn, br in list(cb_repos.values())[:24]:
        if isinstance(cb_t := _json_obj(_safe_fetch(f"https://codeberg.org/api/v1/repos/{fn}/git/trees/{urllib.parse.quote(br)}?recursive=1", timeout=9.0)), dict):
            blobs = [(str(n.get("path") or ""), int(n.get("size") or 2048)) for n in (cb_t.get("tree") or ()) if isinstance(n, dict) and n.get("type") == "blob"]
            candidates.extend(f"https://codeberg.org/{fn}/raw/branch/{br}/{'/'.join(urllib.parse.quote(s) for s in p.split('/'))}" for p, sz in [b for b in blobs if _is_playlist_candidate(b[0], b[1])][:max_files_per_repo])
            epg_out.extend(f"https://codeberg.org/{fn}/raw/branch/{br}/{'/'.join(urllib.parse.quote(s) for s in p.split('/'))}" for p, sz in [b for b in blobs if _is_epg_candidate(b[0], b[1])][:3]) if epg_out is not None else None
    return dedupe_upstream_urls(candidates[:max_total])
def discover_github_playlists(*, own_repo: str, extra_repos: list[str] | None = None, max_repos_per_query: int = 12, max_files_per_repo: int = 5, max_total: int = 320, epg_out: list[str] | None = None) -> list[str]:
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    hdrs, seen, candidates, epg_cands = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})}, {own_repo.lower()}, [], []
    def _scan(item: tuple[str, str | None]) -> tuple[list[str], list[str]]:
        ubr, blobs = _fetch_repo_blobs(item[0], [item[1]] if item[1] else ["main", "master"], headers=hdrs)
        found, epg_f, r_path, cfg_paths = [], [], "", []
        for path, sz in sorted(blobs, key=lambda b: (0 if any(k in b[0].lower() for k in ("cctv", "4k", "china", "cn", "ipv4", "live", "iptv", "epg")) else 1, b[0])):
            r_path = path if (not r_path and path.lower() in ("readme.md", "readme.zh-cn.md")) else r_path
            if _is_playlist_candidate(path, sz) and len(found) < max_files_per_repo:
                found.append(f"https://raw.githubusercontent.com/{item[0]}/{ubr}/{'/'.join(urllib.parse.quote(p) for p in path.split('/'))}")
            elif _is_epg_candidate(path, sz) and len(epg_f) < 4:
                epg_f.append(f"https://raw.githubusercontent.com/{item[0]}/{ubr}/{'/'.join(urllib.parse.quote(p) for p in path.split('/'))}")
            elif _is_tvbox_cfg(path, sz) and len(cfg_paths) < 2:
                cfg_paths.append(path)
        for doc_p in (*(p for p in (r_path,) if p), *cfg_paths):
            if rtxt := _safe_fetch(ru := f"https://raw.githubusercontent.com/{item[0]}/{ubr}/{'/'.join(urllib.parse.quote(p) for p in doc_p.split('/'))}", timeout=8.0):
                found.extend(extract_playlist_links(rtxt, ru)[:4])
                epg_f.extend(extract_epg_links(rtxt, ru)[:4])
        return found, epg_f
    def _run_scans(items: list[tuple[str, str | None]], cap: int) -> None:
        if items and len(candidates) < cap:
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
                for res, ef in ex.map(_scan, items):
                    candidates.extend(res)
                    epg_cands.extend(ef)
                    if len(candidates) >= cap:
                        break
    init = [(r, None) for r in dict.fromkeys([*CURATED_GITHUB_REPOS, *(r for r in (extra_repos or ()) if ":" not in r)]) if r and r.lower() not in seen]
    seen.update(r.lower() for r, _ in init)
    _run_scans(init, max(120, max_total // 2))
    search_urls = [*(f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=updated&order=desc&per_page={max_repos_per_query}" for q in DISCOVERY_QUERIES), *(f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=stars&order=desc&per_page={max_repos_per_query}" for q in DISCOVERY_QUERIES[:4])]
    disc: list[tuple[str, str | None]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for raw in ex.map(lambda u: _safe_fetch(u, timeout=10.0, headers=hdrs), search_urls):
            for rp in (obj.get("items") or () if isinstance(obj := _json_obj(raw), dict) else ()):
                if isinstance(rp, dict) and (fn := rp.get("full_name") or "") and fn.lower() not in seen:
                    seen.add(fn.lower())
                    disc.append((fn, rp.get("default_branch") or "main"))
    for cq, is_epg_q in ((("EXTINF extension:m3u", False), ("genre extension:txt", False), ("tvg-name CCTV extension:m3u", False), ("programme start channel extension:xml", True)) if tok else ()):
        if isinstance(c_obj := _json_obj(_safe_fetch(f"https://api.github.com/search/code?q={urllib.parse.quote(cq)}&per_page=20", timeout=10.0, headers=hdrs)), dict):
            hits = [f"https://raw.githubusercontent.com/{fn}/{rp.get('default_branch') or 'main'}/{'/'.join(urllib.parse.quote(s) for s in p.split('/'))}" for it in (c_obj.get("items") or ()) if isinstance(it, dict) and (fn := (rp := it.get("repository") or {}).get("full_name") or "") and fn.lower() != own_repo.lower() and (p := it.get("path") or "")]
            epg_cands.extend(hits) if is_epg_q else candidates.extend(hits)
    _run_scans(disc[:56], max_total)
    epg_out.extend(epg_cands) if epg_out is not None else None
    return dedupe_upstream_urls(candidates[:max_total])
def _clean_page_urls(xs: list[str]) -> list[str]:
    return list(dict.fromkeys(s for x in xs if (s := _safe_iri_to_uri(x)) and not is_invalid_or_private_stream(s)))
def _load_marked_sections(file_path: Path, marker: str, *, normalize_upstreams: bool) -> tuple[list[str], list[str]]:
    manual, auto, in_auto = [], [], False
    for raw in (file_path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if file_path.exists() else ()):
        if (line := raw.strip()) == marker:
            in_auto = True
        elif line and not line.startswith("#"):
            (auto if in_auto else manual).append(line)
    clean_fn = dedupe_upstream_urls if normalize_upstreams else _clean_page_urls
    cm = clean_fn(manual)
    return cm, [u for u in clean_fn(auto) if u not in set(cm)]
def _save_marked_sections(file_path: Path, header: str, marker: str, manual: list[str], auto: list[str], *, normalize_upstreams: bool) -> None:
    clean_fn = dedupe_upstream_urls if normalize_upstreams else _clean_page_urls
    cm = clean_fn(manual)
    atomic_write_text(file_path, "\n".join([header, *cm, *(["", marker, *ca] if (ca := [u for u in clean_fn(auto) if u not in set(cm)]) else [])]) + "\n")
def load_upstream_sections(upstream_file: Path) -> tuple[list[str], list[str]]:
    return _load_marked_sections(upstream_file, DISCOVERY_MARKER, normalize_upstreams=True)
def save_upstream_sections(upstream_file: Path, manual: list[str], auto: list[str]) -> None:
    _save_marked_sections(upstream_file, "# 每行一个上游直播源地址（支持 M3U / M3U8 / TXT 格式，# 开头为注释）", DISCOVERY_MARKER, manual, auto, normalize_upstreams=True)
def load_index_sections(index_file: Path) -> tuple[list[str], list[str]]:
    return _load_marked_sections(index_file, INDEX_DISCOVERY_MARKER, normalize_upstreams=False)
def save_index_sections(index_file: Path, manual: list[str], auto: list[str]) -> None:
    _save_marked_sections(index_file, "# 非 GitHub 仓库的公开直播源索引页、论坛或导航站（每行一个 URL）", INDEX_DISCOVERY_MARKER, manual, auto, normalize_upstreams=False)
def load_epg_sections(epg_file: Path) -> tuple[list[str], list[str]]:
    m, a = _load_marked_sections(epg_file, EPG_DISCOVERY_MARKER, normalize_upstreams=False)
    cm = dedupe_epg_urls(m)
    return cm, [u for u in dedupe_epg_urls(a) if u not in set(cm)]
def save_epg_sections(epg_file: Path, manual: list[str], auto: list[str]) -> None:
    _save_marked_sections(epg_file, "# 每行一个上游 EPG 电子节目单地址（支持 XMLTV .xml / .xml.gz 格式，# 开头为注释）", EPG_DISCOVERY_MARKER, dedupe_epg_urls(manual), dedupe_epg_urls(auto), normalize_upstreams=False)

def sync_epg_bundle(root: Path, *, repo: str, branch: str, discovered_epg: list[str], channels: list[ChannelEntry], prev_streaks: dict[str, int], merge_only: bool = False, max_auto_epg: int = 80) -> tuple[str, dict[str, object], dict[str, int]]:
    epg_file, epg_gz_url = root / "epg_upstream.txt", f"https://gcore.jsdelivr.net/gh/{repo}@{branch}/epg.xml.gz"
    manual_epg, auto_epg = load_epg_sections(epg_file)
    if merge_only:
        return DEFAULT_EPG_URL, {"subscription_url": epg_gz_url, "active_sources": 0, "total_sources": len(manual_epg) + len(auto_epg), "channels": 0, "programmes": 0, "sources": []}, {}
    all_epg, manual_set, auto_set = dedupe_epg_urls([*manual_epg, *auto_epg, *discovered_epg], own_repo=repo)[:48], set(manual_epg), set(auto_epg)
    now_u = dt.datetime.now(dt.timezone.utc)
    w_min, w_max = (now_u - dt.timedelta(hours=30)).strftime("%Y%m%d%H%M%S"), (now_u + dt.timedelta(hours=84)).strftime("%Y%m%d%H%M%S")
    want_ch = {normalize_name(x) for e in channels for x in (e.name, e.tvg_id, e.tvg_name) if x}
    ch_xml, matched_cids, seen_prog, progs, epg_counts = {}, set(), set(), [], {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for u, xml in ex.map(lambda u: (u, _safe_fetch(u, timeout=14.0, max_bytes=30 * 1024 * 1024)), all_epg):
            if not xml or "<programme" not in xml or len(p_matches := list(_EPG_PROG_RE.finditer(xml))) < (1 if (u in manual_set or u in auto_set) else 10):
                continue
            epg_counts[u], keep_all, src_id_map = len(p_matches), (len(p_matches) <= 60), {}
            for cm in _EPG_CH_RE.finditer(xml):
                raw_id, dns = cm.group(1).strip(), [d.strip() for d in _EPG_DISP_RE.findall(cm.group(0)) if d.strip() and '"' not in d and "<" not in d]
                eff = (dns[0] if (dns and raw_id.isascii() and raw_id.isdigit()) else raw_id)
                src_id_map[raw_id], cid_l = eff, eff.lower()
                ch_xml.setdefault(cid_l, f'<channel id="{eff}"><display-name>{dns[0] if dns else eff}</display-name></channel>')
                matched_cids.add(cid_l) if (want_ch and (normalize_name(eff) in want_ch or any(normalize_name(d) in want_ch for d in dns))) else None
            for pm in p_matches:
                attrs = dict(_EPG_ATTR_RE.findall(pm.group(1)))
                raw_c, s_raw, e_raw = attrs.get("channel", "").strip(), re.sub(r"\D", "", attrs.get("start", ""))[:14], re.sub(r"\D", "", attrs.get("stop", ""))[:14]
                cid = src_id_map.get(raw_c, raw_c)
                if cid and (keep_all or ((not e_raw or e_raw >= w_min) and (not s_raw or s_raw <= w_max))) and (pk := (cid.lower(), s_raw[:12])) not in seen_prog:
                    seen_prog.add(pk)
                    blk = pm.group(0).replace(f'channel="{raw_c}"', f'channel="{cid}"', 1) if cid != raw_c else pm.group(0)
                    progs.append((0 if (not want_ch or cid.lower() in matched_cids or normalize_name(cid) in want_ch) else 1, cid.lower(), s_raw, blk))
    picked_progs = sorted(progs, key=lambda it: (it[0], it[1], it[2]))[:110_000]
    used_cids, next_streaks = {it[1] for it in picked_progs}, {}
    if picked_progs:
        xml_out = '<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="streamtv-sources">\n' + "\n".join([*(ch_xml.get(c, f'<channel id="{c}"><display-name>{c}</display-name></channel>') for c in sorted(used_cids)), *(it[3] for it in picked_progs)]) + "\n</tv>\n"
        comp = zlib.compressobj(9, zlib.DEFLATED, 31)
        atomic_write_bytes(root / "epg.xml.gz", comp.compress(xml_out.encode("utf-8")) + comp.flush())
    kept_auto = [u for u in all_epg if u not in manual_set and (epg_counts.get(u, 0) > 0 or (u in auto_set and (st := prev_streaks.get(u, 0) + 1) < 2 and not next_streaks.setdefault(u, st) * 0))]
    kept_auto = sorted(kept_auto, key=lambda u: (-epg_counts.get(u, 0), u not in auto_set))[:max_auto_epg]
    save_epg_sections(epg_file, manual_epg, kept_auto) if (epg_file.exists() or kept_auto or manual_epg) else None
    healthy_urls = sorted([u for u, c in epg_counts.items() if c > 0], key=lambda u: (u not in manual_set, -epg_counts[u]))
    hdr_epg = ",".join(dict.fromkeys([*(([epg_gz_url]) if picked_progs else ()), *healthy_urls[:3], *DEFAULT_EPG_URL.split(",")]))
    epg_meta = {"subscription_url": epg_gz_url, "mirror_url": f"https://raw.githubusercontent.com/{repo}/{branch}/epg.xml.gz", "upstream_list_url": f"https://gcore.jsdelivr.net/gh/{repo}@{branch}/epg_upstream.txt", "active_sources": len(healthy_urls), "total_sources": len(manual_epg) + len(kept_auto), "channels": len(used_cids), "programmes": len(picked_progs), "sources": [{"url": u, "programmes": epg_counts[u]} for u in healthy_urls[:24]]}
    print(f"[epg] sources={len(healthy_urls)}/{len(all_epg)} channels={len(used_cids)} programmes={len(picked_progs)}", flush=True)
    return hdr_epg, epg_meta, next_streaks
_README_META = (("README.md", "## 可用订阅源数量汇总", "> 最近更新：`{ts_cst}`（`{ts_utc}`） ｜ {up}原始采集：`{raw}` 条 ｜ 去重待测：`{scan}` 条 ｜ 测活通过：`{ok}` 条 ｜ 高码率优选：`{hq}` 条（央视高码 `{cctv_hq}` 条）", ("分类", "文件", "可用源数量", "说明")), ("README.en.md", "## Available Streams Summary", "> Last Updated: `{ts_utc}` (`{ts_cst}`) | {up}Collected: `{raw}` | Scanned: `{scan}` | Healthy: `{ok}` | High-Bitrate: `{hq}` (CCTV HQ `{cctv_hq}`)", ("Category", "File", "Streams", "Notes")), ("README.ja.md", "## 利用可能ソース数サマリー", "> 最終更新：`{ts_utc}`（`{ts_cst}`） ｜ {up}収集：`{raw}` ｜ スキャン：`{scan}` ｜ 疎通確認済：`{ok}` ｜ 高ビットレート：`{hq}`", ("カテゴリ", "ファイル", "件数", "備考")), ("README.ko.md", "## 사용 가능한 소스 수량 요약", "> 최근 업데이트: `{ts_utc}` (`{ts_cst}`) | {up}수집: `{raw}` | 스캔: `{scan}` | 정상 확인: `{ok}` | 고비트레이트: `{hq}`", ("분류", "파일", "수량", "비고")))
_README_ROWS = (("`live.m3u` / `live.txt`", "{pub}", ("🌐 正常频道总表", "去重频道 `{uniq}` 个（高码率优先排序，已过滤 18+）"), ("🌐 Full Clean Playlist", "`{uniq}` unique channels (High-bitrate prioritized, 18+ filtered)"), ("🌐 全チャンネル（通常）", "重複排除後 `{uniq}` 局（高ビットレート優先・18+ 除外）"), ("🌐 전체 정상 채널", "중복 제거 `{uniq}`개 채널 (고화질 우선, 18+ 제외)")), ("`playlists/zh.m3u` / `cn.m3u`", "{zh}", ("🇨🇳 中文 / 国内汇整", "央视 + 地方 + 国内三方"), ("🇨🇳 Chinese / China All-in-One", "CCTV + Local + Third-party"), ("🇨🇳 中国語（`zh` / `cn`）", "CCTV + 地方局 + サードパーティ"), ("🇨🇳 중국어 (`zh` / `cn`)", "CCTV + 지역 + 서드파티")), ("`playlists/cn_hq.m3u` / `cn_hq.txt`", "{cn_hq}", ("🇨🇳 国内高码率精选", "4K / 1080P / 50fps / ≥2.5Mbps 央视与国内高码源"), ("🇨🇳 China High-Bitrate HD/4K", "4K / 1080P / 50fps / >=2.5Mbps CCTV & domestic"), ("🇨🇳 中国高ビットレート厳選", "4K / 1080P / 50fps / >=2.5Mbps"), ("🇨🇳 중국 고비트레이트 엄선", "4K / 1080P / 50fps / >=2.5Mbps")), ("`playlists/cn_ipv4.m3u` / `cn_ipv4.txt`", "{cn_ipv4}", ("🇨🇳 国内纯 IPv4 源", "剔除纯 IPv6 与海外受限域名"), ("🇨🇳 China Pure IPv4", "IPv4-only & CN-accessible"), ("🇨🇳 中国国内 IPv4 専用", "IPv6 除外・中国国内向け"), ("🇨🇳 중국 국내 IPv4 전용", "IPv6 제외 중국 내 접속 최적화")), ("`playlists/cn_cctv.m3u`", "{cn_cctv}", ("🇨🇳 央视频道", "CCTV 全套 + 4K/8K + CGTN（高码率置顶：`{cctv_hq}` 条）"), ("🇨🇳 CCTV / CGTN", "CCTV 1-17, 4K/8K & CGTN (`{cctv_hq}` HQ prioritized)"), ("🇨🇳 CCTV / CGTN", "CCTV 全般 + 4K/8K + CGTN（高画質 `{cctv_hq}` 件）"), ("🇨🇳 CCTV / CGTN", "CCTV 4K/8K 및 CGTN (고화질 `{cctv_hq}`개)")), ("`playlists/cn_local.m3u`", "{cn_local}", ("🇨🇳 地方电视", "各省卫视 + 省市地方台"), ("🇨🇳 Provincial & Local TV", "Satellite & local channels"), ("🇨🇳 中国地方局", "各省衛星・地方チャンネル"), ("🇨🇳 중국 지역 방송", "성별 위성 및 지역 채널")), ("`playlists/cn_third.m3u`", "{cn_third}", ("🇨🇳 国内三方源", "港澳台 / 轮播影视 / 音乐 / 数字台"), ("🇨🇳 Chinese Third-Party", "HK/MO/TW, movies, music, digital"), ("🇨🇳 中国サードパーティ", "香港・マカオ・台湾・映画・音楽"), ("🇨🇳 중국 서드파티", "홍콩/마카오/대만/영화/음악")), ("`playlists/en.m3u`", "{en}", ("🇺🇸 英语", "海外英语频道"), ("🇺🇸 English", "English channels"), ("🇺🇸 英語（`en`）", "英語チャンネル"), ("🇺🇸 영어 (`en`)", "영어 채널")), ("`playlists/ja.m3u`", "{ja}", ("🇯🇵 日语", "日本语频道"), ("🇯🇵 Japanese", "Japanese channels"), ("🇯🇵 日本語（`ja`）", "日本語チャンネル"), ("🇯🇵 일본어 (`ja`)", "일본어 채널")), ("`playlists/ko.m3u`", "{ko}", ("🇰🇷 韩语", "韩国语频道"), ("🇰🇷 Korean", "Korean channels"), ("🇰🇷 韓国語（`ko`）", "韓国語チャンネル"), ("🇰🇷 한국어 (`ko`)", "한국어 채널")), ("`playlists/multi.m3u`", "{multi}", ("🌐 其他多语种", "其他语种及国际频道"), ("🌐 Other Languages", "Multilingual & international"), ("🌐 その他多言語（`multi`）", "その他 다국어"), ("🌐 기타 다국어 (`multi`)", "기타 다국어 및 국제 채널")), ("`epg.xml.gz` / `epg_upstream.txt`", "{epg_p}", ("📅 EPG 电子节目单", "全网自动搜寻 `{epg_s}` 个有效源 · 覆盖 `{epg_c}` 个频道"), ("📅 EPG TV Guide", "`{epg_s}` active EPG feeds · `{epg_c}` channels"), ("📅 EPG 電子番組表", "有効 EPG 元 `{epg_s}` 件 · `{epg_c}` 局カバー"), ("📅 EPG 전자 편성표", "활성 EPG 소스 `{epg_s}`개 · `{epg_c}`개 채널")), ("`adult.m3u` / `adult.txt`", "{apub}", ("🔞 18+ 独立源", "去重频道 `{auniq}` 个（单独隔离）"), ("🔞 18+ Isolated", "`{auniq}` unique channels"), ("🔞 18+ 分離ソース", "重複排除後 `{auniq}` 局"), ("🔞 18+ 분리 소스", "중복 제거 `{auniq}`개 채널")))
def _update_readmes(root: Path, status: dict) -> None:
    cats, adult, epg_st, cst_tz = status.get("categories", {}), status.get("adult", {}), status.get("epg", {}), dt.timezone(dt.timedelta(hours=8))
    try:
        pts = dt.datetime.fromisoformat(status["updated_at"]) if status.get("updated_at") else dt.datetime.now(dt.timezone.utc)
    except Exception:  # noqa: BLE001
        pts = dt.datetime.now(dt.timezone.utc)
    act, tot = status.get("active_upstreams", 0), status.get("total_upstreams", 0)
    ups = (f"活跃上游：`{act}/{tot}` 个 ｜ ", f"Active Sources: `{act}/{tot}` | ", f"有効取得元：`{act}/{tot}` ｜ ", f"활성 소스: `{act}/{tot}` | ") if tot else ("", "", "", "")
    ctx = {"ts_utc": pts.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "ts_cst": pts.astimezone(cst_tz).strftime("%Y-%m-%d %H:%M UTC+8"), "raw": f"{status.get('raw_collected', status.get('total_scanned', 0)):,}", "scan": f"{status.get('total_scanned', 0):,}", "ok": f"{status.get('healthy_streams', 0):,}", "pub": f"{status.get('published_streams', 0):,}", "hq": f"{status.get('high_bitrate_streams', 0):,}", "cctv_hq": f"{status.get('cctv_high_bitrate_streams', 0):,}", "uniq": f"{status.get('unique_channels', 0):,}", "epg_p": f"{epg_st.get('programmes', 0):,}", "epg_s": f"{epg_st.get('active_sources', 0)}", "epg_c": f"{epg_st.get('channels', 0):,}", "apub": f"{adult.get('published_streams', 0):,}", "auniq": f"{adult.get('unique_channels', 0):,}", **{k: f"{cats.get(k, {}).get('streams', 0):,}" for k in ("zh", "cn_hq", "cn_ipv4", "cn_cctv", "cn_local", "cn_third", "en", "ja", "ko", "multi")}}
    for idx, (fname, title, sum_tpl, cols) in enumerate(_README_META):
        if (path := root / fname).exists():
            fctx = {**ctx, "up": ups[idx]}
            tlines = [f"| {cols[0]} | {cols[1]} | {cols[2]} | {cols[3]} |", "| :--- | :--- | ---: | :--- |", *(f"| {lc[idx][0]} | {fc} | **{vt.format_map(fctx)}** | {lc[idx][1].format_map(fctx)} |" for fc, vt, *lc in _README_ROWS)]
            atomic_write_text(path, updated) if (updated := _STATS_BLOCK_RE.sub(lambda _: f"<!-- STATS_START -->\n{title}\n\n{sum_tpl.format_map(fctx)}\n\n" + "\n".join(tlines) + "\n<!-- STATS_END -->", orig := path.read_text(encoding="utf-8"))) != orig else None
def _can_connect_v6(host: str) -> bool:
    try:
        with socket.create_connection((host, 53), timeout=1.5):
            return True
    except OSError:
        return False
def deduplicate_entries(raw_entries: list[ChannelEntry]) -> dict[str, ChannelEntry]:
    by_url: dict[str, ChannelEntry] = {}
    for e in raw_entries:
        _merge_entry(by_url, e)
    return by_url
def main() -> int:
    ap = argparse.ArgumentParser(description="High-throughput async IPTV & EPG aggregator, prober & packager.")
    for flag, kw in (("--root", {"default": "."}), ("--repo", {"default": "QingYan1012/streamtv-sources"}), ("--branch", {"default": "main"}), ("--discover", {"action": "store_true"}), ("--merge-only", {"action": "store_true"}), ("--timeout", {"type": float, "default": 3.2}), ("--workers", {"type": int, "default": 192}), ("--max-per-channel", {"type": int, "default": 20}), ("--max-auto-upstreams", {"type": int, "default": 300})):
        ap.add_argument(flag, **kw)
    args = ap.parse_args()
    root, upstream_file, idx_file, status_file, by_url, seen_chunks = Path(args.root), Path(args.root) / "upstream.txt", Path(args.root) / "index_pages.txt", Path(args.root) / "status.json", {}, {}
    seed_txt = (root / "seed.m3u").read_text(encoding="utf-8-sig", errors="replace") if (root / "seed.m3u").exists() else ""
    raw_count = ingest_playlist(seed_txt, by_url, seen_chunks=seen_chunks) if seed_txt else 0
    manual_urls, auto_urls = load_upstream_sections(upstream_file)
    manual_idx, auto_idx = load_index_sections(idx_file)
    manual_set, auto_set, prev_streaks, prev_epg_streaks = set(manual_urls), set(auto_urls), {}, {}
    if status_file.exists() and isinstance(st_old := _json_obj(status_file.read_text(encoding="utf-8")), dict):
        prev_streaks = {str(k): int(v) for k, v in rs.items()} if isinstance(rs := st_old.get("upstream_fail_streaks"), dict) else {}
        prev_epg_streaks = {str(k): int(v) for k, v in es.items()} if isinstance(es := st_old.get("epg_fail_streaks"), dict) else {}
    valid_auto, discovered, disc_epg, w_idx, page_hits, new_curated = list(auto_urls), [], extract_epg_links(seed_txt), [], {}, 0
    if not args.merge_only:
        load_unified_logo_index()
        seed_pages = list(dict.fromkeys([*manual_idx, *auto_idx]))
        if args.discover:
            dl = time.monotonic() + 105.0
            w_pl, w_idx, w_rp = discover_web_sources(epg_out=disc_epg)
            i_pl, i_rp = discover_external_index_pages(list(dict.fromkeys([*seed_pages, *w_idx])), page_hits=page_hits, epg_out=disc_epg) if time.monotonic() < dl else ([], [])
            extra_rp = list(dict.fromkeys([*w_rp, *i_rp]))
            fg_pl = discover_public_forges(extra_repos=extra_rp, epg_out=disc_epg) if time.monotonic() < dl else []
            gh_pl = discover_github_playlists(own_repo=args.repo, extra_repos=extra_rp, epg_out=disc_epg) if time.monotonic() < dl else []
            discovered = dedupe_upstream_urls([*w_pl, *i_pl, *fg_pl, *gh_pl])
            print(f"[discover] candidates={len(discovered)} epg_candidates={len(dedupe_epg_urls(disc_epg, own_repo=args.repo))} (web={len(w_pl)} index={len(i_pl)} forges={len(fg_pl)} github={len(gh_pl)})", flush=True)
        elif seed_pages:
            discovered = dedupe_upstream_urls(discover_external_index_pages(seed_pages, max_pages=24, max_links=100, page_hits=page_hits, epg_out=disc_epg)[0])
        all_urls, fw = list(dict.fromkeys([*manual_urls, *auto_urls, *discovered])), (24 if os.environ.get("GITHUB_ACTIONS") else 16)
        print(f"[fetch] pulling {len(all_urls)} upstream playlists (workers={fw})...", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=fw) as ex:
            fetched_txt = dict(ex.map(lambda u: (u, _safe_fetch(u, timeout=15.0, warn=f"skip upstream {u}")), all_urls)) if all_urls else {}
        disc_epg.extend(u for txt in fetched_txt.values() if txt for u in extract_epg_links(txt[:8192]))
        raw_count += sum(ingest_playlist(txt, by_url, source_url=u, is_adult=is_adult_url(u), seen_chunks=seen_chunks) for u in manual_urls if (txt := fetched_txt.get(u)))
        valid_auto = []
        for u in [x for x in dict.fromkeys([*auto_urls, *discovered]) if x not in manual_set]:
            txt = fetched_txt.get(u)
            if u in auto_set:
                valid_auto.append(u)
                raw_count += ingest_playlist(txt, by_url, source_url=u, is_adult=is_adult_url(u), seen_chunks=seen_chunks) if (txt and (txt.count("#EXTINF") >= 5 or txt.count(",http") >= 5)) else 0
            elif txt and len(cand := parse_playlist(txt)) >= 10 and is_curated_source(cand):
                adlt = is_adult_url(u)
                for e in cand:
                    e.source_url, e.is_adult = u, (e.is_adult or adlt)
                    _merge_entry(by_url, e)
                raw_count, new_curated, _ = raw_count + len(cand), new_curated + 1, valid_auto.append(u)
                print(f"[curated] added {u} ({len(cand)} channels)", flush=True)
    has_v6 = args.merge_only or any(_can_connect_v6(h) for h in ("2400:3200::1", "2606:4700:4700::1111"))
    b_cap, c_cap, ad_q, ov_q, per_ch, unique_entries = max(48, args.max_per_channel * 3), max(80, args.max_per_channel * 5), 0, 0, {}, []
    for e in sorted(by_url.values(), key=lambda x: (_quality_tier(x), -x.bitrate_kbps)):
        adlt, nch = is_adult_entry(e), normalize_name(e.name)
        asian, cap = (not adlt and classify_language(e) in ("zh", "ja", "ko")), (c_cap if (not adlt and (e.group in ("央视频道", "卫视频道", "4K/超高清") or nch.startswith("cctv"))) else b_cap)
        if len(unique_entries) >= 78000 or (not has_v6 and "://[" in e.url) or (adlt and ad_q >= 8000) or (not adlt and not asian and ov_q >= 8000) or (cnt := per_ch.get((adlt, nch), 0)) >= cap:
            continue
        per_ch[(adlt, nch)], ad_q, ov_q, _ = cnt + 1, ad_q + int(adlt), ov_q + int(not adlt and not asian), unique_entries.append(e)
    print(f"[dedup] raw={raw_count} url_unique={len(by_url)} probe_queue={len(unique_entries)}", flush=True)
    probed = unique_entries if args.merge_only else probe_streams(unique_entries, timeout=args.timeout, concurrency=args.workers)
    h_counts: dict[str, int] = collections.Counter(src for e in probed for src in (e.source_urls or ({e.source_url} if e.source_url else ())))
    probed.sort(key=_route_priority_key)
    seen_res: set[str] = set()
    healthy = [e for e in probed if (rk := _resolved_dedup_key(e.resolved_url or e.url)) not in seen_res and not seen_res.add(rk)]  # type: ignore[func-returns-value]
    normal_h, adult_h = [e for e in healthy if not is_adult_entry(e)], [e for e in healthy if is_adult_entry(e)]
    if not args.merge_only and len(normal_h) < 50 and (live_file := root / "live.m3u").exists() and live_file.stat().st_size > 10_000:
        print(f"[abort] circuit breaker triggered: only {len(normal_h)} healthy streams; preserving playlists.")
        return 1
    next_streaks, kept_auto, kept_idx_auto = {}, list(valid_auto), list(auto_idx)
    if not args.merge_only:
        kept_auto = [u for u in valid_auto if h_counts.get(u, 0) > 0 or ((st := prev_streaks.get(u, 0) + 1) < 2 and not next_streaks.setdefault(u, st) * 0)]
        kept_auto = sorted(kept_auto, key=lambda u: (-h_counts.get(u, 0), u in auto_set))[: args.max_auto_upstreams]
        save_upstream_sections(upstream_file, manual_urls, kept_auto)
        if idx_file.exists() or w_idx:
            kept_idx_auto = [p for p in dict.fromkeys([*auto_idx, *w_idx]) if p not in set(manual_idx) and (p in set(auto_idx) or any(h_counts.get(canonicalize_upstream_url(lu), 0) > 0 or h_counts.get(lu, 0) > 0 for lu in page_hits.get(p, ())))][:60]
            save_index_sections(idx_file, manual_idx, kept_idx_auto)
    final_norm, norm_ch = _package_subset(normal_h, max_per_channel=args.max_per_channel, group_order=GROUP_ORDER)
    final_adlt, adlt_ch = _package_subset(adult_h, max_per_channel=args.max_per_channel, group_order=GROUP_ORDER)
    hdr_epg, epg_meta, next_epg_streaks = sync_epg_bundle(root, repo=args.repo, branch=args.branch, discovered_epg=disc_epg, channels=final_norm, prev_streaks=prev_epg_streaks, merge_only=args.merge_only)
    sub_u, adlt_u = f"https://gcore.jsdelivr.net/gh/{args.repo}@{args.branch}/live.m3u", f"https://gcore.jsdelivr.net/gh/{args.repo}@{args.branch}/adult.m3u"
    for p, txt in ((root / "live.m3u", render_m3u(final_norm, sub_url=sub_u, epg_url=hdr_epg)), (root / "live.txt", render_txt(final_norm)), (root / "adult.m3u", render_m3u(final_adlt, sub_url=adlt_u, epg_url=hdr_epg)), (root / "adult.txt", render_txt(final_adlt))):
        atomic_write_text(p, txt)
    cats = write_categorized_playlists(root, final_norm, repo=args.repo, branch=args.branch, epg_url=hdr_epg)
    act_up, hq_tot, cctv_hq = sum(1 for c in h_counts.values() if c > 0), sum(1 for e in final_norm if is_high_bitrate_entry(e)), sum(1 for e in final_norm if classify_cn_bucket(e) == "cctv" and is_high_bitrate_entry(e))
    disc_meta = {"enabled": bool(args.discover), "platforms": ["github", "gitlab", "codeberg", "gist", "web_search", "index_pages", "epg_xmltv"], "candidates_found": len(discovered), "newly_curated_upstreams": new_curated, "auto_upstreams": len(kept_auto), "auto_index_pages": len(kept_idx_auto), "auto_epg_sources": epg_meta.get("total_sources", 0)}
    status = {"updated_at": dt.datetime.now(dt.timezone.utc).isoformat(), "active_upstreams": act_up, "total_upstreams": len(manual_urls) + len(kept_auto), "raw_collected": raw_count, "total_scanned": len(unique_entries), "healthy_streams": len(healthy), "published_streams": len(final_norm), "high_bitrate_streams": hq_tot, "cctv_high_bitrate_streams": cctv_hq, "unique_channels": norm_ch, "subscription_url": sub_u, "epg": epg_meta, "categories": cats, "adult": {"healthy_streams": len(adult_h), "published_streams": len(final_adlt), "unique_channels": adlt_ch, "subscription_url": adlt_u}, "discovery": disc_meta, "upstream_fail_streaks": next_streaks, "epg_fail_streaks": next_epg_streaks}
    atomic_write_text(status_file, json.dumps(status, ensure_ascii=False, indent=2) + "\n")
    _update_readmes(root, status)
    print(f"upstreams={act_up}/{len(manual_urls) + len(kept_auto)} raw={raw_count} scanned={len(unique_entries)} healthy={len(healthy)} normal={len(final_norm)}({norm_ch}ch, hq={hq_tot}, cctv_hq={cctv_hq}) epg={epg_meta.get('programmes', 0)} adult={len(final_adlt)}({adlt_ch}ch)")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
