#!/usr/bin/env python3
"""7x24h IPTV source aggregator, prober, deduplicator, and packager.

Aggregates M3U and TXT playlists from:
1. Local seed.m3u
2. Curated URLs in upstream.txt
3. Optional GitHub repository discovery via GitHub Search API (--discover)

Probes streams concurrently (HTTP 2xx, non-empty, M3U8 sanity, TS null-packet
check), deduplicates by URL, groups & sorts by latency, and packages into a
single live.m3u (+ live.txt and status.json).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

USER_AGENT = "StreamTV-Aggregator/1.0"
TS_PACKET_SIZE = 188
TS_SYNC_BYTE = 0x47
TS_NULL_PID = 0x1FFF
DEFAULT_EPG_URL = "https://epg.51zmt.top:8000/e.xml,https://epg.112114.xyz/pp.xml.gz"


@dataclass
class ChannelEntry:
    name: str
    url: str
    group: str
    tvg_id: str = ""
    tvg_name: str = ""
    tvg_logo: str = ""
    latency_ms: int | None = None
    is_adult: bool = False
    source_url: str = ""
    source_urls: set[str] = field(default_factory=set)
    resolved_url: str = ""
    bitrate_kbps: int = 0
    height: int = 0
    fps: int = 0
    resolution: str = ""


_BITRATE_MBPS_RE = re.compile(r"(?:^|[^0-9a-z])(\d{1,2}(?:\.\d+)?)\s*m(?:bps)?(?:[^0-9a-z]|$)", flags=re.IGNORECASE)
_BITRATE_KBPS_RE = re.compile(r"(?:^|[^0-9])([2-9]\d{3}|[1-5]\d{4})\s*k(?:bps)?(?:[^0-9a-z]|$)", flags=re.IGNORECASE)
_FPS_RE = re.compile(r"(?:^|[^0-9])(50|60|100|120)\s*(?:fps|帧)", flags=re.IGNORECASE)


def infer_hint_quality(name: str, raw_url: str) -> tuple[int, int, int, str]:
    """Infer initial (bitrate_kbps, height, fps, resolution) hints from channel title, $label, and URL."""
    label = ""
    if "$" in raw_url:
        _, label = raw_url.split("$", 1)
    haystack = f"{name} {label} {raw_url}"
    upper = haystack.upper()

    height = 0
    resolution = ""
    kbps = 0
    fps = 0

    m_fps = _FPS_RE.search(haystack)
    if m_fps:
        fps = int(m_fps.group(1))

    title_and_label = f"{name} {label}"
    title_upper = title_and_label.upper()

    if re.search(r"(?:^|[^A-Z0-9])(?:8K|4320P|7680X4320)(?:[^A-Z0-9]|$)", title_upper):
        height, resolution, kbps = 4320, "7680x4320", 36000
    elif (
        re.search(r"(?:^|[^A-Z0-9])(?:4K|2160P|3840X2160|UHD)(?:[^A-Z0-9]|$)", title_upper)
        or "超高清" in title_and_label
        or re.search(r"(?:/4k|cctv4k|2160p)", raw_url, flags=re.IGNORECASE)
    ):
        height, resolution, kbps = 2160, "3840x2160", 18000
    elif (
        re.search(r"(?:^|[^A-Z0-9])(?:1080P|1080I|1920X1080|FHD|FULL ?HD|HEVC|H\.?265|HDR)(?:[^A-Z0-9]|$)", title_upper)
        or any(k in title_and_label for k in ("全高清", "超蓝光", "蓝光", "原画", "极清", "高码"))
        or re.search(r"(?:cctv\d+\+?hd|_hd\b|/1080p|8000|4500|/fhd)", raw_url, flags=re.IGNORECASE)
    ):
        height, resolution, kbps = 1080, "1920x1080", 4500
    elif re.search(r"(?:^|[^A-Z0-9])(?:720P|1280X720)(?:[^A-Z0-9]|$)", title_upper) or "高清" in title_and_label or "超清" in title_and_label:
        height, resolution, kbps = 720, "1280x720", 2200

    m_mbps = _BITRATE_MBPS_RE.search(f"{name} {label}")
    if m_mbps:
        parsed_kbps = int(float(m_mbps.group(1)) * 1000)
        if 1000 <= parsed_kbps <= 100000:
            kbps = max(kbps, parsed_kbps)
            if kbps >= 12000 and height < 2160:
                height, resolution = max(height, 1080), resolution or "1920x1080"
            elif kbps >= 3500 and height < 1080:
                height, resolution = 1080, "1920x1080"
    else:
        m_kbps = _BITRATE_KBPS_RE.search(haystack)
        if m_kbps:
            parsed_kbps = int(m_kbps.group(1))
            kbps = max(kbps, parsed_kbps)
            if kbps >= 3500 and height < 1080:
                height, resolution = 1080, "1920x1080"

    if fps >= 50 and kbps < 6000:
        kbps = max(kbps, 6000)
        if height < 1080:
            height, resolution = 1080, "1920x1080"

    return kbps, height, fps, resolution


def is_high_bitrate_entry(entry: ChannelEntry) -> bool:
    """True when stream is verified or declared >= 2.5 Mbps, >= 1080p, or >= 50fps."""
    return entry.bitrate_kbps >= 2500 or entry.height >= 1080 or entry.fps >= 50


_PRIVATE_HOST_RE = re.compile(
    r"^(?:localhost|0\.0\.0\.0|127\.\d+\.\d+\.\d+|10\.\d+\.\d+\.\d+|"
    r"192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+|"
    r"::1|fe80:.*)$",
    flags=re.IGNORECASE,
)


def normalize_stream_url(raw_url: str) -> str:
    """Strip TVBox $label suffix, URL fragments, default ports, and trailing slash."""
    u = raw_url.strip()
    if "$" in u:
        base_part, _ = u.split("$", 1)
        if base_part.startswith(("http://", "https://")):
            u = base_part.strip()
    try:
        sp = urllib.parse.urlsplit(u)
        netloc = sp.netloc
        if sp.scheme == "http" and netloc.endswith(":80"):
            netloc = netloc[:-3]
        elif sp.scheme == "https" and netloc.endswith(":443"):
            netloc = netloc[:-4]
        path = sp.path[:-1] if len(sp.path) > 1 and sp.path.endswith("/") else sp.path
        return urllib.parse.urlunsplit((sp.scheme.lower(), netloc, path, sp.query, ""))
    except Exception:  # noqa: BLE001
        return u


def is_invalid_or_private_stream(url: str) -> bool:
    """Reject loopback/LAN private addresses and non-HTTP(S) schemes before probing."""
    if not url.startswith(("http://", "https://")):
        return True
    try:
        host = (urllib.parse.urlsplit(url).hostname or "").strip("[]")
        if not host or _PRIVATE_HOST_RE.match(host):
            return True
    except Exception:  # noqa: BLE001
        return True
    return False


def canonicalize_upstream_url(url: str) -> str:
    """Unwrap gh-proxy wrappers and normalize GitHub refs/heads URLs to canonical raw URLs."""
    u = url.strip()
    for prefix in (
        "https://gh-proxy.com/",
        "https://gh-proxy.org/",
        "https://gh.bravetimes.cn/",
        "https://mirror.ghproxy.com/",
        "https://ghproxy.net/",
    ):
        if u.startswith(prefix):
            tail = u[len(prefix):]
            u = tail if tail.startswith("http") else f"https://{tail.lstrip('/')}"
    u = re.sub(
        r"^https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/refs/heads/([^/]+)/(.+)$",
        r"https://raw.githubusercontent.com/\1/\2/\3/\4",
        u,
    )
    jsd = re.match(
        r"^https?://(?:gcore|fastly|cdn)\.jsdelivr\.net/gh/([^/]+)/([^@]+)@([^/]+)/(.+)$",
        u,
    )
    if jsd:
        owner, repo, br, path = jsd.groups()
        u = f"https://raw.githubusercontent.com/{owner}/{repo}/{br}/{path}"
    return u


def _safe_iri_to_uri(url: str) -> str:
    """Percent-encode non-ASCII path/query characters for urllib.request."""
    try:
        sp = urllib.parse.urlsplit(url.strip())
        host = sp.hostname or ""
        if not host or any(ord(c) > 127 for c in host) or "," in url or "|" in url:
            return ""
        if host.lower() in ("example.com", "www.example.com"):
            return ""
        netloc = sp.netloc
        path = urllib.parse.quote(urllib.parse.unquote(sp.path), safe="/:@&+$,;-_.!~*'()")
        query = urllib.parse.quote(urllib.parse.unquote(sp.query), safe="=:&?/+$,;-_.!~*'()")
        return urllib.parse.urlunsplit((sp.scheme, netloc, path, query, ""))
    except Exception:  # noqa: BLE001
        return ""


def dedupe_upstream_urls(urls: list[str]) -> list[str]:
    """Deduplicate upstream URLs and drop .txt siblings when .m3u/.m3u8 of the same stem exists."""
    canon = list(
        dict.fromkeys(
            safe_u
            for u in urls
            if u.strip() and (safe_u := _safe_iri_to_uri(canonicalize_upstream_url(u)))
        )
    )
    m3u_stems = {
        u.rsplit(".", 1)[0].lower()
        for u in canon
        if u.lower().endswith((".m3u", ".m3u8"))
    }
    out: list[str] = []
    for u in canon:
        low = u.lower()
        fname = low.rsplit("/", 1)[-1]
        if "/radio/" in low or "radio" in fname or fname in ("fm.m3u", "fm.txt"):
            continue
        if low.endswith(".txt") and u.rsplit(".", 1)[0].lower() in m3u_stems:
            continue
        out.append(u)
    return out


def _hanzi_initial(ch: str) -> str:
    """Return Pinyin initial (a-z) for common simplified Chinese characters via GBK table."""
    if "a" <= ch <= "z" or "A" <= ch <= "Z":
        return ch.lower()
    if not ("\u4e00" <= ch <= "\u9fff"):
        return ""
    try:
        b = ch.encode("gbk")
    except UnicodeEncodeError:
        return ch
    if len(b) != 2:
        return ch
    code = b[0] * 256 + b[1]
    table = (
        (0xB0A1, "a"), (0xB0C5, "b"), (0xB2C1, "c"), (0xB4EE, "d"),
        (0xB6EA, "e"), (0xB7A2, "f"), (0xB8C1, "g"), (0xB9FE, "h"),
        (0xBBF7, "j"), (0xBFA6, "k"), (0xC0AC, "l"), (0xC2E8, "m"),
        (0xC4C3, "n"), (0xC5B6, "o"), (0xC5BE, "p"), (0xC6DA, "q"),
        (0xC8BB, "r"), (0xC8F6, "s"), (0xCBFA, "t"), (0xCDDA, "w"),
        (0xCEF4, "x"), (0xD1B9, "y"), (0xD4D1, "z"),
    )
    if code < 0xB0A1 or code > 0xD7F9:
        return ch
    initial = "a"
    for boundary, letter in table:
        if code >= boundary:
            initial = letter
        else:
            break
    return initial


def natural_pinyin_sort_key(name: str) -> tuple:
    """Sort key: numbers sorted numerically, Chinese text sorted by Pinyin initials."""
    cleaned = re.sub(
        r"\b(8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p)\b",
        " ",
        name,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"\[[^\]]*\]", " ", cleaned).strip()
    parts = re.split(r"(\d+)", cleaned)
    tokens: list[tuple[int, int | str]] = []
    for part in parts:
        if not part:
            continue
        if part.isdigit():
            tokens.append((0, int(part)))
        else:
            initials = "".join(_hanzi_initial(ch) for ch in part)
            if initials:
                tokens.append((1, initials))
    return (tuple(tokens), name.lower())


def normalize_name(name: str) -> str:
    trimmed = name.strip()
    if "伴音" in trimmed or "半音" in trimmed or "支持" in trimmed:
        return re.sub(r"[\s\-_.()\[\]]+", "", trimmed.lower())
    m_ultra = re.match(r"^cctv[\s\-_]*(4k|8k)(?:\b|$)", trimmed, flags=re.IGNORECASE)
    if m_ultra:
        return f"cctv{m_ultra.group(1).lower()}"
    cleaned = re.sub(
        r"(?:\[(?:2160|1080|720|576|480|360|240|s|hd|fhd|uhd|4k|8k)\]|\b(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr)\b)",
        " ",
        trimmed,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"(超高清|全高清|超蓝光|蓝光|超清|标清|高清|极清|原画)", " ", cleaned)
    cleaned = re.sub(r"\[[^\]]*\]", " ", cleaned)
    norm = re.sub(r"[\s\-_.()\[\]]+", "", cleaned.lower()) or trimmed.lower()
    if norm in ("cctv4美洲", "cctv4中文国际美洲"):
        return "cctv4america"
    if norm in ("cctv4欧洲", "cctv4中文国际欧洲"):
        return "cctv4europe"
    if norm in ("cctv4亚洲", "cctv4中文国际亚洲"):
        return "cctv4asia"
    m_cctv = _CCTV_LOGO_RE.match(norm)
    if m_cctv:
        return f"cctv{m_cctv.group(1)}"
    if norm.endswith("卫视台"):
        norm = norm[:-1]
    return norm


_AD_CN_WORDS = (
    "广告", "购物", "商城", "直播带货", "卖货", "淘宝", "拼多多", "京东购物",
    "微信号", "微信群", "公众号", "QQ群", "加群", "刷单", "兼职",
    "博彩", "棋牌", "新葡京", "威尼斯人", "太阳城", "彩票", "六合彩",
    "私服", "外挂", "代练", "招商", "加盟", "男科", "妇科",
    "防迷路", "永久地址", "最新地址", "备用网址", "试看频道", "测试频道",
    "温馨提示", "频道公告", "扫码", "联系客服",
)
_AD_URL_RE = re.compile(
    r"(taobao\.com|pinduoduo\.com|jd\.com/ad|guanggao|/ad/|/ads/|promo|banner)",
    flags=re.IGNORECASE,
)


def is_ad_entry(entry: ChannelEntry) -> bool:
    """Filter out advertisement, shopping, gambling, and spam/notice channels."""
    haystack = f"{entry.name} {entry.group}"
    if any(w in haystack for w in _AD_CN_WORDS):
        return True
    if _AD_URL_RE.search(entry.url):
        return True
    return False


_UNIFIED_LOGO_BASE = "https://cdn.jsdelivr.net/gh/fanmingming/live@main/tv"
_UNIFIED_LOGO_INDEX: dict[str, str] = {}
_CCTV_LOGO_RE = re.compile(r"^cctv(\d+\+?)(?:综合|财经|综艺|中文国际|体育赛事|体育|电影|国防军事|军事农业|电视剧|纪录|科教|戏曲|社会与法|新闻|少儿|音乐|奥林匹克|农业农村)?(?:频道|台)?$")


def _fetch_repo_blobs(
    full_name: str,
    branches: list[str],
    headers: dict[str, str] | None = None,
) -> tuple[str, list[tuple[str, int]]]:
    """Return (used_branch, [(path, size), ...]) using jsDelivr metadata API + GitHub Trees API fallback."""
    has_token = bool(headers and headers.get("Authorization"))
    for br in branches:
        # Prefer GitHub API when authenticated; prefer jsDelivr CDN metadata when unauthenticated (no 60/hr limit)
        order = ("gh", "jsd") if has_token else ("jsd", "gh")
        for backend in order:
            try:
                if backend == "jsd":
                    jsd_url = f"https://data.jsdelivr.com/v1/package/gh/{full_name}@{br}/flat"
                    data = json.loads(fetch_text(jsd_url, timeout=8.0))
                    files = data.get("files") or []
                    if files:
                        blobs = [(str(f.get("name", "")).lstrip("/"), int(f.get("size") or 2048)) for f in files]
                        return br, blobs
                else:
                    tree_url = f"https://api.github.com/repos/{full_name}/git/trees/{br}?recursive=1"
                    data = json.loads(fetch_text(tree_url, timeout=10.0, headers=headers))
                    tree = data.get("tree") or []
                    if tree:
                        blobs = [
                            (str(n.get("path") or ""), int(n.get("size") or 0))
                            for n in tree
                            if n.get("type") == "blob"
                        ]
                        return br, blobs
            except Exception:  # noqa: BLE001
                continue
    return branches[0], []


def load_unified_logo_index() -> dict[str, str]:
    """Fetch complete channel logo index from fanmingming/live tv/ directory."""
    global _UNIFIED_LOGO_INDEX
    if _UNIFIED_LOGO_INDEX:
        return _UNIFIED_LOGO_INDEX
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    _, blobs = _fetch_repo_blobs("fanmingming/live", ["main", "master"], headers=headers)
    mapping: dict[str, str] = {}
    for path, _ in blobs:
        if not path.startswith("tv/") or not path.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            continue
        filename = path[3:]
        stem = filename.rsplit(".", 1)[0]
        norm = normalize_name(stem)
        if norm and norm not in mapping:
            encoded = "/".join(urllib.parse.quote(p) for p in filename.split("/"))
            mapping[norm] = f"{_UNIFIED_LOGO_BASE}/{encoded}"
    if mapping:
        _UNIFIED_LOGO_INDEX = mapping
        print(f"[logo] loaded {len(mapping)} unified logos from fanmingming/live", flush=True)
    return _UNIFIED_LOGO_INDEX


def unified_logo_for(name: str) -> str:
    """Map channels (CCTV, provincial, municipal, overseas) to unified fanmingming/live CDN logo."""
    if "伴音" in name or "半音" in name or "支持" in name:
        return ""
    norm = normalize_name(name)
    if norm in _UNIFIED_LOGO_INDEX:
        return _UNIFIED_LOGO_INDEX[norm]
    if norm in ("cctv4k", "cctv8k"):
        return f"{_UNIFIED_LOGO_BASE}/{norm.upper()}.png"
    m = _CCTV_LOGO_RE.match(norm)
    if m:
        return f"{_UNIFIED_LOGO_BASE}/CCTV{m.group(1)}.png"
    if norm.startswith("cgtn"):
        return f"{_UNIFIED_LOGO_BASE}/CGTN.png"
    if "卫视" in norm and len(norm) <= 8:
        clean = norm[:-1] if norm.endswith("卫视台") else norm
        return f"{_UNIFIED_LOGO_BASE}/{urllib.parse.quote(clean)}.png"
    return ""


_ADULT_ASCII_RE = re.compile(
    r"(?:^|[^a-z0-9])(18\+|xxx|porn|nsfw|adult|hentai|erotic|jav|milf|sex|onlyfans|cam4|creampie|creampied|blowjob|handjob|threesome|cuckold|interracial|bigtits|bigdick|bigass|fetish|bdsm|pornstar|uncensored)(?:[^a-z0-9]|$)",
    flags=re.IGNORECASE,
)
_ADULT_SUBSTR_RE = re.compile(
    r"(adultiptv|redtraffic|mycamtv|chaturbate|stripchat|bongacams|onlyfans|pornhub|xvideos|redtube|brazzers|playboy|penthouse|fluxuslust|ddyunbo|ph[0-9a-f]{10,})",
    flags=re.IGNORECASE,
)
_ADULT_CN_WORDS = (
    "成人", "福利", "伦理", "午夜", "情色", "十八禁", "里番", "无码", "無碼", "有码", "有碼", "三级", "色情",
    "小屁孩", "🈲", "二本道", "三本道", "一本道", "松视", "潘多拉欧美", "粉红台", "惊艳台", "玩美台",
    "18岁", "18歲", "包皮", "屁股", "高潮", "自慰", "性爱", "性愛", "做爱", "做愛", "口交", "肛交",
    "巨乳", "大奶", "内射", "內射", "潮吹", "熟女", "乱伦", "亂倫", "调教", "調教", "女优", "女優",
    "麻豆", "糖心", "抖阴", "抖陰", "作弊秘书", "作弊秘書", "白妻", "娇小青少年", "嬌小青少年", "乱搞",
)


def is_adult_url(url: str) -> bool:
    """Detect whether an upstream playlist URL itself is dedicated to 18+ content."""
    return bool(_ADULT_SUBSTR_RE.search(url) or _ADULT_ASCII_RE.search(url))


def is_adult_entry(entry: ChannelEntry) -> bool:
    """Detect 18+ / adult channels by upstream flag, name, group, or URL so they stay isolated."""
    if entry.is_adult:
        return True
    haystack = f"{entry.name} {entry.group} {entry.url}"
    if any(w in haystack for w in _ADULT_CN_WORDS):
        return True
    return bool(_ADULT_SUBSTR_RE.search(haystack) or _ADULT_ASCII_RE.search(haystack))


def clean_channel_name(name: str) -> str:
    """Strip HD and resolution/codec tags and unify CCTV display names (e.g. CCTV-1..CCTV-17, CCTV-5+, CCTV-4K)."""
    trimmed = name.strip()
    m_ultra = re.match(r"^cctv[\s\-_]*(4k|8k)(?:\b|[\s\-_(（\[ultra超高清hd]*$)", trimmed, flags=re.IGNORECASE)
    if m_ultra and "伴音" not in trimmed and "半音" not in trimmed:
        return f"CCTV-{m_ultra.group(1).upper()}"
    cleaned = re.sub(
        r"[\(\[（【]\s*(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr|50fps|60fps|\d{1,2}m|s|\d{3,4})\s*[\)\]）】]",
        " ",
        trimmed,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"\b(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr|50fps|60fps)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"(超高清|全高清|超蓝光|蓝光|超清|标清|高清|极清|原画|高码率|高码)", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    cleaned = re.sub(r"[\s\-_]+$", "", cleaned).strip()
    if "伴音" not in cleaned and "半音" not in cleaned:
        norm_cand = re.sub(r"[\s\-_.()\[\]]+", "", cleaned.lower())
        m_num = _CCTV_LOGO_RE.match(norm_cand)
        if m_num:
            return f"CCTV-{m_num.group(1)}"
    return cleaned or trimmed


_CN_FRIENDLY_HINTS = ("mursor", "ottiptv", "miguvideo", "myalicdn", "jdshipin", "jsdelivr", "chinamobile", "cctv", "cztv")


def _quality_tier(entry: ChannelEntry) -> int:
    """0 = 4K/8K/12M+, 1 = 1080p50/5M+, 2 = FHD/2.5M+, 3 = 720p/1.2M+, 4 = SD/unknown."""
    if entry.height >= 2160 or entry.bitrate_kbps >= 12000:
        return 0
    if entry.bitrate_kbps >= 5000 or (entry.height >= 1080 and entry.fps >= 50):
        return 1
    if entry.bitrate_kbps >= 2500 or entry.height >= 1080:
        return 2
    if entry.bitrate_kbps >= 1200 or entry.height >= 720:
        return 3
    return 4


def _route_priority_key(entry: ChannelEntry) -> tuple[int, int, int, int, int, int]:
    """Prioritize smooth high-bitrate (4K/1080p50/8M+) & CN-friendly routes, then lowest latency."""
    parsed = urllib.parse.urlsplit(entry.url)
    host = parsed.hostname or ""
    is_ipv6 = 1 if ":" in host else 0
    low_url = entry.url.lower()
    cn_penalty = 0 if any(h in low_url for h in _CN_FRIENDLY_HINTS) or re.match(r"^\d+\.\d+\.\d+\.\d+$", host) else 1
    latency = entry.latency_ms if entry.latency_ms is not None else 999999
    sluggish = 1 if latency > 2400 else 0
    tier = _quality_tier(entry)
    # Keep IPv6 4K streams competitive for dedicated 4K channels while preferring IPv4 within same quality tier
    v6_penalty = 0 if tier == 0 else is_ipv6
    neg_bitrate_bucket = -(entry.bitrate_kbps // 400)
    return (sluggish, tier, v6_penalty, cn_penalty, neg_bitrate_bucket, latency)


def _package_subset(
    entries: list[ChannelEntry],
    *,
    max_per_channel: int,
    group_order: dict[str, int],
) -> tuple[list[ChannelEntry], int]:
    grouped: dict[str, list[ChannelEntry]] = {}
    for entry in entries:
        grouped.setdefault(normalize_name(entry.name), []).append(entry)

    final_entries: list[ChannelEntry] = []
    for key in sorted(grouped.keys()):
        routes = sorted(grouped[key], key=_route_priority_key)
        unified = unified_logo_for(routes[0].name)
        best_logo = unified
        if not best_logo:
            for r in routes:
                if not r.tvg_logo:
                    continue
                low = r.tvg_logo.lower()
                if "gitee.com" not in low and "imgur.com" not in low:
                    best_logo = r.tvg_logo
                    break
        is_cctv = routes[0].group == "央视频道" or key.startswith("cctv")
        cap = max(max_per_channel, 20) if is_cctv else max_per_channel
        picked = routes[:cap]
        if best_logo:
            for r in picked:
                if unified or not r.tvg_logo or "imgur.com" in r.tvg_logo.lower() or "gitee.com" in r.tvg_logo.lower():
                    r.tvg_logo = best_logo
        else:
            for r in picked:
                if r.tvg_logo and "imgur.com" in r.tvg_logo.lower():
                    r.tvg_logo = ""
        for r in picked:
            r.name = clean_channel_name(r.name)
            r.tvg_name = clean_channel_name(r.tvg_name or r.name)
        final_entries.extend(picked)

    def _is_tail(name: str) -> int:
        return 1 if ("伴音" in name or "半音" in name or "支持" in name) else 0

    final_entries.sort(
        key=lambda e: (
            group_order.get(e.group, 99),
            e.group,
            _is_tail(e.name),
            natural_pinyin_sort_key(normalize_name(e.name)),
        )
    )
    return final_entries, len(grouped)


def infer_group(name: str, existing: str) -> str:
    upper = name.upper()
    if "CCTV" in upper or "CGTN" in upper or "央视" in name:
        return "央视频道"
    if any(k in upper for k in ("4K", "8K", "UHD")) or "超高清" in name:
        return "4K/超高清"
    if "卫视" in name:
        return "卫视频道"
    if any(
        k in name
        for k in ("翡翠", "明珠", "凤凰", "香港", "澳门", "台湾", "东森", "中天", "纬来", "民视", "台视", "中视", "华视", "三立", "年代", "八大", "爱尔达", "无线")
    ) or any(k in upper for k in ("TVB", "VIUTV", "RTHK", "TVBS", "HOY")):
        return "港澳台频道"
    if any(k in name for k in ("少儿", "卡通", "动漫", "动画", "金鹰", "卡酷", "炫动", "优漫", "嘉佳", "哈哈")):
        return "少儿动画"
    if any(k in name for k in ("体育", "足球", "篮球", "高尔夫", "网球", "台球", "棋牌", "电竞", "赛事")):
        return "体育赛事"
    if any(k in name for k in ("影院", "剧场", "电影", "戏曲", "梨园", "动作", "喜剧", "经典", "家庭影")):
        return "影视剧场"
    if any(k in name for k in ("新闻", "财经", "资讯", "纪实", "探索", "科教", "法治", "军事", "国防")):
        return "新闻财经"
    if any(k in name for k in ("音乐", "综艺", "娱乐", "相声", "歌舞", "生活", "美食", "旅游")):
        return "音乐综艺"
    if any(
        k in upper
        for k in ("BBC", "CNN", "NHK", "KBS", "SBS", "MBC", "ARIRANG", "DW", "FRANCE", "JAZEERA", "BLOOMBERG", "CNA", "DISCOVERY", "NATGEO", "FOX", "HBO")
    ):
        return "国际频道"
    if any(
        k in name
        for k in (
            "北京", "上海", "天津", "重庆", "广东", "广州", "深圳", "珠江", "江苏", "南京", "浙江", "杭州",
            "山东", "青岛", "四川", "成都", "湖北", "武汉", "湖南", "长沙", "河南", "郑州", "河北",
            "辽宁", "沈阳", "吉林", "黑龙江", "陕西", "西安", "福建", "厦门", "江西", "安徽", "合肥",
            "云南", "贵州", "广西", "海南", "山西", "甘肃", "青海", "宁夏", "新疆", "西藏", "内蒙",
        )
    ):
        return "地方频道"
    if existing and existing.lower() not in ("undefined", "general", "未分组", ""):
        return existing
    return "其他频道"


GROUP_ORDER = {
    "央视频道": 0,
    "卫视频道": 1,
    "4K/超高清": 2,
    "影视剧场": 3,
    "体育赛事": 4,
    "少儿动画": 5,
    "新闻财经": 6,
    "音乐综艺": 7,
    "港澳台频道": 8,
    "地方频道": 9,
    "国际频道": 10,
    "其他频道": 11,
}

_ZH_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
_JA_CHAR_RE = re.compile(r"[\u3040-\u30ff]")
_KO_CHAR_RE = re.compile(r"[\uac00-\ud7af]")
_EN_GROUP_RE = re.compile(
    r"^(us|uk|gb|ca|au|nz|ie|sg)(?:_|$)|"
    r"^(News|Entertainment|Movies|Series|Sports|Music|Kids|Documentary|Comedy|Education|Lifestyle|"
    r"Business|Science|Culture|Religious|Shop|Auto|Travel|Cooking|Outdoor|Weather|Legislative|"
    r"Classic|Family|Animation)(?:;|$)",
    flags=re.IGNORECASE,
)


def classify_language(entry: ChannelEntry) -> str:
    """Classify a normal channel into zh / ja / ko / en / multi."""
    text = f"{entry.name} {entry.group}"
    if _JA_CHAR_RE.search(text) or re.search(
        r"(?:^|[^a-z])(jp|jpn|japan|nhk|fuji|asahi|tv tokyo)(?:[^a-z]|$)",
        text,
        flags=re.IGNORECASE,
    ):
        return "ja"
    if _KO_CHAR_RE.search(text) or re.search(
        r"(?:^|[^a-z])(kr|kor|korea|kbs|sbs|mbc|jtbc|tvn|arirang|韩国)(?:[^a-z]|$)",
        text,
        flags=re.IGNORECASE,
    ):
        return "ko"
    if _ZH_CHAR_RE.search(text) or entry.group in GROUP_ORDER and entry.group != "国际频道":
        return "zh"
    if _EN_GROUP_RE.match(entry.group.strip()):
        return "en"
    if entry.group.startswith(("cn_", "tw_", "hk_")):
        return "zh"
    if re.search(
        r"(?:^|[^a-z])(bbc|cnn|cnbc|bloomberg|fox|hbo|espn|discovery|natgeo|english)(?:[^a-z]|$)",
        text,
        flags=re.IGNORECASE,
    ):
        return "en"
    return "multi"


def classify_cn_bucket(entry: ChannelEntry) -> str:
    """Split Chinese channels into cctv / local / third."""
    upper = entry.name.upper()
    if entry.group == "央视频道" or any(
        k in upper for k in ("CCTV", "CGTN", "风云", "兵器", "怀旧剧场", "第一剧场", "世界地理", "文化精品")
    ):
        return "cctv"
    if entry.group in ("卫视频道", "地方频道") or "卫视" in entry.name:
        return "local"
    return "third"


def write_categorized_playlists(
    root: Path,
    entries: list[ChannelEntry],
    *,
    repo: str,
    branch: str,
) -> dict[str, dict[str, object]]:
    """Write language-based and domestic split playlists under playlists/."""
    out_dir = root / "playlists"
    out_dir.mkdir(parents=True, exist_ok=True)

    buckets: dict[str, list[ChannelEntry]] = {
        "zh": [],
        "en": [],
        "ja": [],
        "ko": [],
        "multi": [],
        "cn": [],
        "cn_ipv4": [],
        "cn_hq": [],
        "cn_cctv": [],
        "cn_local": [],
        "cn_third": [],
    }
    cn_blocked_hosts = ("youtube.com", "youtu.be", "twitch.tv", "pluto.tv", "samsungtvplus")
    for e in entries:
        lang = classify_language(e)
        buckets[lang].append(e)
        if lang == "zh":
            low_u = e.url.lower()
            if any(bh in low_u for bh in cn_blocked_hosts):
                continue
            buckets["cn"].append(e)
            host = urllib.parse.urlsplit(e.url).hostname or ""
            if ":" not in host:
                buckets["cn_ipv4"].append(e)
            if is_high_bitrate_entry(e):
                buckets["cn_hq"].append(e)
            buckets[f"cn_{classify_cn_bucket(e)}"].append(e)

    stats: dict[str, dict[str, object]] = {}
    for key, subset in buckets.items():
        m3u_url = f"https://gcore.jsdelivr.net/gh/{repo}@{branch}/playlists/{key}.m3u"
        (out_dir / f"{key}.m3u").write_text(
            render_m3u(subset, sub_url=m3u_url), encoding="utf-8"
        )
        (out_dir / f"{key}.txt").write_text(render_txt(subset), encoding="utf-8")
        stats[key] = {
            "streams": len(subset),
            "subscription_url": m3u_url,
        }
    return stats


def _extract_attr(line: str, key: str) -> str:
    m = re.search(rf'{re.escape(key)}="([^"]*)"', line, flags=re.IGNORECASE)
    return m.group(1).strip() if m else ""


def parse_playlist(text: str) -> list[ChannelEntry]:
    entries: list[ChannelEntry] = []
    if "#EXTINF" in text:
        pending_line: str | None = None
        for raw in text.splitlines():
            line = raw.strip()
            if not line:
                continue
            if line.startswith("#EXTINF"):
                pending_line = line
            elif line.startswith("#"):
                continue
            elif pending_line is not None and line.startswith(("http://", "https://")):
                norm_u = normalize_stream_url(line)
                name = pending_line.split(",", 1)[-1].strip() or norm_u
                group = infer_group(name, _extract_attr(pending_line, "group-title"))
                kbps, height, fps, res = infer_hint_quality(name, f"{pending_line} {line}")
                x_br = _extract_attr(pending_line, "x-bitrate")
                if x_br and x_br.lower().endswith("kbps") and x_br[:-4].isdigit():
                    kbps = max(kbps, int(x_br[:-4]))
                x_res = _extract_attr(pending_line, "x-resolution")
                if x_res and "x" in x_res:
                    res = x_res
                    try:
                        height = max(height, int(x_res.lower().split("x", 1)[1]))
                    except ValueError:
                        pass
                entries.append(
                    ChannelEntry(
                        name=name,
                        url=norm_u,
                        group=group,
                        tvg_id=_extract_attr(pending_line, "tvg-id"),
                        tvg_name=_extract_attr(pending_line, "tvg-name") or name,
                        tvg_logo=_extract_attr(pending_line, "tvg-logo"),
                        bitrate_kbps=kbps,
                        height=height,
                        fps=fps,
                        resolution=res,
                    )
                )
                pending_line = None
        return entries

    # TXT format: `Group,#genre#` and `Name,URL`
    current_group = "其他频道"
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "," not in line:
            continue
        left, right = line.split(",", 1)
        left = left.strip()
        right = right.strip()
        if right == "#genre#":
            current_group = left or "其他频道"
            continue
        if right.startswith(("http://", "https://")):
            for candidate_url in right.split("#"):
                u = normalize_stream_url(candidate_url)
                if u.startswith(("http://", "https://")):
                    kbps, height, fps, res = infer_hint_quality(left, candidate_url)
                    entries.append(
                        ChannelEntry(
                            name=left,
                            url=u,
                            group=infer_group(left, current_group),
                            tvg_name=left,
                            bitrate_kbps=kbps,
                            height=height,
                            fps=fps,
                            resolution=res,
                        )
                    )
    return entries


def _mirror_candidates(url: str) -> list[str]:
    m = re.match(
        r"^https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$",
        url,
    )
    if not m:
        return [url]
    owner, repo, br, path = m.groups()
    mirrors = [
        f"https://gcore.jsdelivr.net/gh/{owner}/{repo}@{br}/{path}",
        f"https://fastly.jsdelivr.net/gh/{owner}/{repo}@{br}/{path}",
        f"https://cdn.jsdelivr.net/gh/{owner}/{repo}@{br}/{path}",
    ]
    if os.environ.get("GITHUB_ACTIONS"):
        return [url, *mirrors]
    return [*mirrors, url]


def _read_bounded(resp, max_bytes: int, deadline: float) -> bytes:
    """Read up to max_bytes in small chunks while enforcing a hard wall-clock deadline."""
    chunks: list[bytes] = []
    total = 0
    while total < max_bytes:
        if time.monotonic() > deadline:
            raise TimeoutError("wall-clock read deadline exceeded")
        piece = resp.read(min(4096, max_bytes - total))
        if not piece:
            break
        chunks.append(piece)
        total += len(piece)
    return b"".join(chunks)


def fetch_text(
    url: str,
    timeout: float = 10.0,
    headers: dict[str, str] | None = None,
    max_bytes: int = 12 * 1024 * 1024,
) -> str:
    req_headers = {"User-Agent": USER_AGENT, "Connection": "close"}
    if headers:
        req_headers.update(headers)
    last_err: Exception | None = None
    for candidate in _mirror_candidates(url):
        try:
            deadline = time.monotonic() + timeout * 2.0
            req = urllib.request.Request(candidate, headers=req_headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                ct = (resp.headers.get("Content-Type") or "").lower()
                if ct.startswith(("video/", "image/", "audio/mp", "audio/aac")):
                    raise ValueError(f"skip binary media content-type: {ct}")
                raw = _read_bounded(resp, max_bytes, deadline)
            try:
                return raw.decode("utf-8")
            except UnicodeDecodeError:
                return raw.decode("gbk", errors="replace")
        except Exception as exc:  # noqa: BLE001
            last_err = exc
    if last_err is not None:
        raise last_err
    raise RuntimeError(f"Failed to fetch {url}")


DISCOVERY_MARKER = "# --- Auto-discovered GitHub IPTV sources ---"
DISCOVERY_QUERIES = (
    "iptv 直播源 in:name,description,readme",
    "iptv m3u in:name,description,readme",
    "iptv m3u cn in:name,description",
    "iptv-api in:name,description",
    "iptv ipv4 ipv6 m3u txt in:name,description",
    "tvbox live m3u in:name,description,readme",
    "m3u8 live tv streams in:name,description",
    "free tv iptv m3u in:name,description",
    "japan korea iptv m3u in:name,description,readme",
    "jp iptv m3u8 in:name,description,readme",
    "kr iptv m3u8 in:name,description,readme",
    "iptv-org in:name,description",
)
WEB_SEARCH_QUERIES = (
    "iptv m3u8 直播源",
    "iptv playlist m3u github",
    "tvbox live.txt 直播源",
    "free iptv m3u8 streams",
    "日本 テレビ m3u8 iptv",
    "한국 TV m3u8 iptv",
)


def _is_playlist_candidate(path: str, size: int) -> bool:
    if size < 200 or size > 5 * 1024 * 1024:
        return False
    lower = path.lower()
    if not lower.endswith((".m3u", ".m3u8", ".txt")):
        return False
    blocked = (
        "readme",
        "license",
        "requirements",
        "changelog",
        "contributing",
        "package",
        "tsconfig",
        ".github/",
        "node_modules/",
        "test/",
        "tests/",
        "doc/",
        "docs/",
    )
    return not any(token in lower for token in blocked)


def extract_playlist_links(text: str, base_url: str) -> list[str]:
    """Extract .m3u / .m3u8 / .txt playlist links from HTML/Markdown forum or index pages."""
    found: list[str] = []
    for match in re.findall(r'https?://[^\s"\'<>()]+\.(?:m3u8?|txt)', text, flags=re.IGNORECASE):
        found.append(match.strip())
    for rel in re.findall(r'href=["\']([^"\']+\.(?:m3u8?|txt))["\']', text, flags=re.IGNORECASE):
        if not rel.startswith(("http://", "https://")):
            found.append(urllib.parse.urljoin(base_url, rel))
    return list(dict.fromkeys(found))


def is_curated_source(entries: list[ChannelEntry], *, sample_size: int = 12, min_ok: int = 2) -> bool:
    """精选准入：至少 10 个频道，且抽检可用率达标才写入 upstream.txt。"""
    if len(entries) < 10:
        return False
    step = max(1, len(entries) // sample_size)
    sample = entries[::step][:sample_size]
    ok_count = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(12, len(sample))) as pool:
        for _, ok in pool.map(lambda e: probe_stream(e, 4.0), sample):
            if ok:
                ok_count += 1
    return ok_count >= min_ok


def _extract_github_repos(text: str) -> list[str]:
    repos: list[str] = []
    for owner, repo in re.findall(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)", text):
        repo = repo.removesuffix(".git")
        if owner.lower() in ("topics", "search", "explore", "orgs", "settings", "features", "marketplace"):
            continue
        if repo.lower() in ("issues", "pulls", "actions", "wiki", "releases", "blob", "tree"):
            continue
        repos.append(f"{owner}/{repo}")
    return list(dict.fromkeys(repos))


def discover_external_index_pages(pages: list[str], *, max_pages: int = 30, max_links: int = 150) -> tuple[list[str], list[str]]:
    """Crawl non-GitHub forums, index pages, and web directories (2-hop) for playlist links & GitHub repos."""
    found_playlists: list[str] = []
    found_repos: list[str] = []
    visited: set[str] = set()
    queue: list[tuple[str, int]] = [(p, 0) for p in pages]

    while queue and len(visited) < max_pages and len(found_playlists) < max_links:
        page, depth = queue.pop(0)
        if page in visited:
            continue
        visited.add(page)
        try:
            text = fetch_text(page, timeout=10.0)
            if "#EXTINF" in text or ",#genre#" in text:
                found_playlists.append(page)
                continue
            found_playlists.extend(extract_playlist_links(text, page)[:20])
            found_repos.extend(_extract_github_repos(text))
            if depth == 0:
                # 1-hop follow sub-pages that look like IPTV/live/playlist directories
                for sub in re.findall(r'href=["\'](https?://[^"\'#\s]+)["\']', text, flags=re.IGNORECASE):
                    low = sub.lower()
                    if any(k in low for k in ("iptv", "m3u", "live", "tv", "playlist", "zhibo")) and not low.endswith((".png", ".jpg", ".css", ".js", ".ico", ".svg")):
                        if sub not in visited and len(queue) < max_pages:
                            queue.append((sub, 1))
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] index page skip {page}: {exc}")
    return list(dict.fromkeys(found_playlists))[:max_links], list(dict.fromkeys(found_repos))


def discover_web_sources(*, max_results_per_query: int = 12) -> tuple[list[str], list[str], list[str]]:
    """Search the open web (DuckDuckGo HTML + GitHub Topics) for IPTV playlists, index pages, and repos."""
    playlists: list[str] = []
    index_pages: list[str] = []
    repos: list[str] = []
    browser_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    }

    for topic_url in ("https://github.com/topics/iptv", "https://github.com/topics/m3u", "https://github.com/topics/iptv-channels"):
        try:
            html = fetch_text(topic_url, timeout=10.0, headers=browser_headers)
            repos.extend(_extract_github_repos(html)[:20])
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] topic crawl skip {topic_url}: {exc}")

    for q in WEB_SEARCH_QUERIES:
        search_url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(q)}"
        try:
            html = fetch_text(search_url, timeout=10.0, headers=browser_headers)
            raw_links = re.findall(r'uddg=([^&"\'>]+)', html)
            decoded_links = [urllib.parse.unquote(u) for u in raw_links]
            decoded_links.extend(re.findall(r'https?://[^\s"\'<>()]+\.(?:m3u8?|txt)', html, flags=re.IGNORECASE))
            count = 0
            for link in dict.fromkeys(decoded_links):
                if not link.startswith(("http://", "https://")):
                    continue
                low = link.lower()
                if any(b in low for b in ("duckduckgo.com", "google.com", "bing.com", "youtube.com", "bilibili.com")):
                    continue
                if low.endswith((".m3u", ".m3u8", ".txt")):
                    playlists.append(link)
                elif "github.com/" in low:
                    repos.extend(_extract_github_repos(link))
                else:
                    index_pages.append(link)
                count += 1
                if count >= max_results_per_query:
                    break
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] web search skip ({q}): {exc}")

    return list(dict.fromkeys(playlists)), list(dict.fromkeys(index_pages)), list(dict.fromkeys(repos))


CURATED_GITHUB_REPOS = (
    "Hawaiine/Oasisic-IPTV",
    "yifoo/autoiptv",
    "yuanzl77/IPTV",
    "suxuang/myIPTV",
    "vbskycn/iptv",
    "fanmingming/live",
    "Guovin/iptv-api",
    "joevess/IPTV",
    "ssili126/tv",
    "YanG-1989/m3u",
    "BurningC4/Chinese-IPTV",
    "YueChan/Live",
    "Meroser/IPTV",
    "Kimentanm/aptv",
    "CCSH/IPTV",
    "lqtv/lqtv.github.io",
    "akiralereal/iptv",
    "2010dainifei/IPTV",
    "walke2019/MYIPTV",
    "lzp1314/hd-iptv",
    "zwc456baby/iptv_alive",
    "suijiafeng/iptv-aggregator",
    "iptv-org/iptv",
    "Free-TV/IPTV",
)


def discover_github_playlists(
    *,
    own_repo: str,
    extra_repos: list[str] | None = None,
    max_repos_per_query: int = 10,
    max_files_per_repo: int = 5,
    max_total: int = 150,
) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    seen_repos: set[str] = {own_repo.lower()}
    candidates: list[str] = []
    lock = threading.Lock()

    def _scan_repo(full_name: str, branch: str | None = None) -> None:
        if not full_name:
            return
        with lock:
            if full_name.lower() in seen_repos or len(candidates) >= max_total:
                return
            seen_repos.add(full_name.lower())
        branches = [branch] if branch else ["main", "master"]
        used_branch, blobs = _fetch_repo_blobs(full_name, branches, headers=headers)
        if not blobs:
            return
        picked = 0
        readme_path = ""
        local_found: list[str] = []
        # Prefer CCTV / 4K / China playlist filenames first within each repository
        sorted_blobs = sorted(
            blobs,
            key=lambda item: (
                0 if any(k in item[0].lower() for k in ("cctv", "4k", "china", "cn", "ipv4", "live", "iptv")) else 1,
                item[0],
            ),
        )
        for path, size in sorted_blobs:
            if not readme_path and path.lower() in ("readme.md", "readme.zh-cn.md"):
                readme_path = path
            if not _is_playlist_candidate(path, size):
                continue
            encoded_path = "/".join(urllib.parse.quote(part) for part in path.split("/"))
            local_found.append(f"https://raw.githubusercontent.com/{full_name}/{used_branch}/{encoded_path}")
            picked += 1
            if picked >= max_files_per_repo:
                break
        if readme_path:
            try:
                readme_url = f"https://raw.githubusercontent.com/{full_name}/{used_branch}/{readme_path}"
                readme_text = fetch_text(readme_url, timeout=8.0)
                for ext_link in extract_playlist_links(readme_text, readme_url)[:4]:
                    if ext_link not in local_found:
                        local_found.append(ext_link)
            except Exception:  # noqa: BLE001
                pass
        if local_found:
            with lock:
                for u in local_found:
                    if len(candidates) >= max_total:
                        break
                    if u not in candidates:
                        candidates.append(u)

    initial_repos = list(dict.fromkeys([*CURATED_GITHUB_REPOS, *(extra_repos or [])]))
    if initial_repos:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(_scan_repo, initial_repos))

    discovered_repos: list[tuple[str, str]] = []
    for q in DISCOVERY_QUERIES:
        if len(candidates) >= max_total:
            break
        query = urllib.parse.quote(q)
        api_url = (
            f"https://api.github.com/search/repositories"
            f"?q={query}&sort=updated&order=desc&per_page={max_repos_per_query}"
        )
        try:
            payload = json.loads(fetch_text(api_url, timeout=10.0, headers=headers))
            for repo in payload.get("items", []):
                full_name = repo.get("full_name") or ""
                branch = repo.get("default_branch") or "main"
                if full_name:
                    discovered_repos.append((full_name, branch))
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] GitHub search failed ({q}): {exc}")

    # Optional authenticated GitHub Code Search for public M3U playlists
    if token and len(candidates) < max_total:
        for cq in ("EXTINF extension:m3u", "tvg-name CCTV extension:m3u"):
            code_url = f"https://api.github.com/search/code?q={urllib.parse.quote(cq)}&per_page=15"
            try:
                payload = json.loads(fetch_text(code_url, timeout=10.0, headers=headers))
                for item in payload.get("items", []):
                    repo_info = item.get("repository") or {}
                    full_name = repo_info.get("full_name") or ""
                    path = item.get("path") or ""
                    if not full_name or full_name.lower() == own_repo.lower() or not path:
                        continue
                    branch = repo_info.get("default_branch") or "main"
                    encoded_path = "/".join(urllib.parse.quote(p) for p in path.split("/"))
                    raw_u = f"https://raw.githubusercontent.com/{full_name}/{branch}/{encoded_path}"
                    with lock:
                        if raw_u not in candidates and len(candidates) < max_total:
                            candidates.append(raw_u)
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] GitHub code search skipped ({cq}): {exc}")

    if discovered_repos and len(candidates) < max_total:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            futures = [pool.submit(_scan_repo, fn, br) for fn, br in discovered_repos]
            concurrent.futures.wait(futures, timeout=45.0)

    return dedupe_upstream_urls(candidates)


def load_upstream_sections(upstream_file: Path) -> tuple[list[str], list[str]]:
    manual: list[str] = []
    auto: list[str] = []
    in_auto = False
    if not upstream_file.exists():
        return manual, auto
    for raw in upstream_file.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if line == DISCOVERY_MARKER:
            in_auto = True
            continue
        if not line or line.startswith("#"):
            continue
        (auto if in_auto else manual).append(line)
    clean_manual = dedupe_upstream_urls(manual)
    manual_set = set(clean_manual)
    clean_auto = [u for u in dedupe_upstream_urls(auto) if u not in manual_set]
    return clean_manual, clean_auto


def save_upstream_sections(upstream_file: Path, manual: list[str], auto: list[str]) -> None:
    clean_manual = dedupe_upstream_urls(manual)
    manual_set = set(clean_manual)
    clean_auto = [u for u in dedupe_upstream_urls(auto) if u not in manual_set]
    lines = ["# 每行一个上游直播源地址（支持 M3U / M3U8 / TXT 格式，# 开头为注释）"]
    lines.extend(clean_manual)
    if clean_auto:
        lines.append("")
        lines.append(DISCOVERY_MARKER)
        lines.extend(clean_auto)
    upstream_file.write_text("\n".join(lines) + "\n", encoding="utf-8")


def has_non_null_ts_packet(data: bytes) -> bool:
    idx = data.find(bytes([TS_SYNC_BYTE]))
    if idx < 0:
        return True
    checked = 0
    while idx + TS_PACKET_SIZE <= len(data) and checked < 16:
        if data[idx] != TS_SYNC_BYTE:
            idx = data.find(bytes([TS_SYNC_BYTE]), idx + 1)
            if idx < 0:
                break
            continue
        pid = ((data[idx + 1] & 0x1F) << 8) | data[idx + 2]
        if pid != TS_NULL_PID:
            return True
        checked += 1
        idx += TS_PACKET_SIZE
    return checked == 0


_STREAM_BW_RE = re.compile(r"(?:AVERAGE-BANDWIDTH|BANDWIDTH)=(\d+)", flags=re.IGNORECASE)
_STREAM_RES_RE = re.compile(r"RESOLUTION=(\d+)x(\d+)", flags=re.IGNORECASE)
_STREAM_FPS_RE = re.compile(r"FRAME-RATE=([\d.]+)", flags=re.IGNORECASE)
_EXTINF_DUR_RE = re.compile(r"#EXTINF:\s*([\d.]+)", flags=re.IGNORECASE)


def _select_best_hls_target(
    m3u8_text: str, base_url: str
) -> tuple[str | None, float, int, int, int, str]:
    """Select the highest-bitrate variant (for Master Playlists) or live segment + duration (for Media Playlists).

    Returns (target_url, seg_duration_s, kbps, height, fps, resolution).
    """
    lines = [raw.strip() for raw in m3u8_text.splitlines() if raw.strip()]
    variants: list[tuple[int, int, int, str, str]] = []
    pending_inf: str | None = None
    pending_dur: float = 0.0
    media_segments: list[tuple[str, float]] = []

    for line in lines:
        if line.upper().startswith("#EXT-X-STREAM-INF:"):
            pending_inf = line
            continue
        if line.upper().startswith("#EXTINF:"):
            m_dur = _EXTINF_DUR_RE.match(line)
            pending_dur = float(m_dur.group(1)) if m_dur else 0.0
            continue
        if line.startswith("#"):
            continue

        resolved = urllib.parse.urljoin(base_url, line)
        if pending_inf is not None:
            bws = [int(x) for x in _STREAM_BW_RE.findall(pending_inf)]
            bw_bps = max(bws) if bws else 0
            kbps = bw_bps // 1000
            m_res = _STREAM_RES_RE.search(pending_inf)
            w, h = (int(m_res.group(1)), int(m_res.group(2))) if m_res else (0, 0)
            res_str = f"{w}x{h}" if w and h else ""
            m_fps = _STREAM_FPS_RE.search(pending_inf)
            fps = int(round(float(m_fps.group(1)))) if m_fps else 0
            variants.append((h, kbps, fps, res_str, resolved))
            pending_inf = None
        else:
            media_segments.append((resolved, pending_dur))
            pending_dur = 0.0

    if variants:
        variants.sort(key=lambda v: (v[0], v[1], v[2]), reverse=True)
        best_h, best_kbps, best_fps, best_res, best_url = variants[0]
        return best_url, 0.0, best_kbps, best_h, best_fps, best_res

    if media_segments:
        # Pick a recent live segment (second-to-last if >=2 so it's fully written on CDN)
        seg_url, seg_dur = media_segments[-2] if len(media_segments) >= 2 else media_segments[0]
        return seg_url, seg_dur, 0, 0, 0, ""

    return None, 0.0, 0, 0, 0, ""


def _estimate_segment_kbps(resp, seg_duration: float) -> int:
    """Compute exact encoded bitrate (kbps) from HTTP Content-Length / EXTINF segment duration."""
    if seg_duration < 0.4:
        return 0
    cl_raw = resp.headers.get("Content-Length") or ""
    if not cl_raw.isdigit():
        return 0
    content_len = int(cl_raw)
    if content_len < 4096:
        return 0
    kbps = int((content_len * 8) / (seg_duration * 1000.0))
    return kbps if 120 <= kbps <= 120_000 else 0


def _ts_has_hevc(data: bytes) -> bool:
    """Detect HEVC/H.265 stream descriptor (0x24) in MPEG-TS PMT packets."""
    idx = data.find(bytes([TS_SYNC_BYTE]))
    checked = 0
    while 0 <= idx <= len(data) - TS_PACKET_SIZE and checked < 32:
        pkt = data[idx : idx + TS_PACKET_SIZE]
        if pkt[0] == TS_SYNC_BYTE and (b"\x24\xe0" in pkt or b"\x24\xe1" in pkt):
            return True
        idx += TS_PACKET_SIZE
        checked += 1
    return False


def _verify_media_payload(data: bytes, content_type: str) -> bool:
    if not data or len(data) < 2048:
        return False
    low_ct = content_type.lower()
    if "html" in low_ct or data.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
        return False
    if data[0] == TS_SYNC_BYTE and len(data) >= TS_PACKET_SIZE * 2:
        return has_non_null_ts_packet(data)
    return True


_HOST_STATS: dict[str, list[int]] = {}
_HOST_LOCK = threading.Lock()


def _record_host_result(host: str, ok: bool) -> None:
    if not host:
        return
    with _HOST_LOCK:
        stat = _HOST_STATS.get(host)
        if stat is None:
            _HOST_STATS[host] = [1, 0] if ok else [0, 1]
        elif ok:
            stat[0] += 1
        else:
            stat[1] += 1


def _is_dead_host(host: str) -> bool:
    """Fast-fail only blackholed/offline servers with >=25 TCP/DNS failures and 0 HTTP responses."""
    if not host:
        return False
    with _HOST_LOCK:
        stat = _HOST_STATS.get(host)
        return bool(stat and stat[0] == 0 and stat[1] >= 25)


def probe_stream(entry: ChannelEntry, timeout: float) -> tuple[ChannelEntry, bool]:
    if "[not 24/7]" in entry.name.lower() or "[geo-blocked]" in entry.name.lower():
        return entry, False
    safe_url = _safe_iri_to_uri(entry.url)
    if not safe_url:
        return entry, False
    host = urllib.parse.urlsplit(safe_url).netloc.lower()
    if _is_dead_host(host):
        return entry, False
    started = time.monotonic()
    deadline = started + timeout * 2.2
    probe_headers = {"User-Agent": USER_AGENT, "Connection": "close"}
    req = urllib.request.Request(safe_url, headers=probe_headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            _record_host_result(host, True)
            if not (200 <= resp.status < 300):
                return entry, False
            t0 = time.monotonic()
            chunk = _read_bounded(resp, 16384, deadline)
            dt0 = max(0.005, time.monotonic() - t0)
            if not chunk:
                return entry, False
            content_type = (resp.headers.get("Content-Type") or "").lower()
            if "html" in content_type and b"#EXTM3U" not in chunk:
                return entry, False
            if b"#EXTM3U" in chunk:
                text = chunk.decode("utf-8", errors="ignore")
                target, seg_dur, m_kbps, m_h, m_fps, m_res = _select_best_hls_target(
                    text, resp.geturl() or safe_url
                )
                if m_kbps > entry.bitrate_kbps:
                    entry.bitrate_kbps = m_kbps
                if m_h > entry.height:
                    entry.height = m_h
                if m_fps > entry.fps:
                    entry.fps = m_fps
                if m_res:
                    entry.resolution = m_res

                safe_target = _safe_iri_to_uri(target) if target else ""
                if not safe_target or time.monotonic() > deadline:
                    return entry, False
                seg_req = urllib.request.Request(safe_target, headers=probe_headers)
                with urllib.request.urlopen(seg_req, timeout=timeout) as seg_resp:
                    if not (200 <= seg_resp.status < 300):
                        return entry, False
                    seg_chunk = _read_bounded(seg_resp, 12288, deadline)
                    if not seg_chunk:
                        return entry, False
                    seg_ct = seg_resp.headers.get("Content-Type") or ""
                    if b"#EXTM3U" in seg_chunk:
                        # Master playlist -> follow 1 hop into highest-bitrate media segment
                        sub_target, sub_dur, s_kbps, s_h, s_fps, s_res = _select_best_hls_target(
                            seg_chunk.decode("utf-8", errors="ignore"),
                            seg_resp.geturl() or safe_target,
                        )
                        if s_kbps > entry.bitrate_kbps:
                            entry.bitrate_kbps = s_kbps
                        if s_h > entry.height:
                            entry.height = s_h
                        if s_fps > entry.fps:
                            entry.fps = s_fps
                        if s_res and not entry.resolution:
                            entry.resolution = s_res
                        safe_sub = _safe_iri_to_uri(sub_target) if sub_target else ""
                        if not safe_sub or time.monotonic() > deadline:
                            return entry, False
                        m_req = urllib.request.Request(safe_sub, headers=probe_headers)
                        with urllib.request.urlopen(m_req, timeout=timeout) as m_resp:
                            if not (200 <= m_resp.status < 300):
                                return entry, False
                            m_chunk = _read_bounded(m_resp, 12288, deadline)
                            if not _verify_media_payload(m_chunk, m_resp.headers.get("Content-Type") or ""):
                                return entry, False
                            est_kbps = _estimate_segment_kbps(m_resp, sub_dur)
                            if est_kbps > entry.bitrate_kbps:
                                entry.bitrate_kbps = est_kbps
                            if _ts_has_hevc(m_chunk) and entry.height < 1080:
                                entry.height = 1080
                                entry.resolution = entry.resolution or "1920x1080"
                    else:
                        if not _verify_media_payload(seg_chunk, seg_ct):
                            return entry, False
                        est_kbps = _estimate_segment_kbps(seg_resp, seg_dur)
                        if est_kbps > entry.bitrate_kbps:
                            entry.bitrate_kbps = est_kbps
                        if _ts_has_hevc(seg_chunk) and entry.height < 1080:
                            entry.height = 1080
                            entry.resolution = entry.resolution or "1920x1080"
            else:
                if not has_non_null_ts_packet(chunk):
                    return entry, False
                if _ts_has_hevc(chunk):
                    entry.bitrate_kbps = max(entry.bitrate_kbps, 6500)
                    if entry.height < 1080:
                        entry.height = 1080
                        entry.resolution = entry.resolution or "1920x1080"
                elif len(chunk) >= 16384 and dt0 < 0.08 and entry.bitrate_kbps == 0:
                    # Fast burst raw MPEG-TS stream (e.g. operator unicast/multicast proxy)
                    entry.bitrate_kbps = 3200
            if entry.bitrate_kbps >= 18000 and entry.height < 2160:
                entry.height = 2160
                entry.resolution = entry.resolution or "3840x2160"
            elif entry.bitrate_kbps >= 3500 and entry.height < 1080:
                entry.height = 1080
                entry.resolution = entry.resolution or "1920x1080"
            elif entry.bitrate_kbps >= 2000 and entry.height == 0:
                entry.height = 720
                entry.resolution = entry.resolution or "1280x720"
            entry.resolved_url = normalize_stream_url(resp.geturl() or safe_url)
            entry.latency_ms = int((time.monotonic() - started) * 1000)
            return entry, True
    except urllib.error.HTTPError:
        # HTTP 4xx/5xx means the host/CDN responded quickly; do NOT mark shared CDN as dead!
        _record_host_result(host, True)
        return entry, False
    except Exception:  # noqa: BLE001
        _record_host_result(host, False)
        return entry, False


def render_m3u(entries: list[ChannelEntry], sub_url: str) -> str:
    lines = [
        f'#EXTM3U x-tvg-url="{DEFAULT_EPG_URL}" url-tvg="{DEFAULT_EPG_URL}"',
        f'#EXT-X-SUB-URL="{sub_url}"',
    ]
    for e in entries:
        attrs = []
        if e.tvg_id:
            attrs.append(f'tvg-id="{e.tvg_id}"')
        if e.tvg_name:
            attrs.append(f'tvg-name="{e.tvg_name}"')
        if e.tvg_logo:
            attrs.append(f'tvg-logo="{e.tvg_logo}"')
        if e.bitrate_kbps > 0:
            attrs.append(f'x-bitrate="{e.bitrate_kbps}kbps"')
        if e.resolution:
            attrs.append(f'x-resolution="{e.resolution}"')
        attrs.append(f'group-title="{e.group}"')
        lines.append(f"#EXTINF:-1 {' '.join(attrs)},{e.name}")
        lines.append(e.url)
    return "\n".join(lines) + "\n"


def render_txt(entries: list[ChannelEntry]) -> str:
    lines: list[str] = []
    current_group: str | None = None
    for e in entries:
        if e.group != current_group:
            current_group = e.group
            if lines:
                lines.append("")
            lines.append(f"{current_group},#genre#")
        lines.append(f"{e.name},{e.url}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Aggregate, probe, deduplicate, and package IPTV sources.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--repo", default="QingYan1012/streamtv-sources")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--discover", action="store_true", help="Discover extra GitHub IPTV repos via API")
    parser.add_argument("--merge-only", action="store_true", help="Skip network stream probing")
    parser.add_argument("--timeout", type=float, default=4.0)
    parser.add_argument("--workers", type=int, default=48)
    parser.add_argument("--max-per-channel", type=int, default=16)
    args = parser.parse_args()

    root = Path(args.root)
    raw_entries: list[ChannelEntry] = []

    seed_file = root / "seed.m3u"
    if seed_file.exists():
        raw_entries.extend(parse_playlist(seed_file.read_text(encoding="utf-8", errors="replace")))

    upstream_file = root / "upstream.txt"
    manual_urls, auto_urls = load_upstream_sections(upstream_file)
    manual_set = set(manual_urls)

    prev_fail_streaks: dict[str, int] = {}
    status_file = root / "status.json"
    if status_file.exists():
        try:
            prev_status = json.loads(status_file.read_text(encoding="utf-8"))
            raw_streaks = prev_status.get("upstream_fail_streaks")
            if isinstance(raw_streaks, dict):
                prev_fail_streaks = {str(k): int(v) for k, v in raw_streaks.items()}
        except Exception:  # noqa: BLE001
            pass

    valid_auto: list[str] = list(auto_urls)

    if not args.merge_only:
        load_unified_logo_index()
        index_pages_file = root / "index_pages.txt"
        external_pages: list[str] = []
        if index_pages_file.exists():
            external_pages = [
                line.strip()
                for line in index_pages_file.read_text(encoding="utf-8", errors="replace").splitlines()
                if line.strip() and not line.strip().startswith("#")
            ]

        if args.discover:
            discover_deadline = time.monotonic() + 90.0
            web_playlists, web_index_pages, web_repos = discover_web_sources()
            idx_playlists, idx_repos = (
                discover_external_index_pages(list(dict.fromkeys([*external_pages, *web_index_pages])))
                if time.monotonic() < discover_deadline
                else ([], [])
            )
            gh_playlists = (
                discover_github_playlists(
                    own_repo=args.repo,
                    extra_repos=list(dict.fromkeys([*web_repos, *idx_repos])),
                )
                if time.monotonic() < discover_deadline
                else []
            )
            discovered_candidates = dedupe_upstream_urls(
                [*web_playlists, *idx_playlists, *gh_playlists]
            )
        else:
            # Even on regular runs without full web search, scan index_pages.txt lightweightly
            if external_pages:
                idx_playlists, _ = discover_external_index_pages(external_pages, max_pages=20, max_links=80)
                discovered_candidates = dedupe_upstream_urls(idx_playlists)
            else:
                discovered_candidates = []

        auto_set = set(auto_urls)
        all_fetch_urls = list(
            dict.fromkeys([*manual_urls, *auto_urls, *discovered_candidates])
        )

        def _fetch_upstream(u: str) -> tuple[str, list[ChannelEntry] | None]:
            try:
                parsed = parse_playlist(fetch_text(u, timeout=15.0))
                adult_src = is_adult_url(u)
                for e in parsed:
                    e.source_url = u
                    e.source_urls.add(u)
                    if adult_src:
                        e.is_adult = True
                return u, parsed
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] skip upstream {u}: {exc}")
                return u, None

        fetched_map: dict[str, list[ChannelEntry] | None] = {}
        if all_fetch_urls:
            fetch_workers = 16 if os.environ.get("GITHUB_ACTIONS") else 6
            print(f"[fetch] pulling {len(all_fetch_urls)} upstream playlists (workers={fetch_workers})...", flush=True)
            with concurrent.futures.ThreadPoolExecutor(max_workers=fetch_workers) as pool:
                for u, parsed in pool.map(_fetch_upstream, all_fetch_urls):
                    fetched_map[u] = parsed

        valid_auto = []
        for url in manual_urls:
            parsed = fetched_map.get(url)
            if parsed:
                raw_entries.extend(parsed)

        new_candidates_to_audit: list[tuple[str, list[ChannelEntry]]] = []
        for url in dict.fromkeys([*auto_urls, *discovered_candidates]):
            if url in manual_set:
                continue
            parsed = fetched_map.get(url)
            # 已入库的自动源：即使偶发拉取超时也保留进入 2 轮淘汰判定，避免单次网络抖动误删
            if url in auto_set:
                valid_auto.append(url)
                if parsed and len(parsed) >= 5:
                    raw_entries.extend(parsed)
            elif parsed:
                new_candidates_to_audit.append((url, parsed))

        if new_candidates_to_audit:
            print(f"[audit] sampling {len(new_candidates_to_audit)} newly discovered playlists...", flush=True)
            with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
                audit_results = list(
                    pool.map(lambda item: (item[0], item[1], is_curated_source(item[1])), new_candidates_to_audit)
                )
            for url, parsed, passed in audit_results:
                if passed:
                    raw_entries.extend(parsed)
                    valid_auto.append(url)
                    print(f"[curated] added {url} ({len(parsed)} channels)", flush=True)

    # Pre-probe normalization, private/LAN filtering, ad filtering, URL dedup, and per-channel candidate cap.
    by_url: dict[str, ChannelEntry] = {}
    for entry in raw_entries:
        entry.url = normalize_stream_url(entry.url)
        if is_invalid_or_private_stream(entry.url) or is_ad_entry(entry):
            continue
        existing = by_url.get(entry.url)
        if existing is None:
            if entry.source_url:
                entry.source_urls.add(entry.source_url)
            by_url[entry.url] = entry
        else:
            existing.source_urls.update(entry.source_urls)
            if entry.source_url:
                existing.source_urls.add(entry.source_url)
            if not existing.tvg_logo and entry.tvg_logo:
                existing.tvg_logo = entry.tvg_logo
            if not existing.tvg_id and entry.tvg_id:
                existing.tvg_id = entry.tvg_id
            if entry.bitrate_kbps > existing.bitrate_kbps:
                existing.bitrate_kbps = entry.bitrate_kbps
            if entry.height > existing.height:
                existing.height = entry.height
            if entry.fps > existing.fps:
                existing.fps = entry.fps
            if entry.resolution and not existing.resolution:
                existing.resolution = entry.resolution
            if entry.is_adult:
                existing.is_adult = True

    has_ipv6 = True
    if not args.merge_only:
        has_ipv6 = False
        for v6_host in ("2400:3200::1", "2606:4700:4700::1111"):
            try:
                with socket.create_connection((v6_host, 53), timeout=1.5):
                    has_ipv6 = True
                    break
            except Exception:  # noqa: BLE001
                pass

    base_probe_cap = max(48, args.max_per_channel * 4)
    cctv_probe_cap = max(96, args.max_per_channel * 6)
    adult_total_cap = 8000
    overseas_total_cap = 8000
    adult_queued = 0
    overseas_queued = 0
    per_ch_counts: dict[tuple[bool, str], int] = {}
    unique_entries: list[ChannelEntry] = []
    # Sort candidates by quality tier & hint bitrate first so high-bitrate/4K/CCTV streams are never skipped
    sorted_candidates = sorted(
        by_url.values(),
        key=lambda x: (_quality_tier(x), -x.bitrate_kbps),
    )
    for entry in sorted_candidates:
        if not has_ipv6 and ":" in (urllib.parse.urlsplit(entry.url).hostname or ""):
            continue
        is_adlt = is_adult_entry(entry)
        if is_adlt and adult_queued >= adult_total_cap:
            continue
        lang = "adult" if is_adlt else classify_language(entry)
        is_core_asian = lang in ("zh", "ja", "ko")
        if not is_adlt and not is_core_asian and overseas_queued >= overseas_total_cap:
            continue
        norm_ch = normalize_name(entry.name)
        ch_key = (is_adlt, norm_ch)
        cap = (
            cctv_probe_cap
            if (not is_adlt and (entry.group in ("央视频道", "卫视频道", "4K/超高清") or norm_ch.startswith("cctv")))
            else base_probe_cap
        )
        cnt = per_ch_counts.get(ch_key, 0)
        if cnt >= cap:
            continue
        per_ch_counts[ch_key] = cnt + 1
        if is_adlt:
            adult_queued += 1
        elif not is_core_asian:
            overseas_queued += 1
        unique_entries.append(entry)

    print(
        f"[dedup] raw={len(raw_entries)} url_unique={len(by_url)} probe_queue={len(unique_entries)}",
        flush=True,
    )

    if args.merge_only:
        probed_healthy = unique_entries
    else:
        socket.setdefaulttimeout(max(3.0, args.timeout * 1.5))
        _HOST_STATS.clear()
        probed_healthy = []
        done_count = 0
        total_probe = len(unique_entries)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(probe_stream, entry, args.timeout) for entry in unique_entries]
            for fut in concurrent.futures.as_completed(futures):
                entry, ok = fut.result()
                done_count += 1
                if ok:
                    probed_healthy.append(entry)
                if done_count % 5000 == 0 or done_count == total_probe:
                    print(
                        f"[probe] {done_count}/{total_probe} checked, healthy={len(probed_healthy)}",
                        flush=True,
                    )

    # 统计各上游源存活贡献，再按最终重定向地址 (resolved_url) 二次去重（保留最低延迟线路）
    healthy_counts: dict[str, int] = {}
    for e in probed_healthy:
        for src in (e.source_urls or ({e.source_url} if e.source_url else set())):
            healthy_counts[src] = healthy_counts.get(src, 0) + 1

    probed_healthy.sort(key=_route_priority_key)
    seen_resolved: set[str] = set()
    healthy: list[ChannelEntry] = []
    for e in probed_healthy:
        final_key = e.resolved_url or e.url
        if final_key in seen_resolved:
            continue
        seen_resolved.add(final_key)
        healthy.append(e)

    normal_healthy = [e for e in healthy if not is_adult_entry(e)]
    adult_healthy = [e for e in healthy if is_adult_entry(e)]

    # 断网/异常熔断保护：避免网络故障导致空列表覆盖已有可用订阅源与淘汰计数
    live_file = root / "live.m3u"
    if not args.merge_only and len(normal_healthy) < 50 and live_file.exists() and live_file.stat().st_size > 10_000:
        print(
            f"[abort] circuit breaker triggered: only {len(normal_healthy)} healthy streams found; "
            f"preserving existing playlists and upstream.txt."
        )
        return 1

    # 死源自动淘汰：连续 2 轮 0 条存活流的自动源从 upstream.txt 中剔除
    next_fail_streaks: dict[str, int] = {}
    kept_auto: list[str] = list(valid_auto)
    if not args.merge_only:
        kept_auto = []
        for url in valid_auto:
            if healthy_counts.get(url, 0) > 0:
                kept_auto.append(url)
            else:
                streak = prev_fail_streaks.get(url, 0) + 1
                if streak < 2:
                    next_fail_streaks[url] = streak
                    kept_auto.append(url)
                else:
                    print(f"[prune] dropped dead auto upstream (2 zero-healthy runs): {url}")
        save_upstream_sections(upstream_file, manual_urls, kept_auto[:150])

    final_normal, normal_channels = _package_subset(
        normal_healthy,
        max_per_channel=args.max_per_channel,
        group_order=GROUP_ORDER,
    )
    final_adult, adult_channels = _package_subset(
        adult_healthy,
        max_per_channel=args.max_per_channel,
        group_order=GROUP_ORDER,
    )

    sub_url = f"https://gcore.jsdelivr.net/gh/{args.repo}@{args.branch}/live.m3u"
    adult_sub_url = f"https://gcore.jsdelivr.net/gh/{args.repo}@{args.branch}/adult.m3u"
    (root / "live.m3u").write_text(render_m3u(final_normal, sub_url=sub_url), encoding="utf-8")
    (root / "live.txt").write_text(render_txt(final_normal), encoding="utf-8")
    (root / "adult.m3u").write_text(render_m3u(final_adult, sub_url=adult_sub_url), encoding="utf-8")
    (root / "adult.txt").write_text(render_txt(final_adult), encoding="utf-8")
    categories = write_categorized_playlists(
        root, final_normal, repo=args.repo, branch=args.branch
    )
    active_upstreams = sum(1 for cnt in healthy_counts.values() if cnt > 0)
    hq_total = sum(1 for e in final_normal if is_high_bitrate_entry(e))
    cctv_hq_total = sum(
        1
        for e in final_normal
        if classify_cn_bucket(e) == "cctv" and is_high_bitrate_entry(e)
    )
    status = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "active_upstreams": active_upstreams,
        "total_upstreams": len(manual_urls) + len(kept_auto),
        "raw_collected": len(raw_entries),
        "total_scanned": len(unique_entries),
        "healthy_streams": len(healthy),
        "published_streams": len(final_normal),
        "high_bitrate_streams": hq_total,
        "cctv_high_bitrate_streams": cctv_hq_total,
        "unique_channels": normal_channels,
        "subscription_url": sub_url,
        "categories": categories,
        "adult": {
            "healthy_streams": len(adult_healthy),
            "published_streams": len(final_adult),
            "unique_channels": adult_channels,
            "subscription_url": adult_sub_url,
        },
        "upstream_fail_streaks": next_fail_streaks,
    }
    (root / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    _update_readmes(root, status)
    print(
        f"upstreams={active_upstreams}/{len(manual_urls) + len(kept_auto)} "
        f"raw={len(raw_entries)} scanned={len(unique_entries)} healthy={len(healthy)} "
        f"normal={len(final_normal)}({normal_channels}ch, hq={hq_total}, cctv_hq={cctv_hq_total}) "
        f"adult={len(final_adult)}({adult_channels}ch)"
    )
    return 0


def _update_readmes(root: Path, status: dict) -> None:
    cats = status.get("categories", {})
    adult = status.get("adult", {})
    raw_ts = status.get("updated_at")
    cst_tz = dt.timezone(dt.timedelta(hours=8))
    try:
        parsed_ts = dt.datetime.fromisoformat(raw_ts) if raw_ts else dt.datetime.now(dt.timezone.utc)
        ts_utc = parsed_ts.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        ts_cst = parsed_ts.astimezone(cst_tz).strftime("%Y-%m-%d %H:%M UTC+8")
    except Exception:  # noqa: BLE001
        now_utc = dt.datetime.now(dt.timezone.utc)
        ts_utc = now_utc.strftime("%Y-%m-%d %H:%M UTC")
        ts_cst = now_utc.astimezone(cst_tz).strftime("%Y-%m-%d %H:%M UTC+8")
    active_up = status.get("active_upstreams", 0)
    total_up = status.get("total_upstreams", 0)
    raw_col = f"{status.get('raw_collected', status.get('total_scanned', 0)):,}"
    scanned = f"{status.get('total_scanned', 0):,}"
    healthy = f"{status.get('healthy_streams', 0):,}"
    pub = f"{status.get('published_streams', 0):,}"
    hq = f"{status.get('high_bitrate_streams', 0):,}"
    cctv_hq = f"{status.get('cctv_high_bitrate_streams', 0):,}"
    uniq = f"{status.get('unique_channels', 0):,}"
    apub = f"{adult.get('published_streams', 0):,}"
    auniq = f"{adult.get('unique_channels', 0):,}"
    c = lambda k: f"{cats.get(k, {}).get('streams', 0):,}"
    up_zh = f"活跃上游：`{active_up}/{total_up}` 个 ｜ " if total_up else ""
    up_en = f"Active Sources: `{active_up}/{total_up}` | " if total_up else ""
    up_ja = f"有効取得元：`{active_up}/{total_up}` ｜ " if total_up else ""
    up_ko = f"활성 소스: `{active_up}/{total_up}` | " if total_up else ""

    blocks = {
        "README.md": (
            f"<!-- STATS_START -->\n"
            f"## 可用订阅源数量汇总\n\n"
            f"> 最近更新：`{ts_cst}`（`{ts_utc}`） ｜ {up_zh}原始采集：`{raw_col}` 条 ｜ 去重待测：`{scanned}` 条 ｜ 测活通过：`{healthy}` 条 ｜ 高码率优选：`{hq}` 条（央视高码 `{cctv_hq}` 条）\n\n"
            f"| 分类 | 文件 | 可用源数量 | 说明 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 正常频道总表 | `live.m3u` / `live.txt` | **{pub}** | 去重频道 `{uniq}` 个（高码率优先排序，已过滤 18+） |\n"
            f"| 🇨🇳 中文 / 国内汇整 | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | 央视 + 地方 + 国内三方 |\n"
            f"| 🇨🇳 国内高码率精选 | `playlists/cn_hq.m3u` / `cn_hq.txt` | **{c('cn_hq')}** | 4K / 1080P / 50fps / ≥2.5Mbps 央视与国内高码源 |\n"
            f"| 🇨🇳 国内纯 IPv4 源 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **{c('cn_ipv4')}** | 剔除纯 IPv6 与海外受限域名 |\n"
            f"| 🇨🇳 央视频道 | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 全套 + 4K/8K + CGTN（高码率置顶：`{cctv_hq}` 条） |\n"
            f"| 🇨🇳 地方电视 | `playlists/cn_local.m3u` | **{c('cn_local')}** | 各省卫视 + 省市地方台 |\n"
            f"| 🇨🇳 国内三方源 | `playlists/cn_third.m3u` | **{c('cn_third')}** | 港澳台 / 轮播影视 / 音乐 / 数字台 |\n"
            f"| 🇺🇸 英语 | `playlists/en.m3u` | **{c('en')}** | 海外英语频道 |\n"
            f"| 🇯🇵 日语 | `playlists/ja.m3u` | **{c('ja')}** | 日本语频道 |\n"
            f"| 🇰🇷 韩语 | `playlists/ko.m3u` | **{c('ko')}** | 韩国语频道 |\n"
            f"| 🌐 其他多语种 | `playlists/multi.m3u` | **{c('multi')}** | 其他语种及国际频道 |\n"
            f"| 🔞 18+ 独立源 | `adult.m3u` / `adult.txt` | **{apub}** | 去重频道 `{auniq}` 个（单独隔离） |\n"
            f"<!-- STATS_END -->"
        ),
        "README.en.md": (
            f"<!-- STATS_START -->\n"
            f"## Available Streams Summary\n\n"
            f"> Last Updated: `{ts_utc}` (`{ts_cst}`) | {up_en}Collected: `{raw_col}` | Scanned: `{scanned}` | Healthy: `{healthy}` | High-Bitrate: `{hq}` (CCTV HQ `{cctv_hq}`)\n\n"
            f"| Category | File | Streams | Notes |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 Full Clean Playlist | `live.m3u` / `live.txt` | **{pub}** | `{uniq}` unique channels (High-bitrate prioritized, 18+ filtered) |\n"
            f"| 🇨🇳 Chinese / China All-in-One | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + Local + Third-party |\n"
            f"| 🇨🇳 China High-Bitrate HD/4K | `playlists/cn_hq.m3u` / `cn_hq.txt` | **{c('cn_hq')}** | 4K / 1080P / 50fps / >=2.5Mbps CCTV & domestic |\n"
            f"| 🇨🇳 China Pure IPv4 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **{c('cn_ipv4')}** | IPv4-only & CN-accessible |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 1-17, 4K/8K & CGTN (`{cctv_hq}` HQ prioritized) |\n"
            f"| 🇨🇳 Provincial & Local TV | `playlists/cn_local.m3u` | **{c('cn_local')}** | Satellite & local channels |\n"
            f"| 🇨🇳 Chinese Third-Party | `playlists/cn_third.m3u` | **{c('cn_third')}** | HK/MO/TW, movies, music, digital |\n"
            f"| 🇺🇸 English | `playlists/en.m3u` | **{c('en')}** | English channels |\n"
            f"| 🇯🇵 Japanese | `playlists/ja.m3u` | **{c('ja')}** | Japanese channels |\n"
            f"| 🇰🇷 Korean | `playlists/ko.m3u` | **{c('ko')}** | Korean channels |\n"
            f"| 🌐 Other Languages | `playlists/multi.m3u` | **{c('multi')}** | Multilingual & international |\n"
            f"| 🔞 18+ Isolated | `adult.m3u` / `adult.txt` | **{apub}** | `{auniq}` unique channels |\n"
            f"<!-- STATS_END -->"
        ),
        "README.ja.md": (
            f"<!-- STATS_START -->\n"
            f"## 利用可能ソース数サマリー\n\n"
            f"> 最終更新：`{ts_utc}`（`{ts_cst}`） ｜ {up_ja}収集：`{raw_col}` ｜ スキャン：`{scanned}` ｜ 疎通確認済：`{healthy}` ｜ 高ビットレート：`{hq}`\n\n"
            f"| カテゴリ | ファイル | 件数 | 備考 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 全チャンネル（通常） | `live.m3u` / `live.txt` | **{pub}** | 重複排除後 `{uniq}` 局（高ビットレート優先・18+ 除外） |\n"
            f"| 🇨🇳 中国語（`zh` / `cn`） | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + 地方局 + サードパーティ |\n"
            f"| 🇨🇳 中国高ビットレート厳選 | `playlists/cn_hq.m3u` | **{c('cn_hq')}** | 4K / 1080P / 50fps / >=2.5Mbps |\n"
            f"| 🇨🇳 中国国内 IPv4 専用 | `playlists/cn_ipv4.m3u` | **{c('cn_ipv4')}** | IPv6 除外・中国国内向け |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 全般 + 4K/8K + CGTN（高画質 `{cctv_hq}` 件） |\n"
            f"| 🇨🇳 中国地方局 | `playlists/cn_local.m3u` | **{c('cn_local')}** | 各省衛星・地方チャンネル |\n"
            f"| 🇨🇳 中国サードパーティ | `playlists/cn_third.m3u` | **{c('cn_third')}** | 香港・マカオ・台湾・映画・音楽 |\n"
            f"| 🇺🇸 英語（`en`） | `playlists/en.m3u` | **{c('en')}** | 英語チャンネル |\n"
            f"| 🇯🇵 日本語（`ja`） | `playlists/ja.m3u` | **{c('ja')}** | 日本語チャンネル |\n"
            f"| 🇰🇷 韓国語（`ko`） | `playlists/ko.m3u` | **{c('ko')}** | 韓国語チャンネル |\n"
            f"| 🌐 その他多言語（`multi`） | `playlists/multi.m3u` | **{c('multi')}** | その他多言語・国際放送 |\n"
            f"| 🔞 18+ 分離ソース | `adult.m3u` / `adult.txt` | **{apub}** | 重複排除後 `{auniq}` 局 |\n"
            f"<!-- STATS_END -->"
        ),
        "README.ko.md": (
            f"<!-- STATS_START -->\n"
            f"## 사용 가능한 소스 수량 요약\n\n"
            f"> 최근 업데이트: `{ts_utc}` (`{ts_cst}`) | {up_ko}수집: `{raw_col}` | 스캔: `{scanned}` | 정상 확인: `{healthy}` | 고비트레이트: `{hq}`\n\n"
            f"| 분류 | 파일 | 수량 | 비고 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 전체 정상 채널 | `live.m3u` / `live.txt` | **{pub}** | 중복 제거 `{uniq}`개 채널 (고화질 우선, 18+ 제외) |\n"
            f"| 🇨🇳 중국어 (`zh` / `cn`) | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + 지역 + 서드파티 |\n"
            f"| 🇨🇳 중국 고비트레이트 엄선 | `playlists/cn_hq.m3u` | **{c('cn_hq')}** | 4K / 1080P / 50fps / >=2.5Mbps |\n"
            f"| 🇨🇳 중국 국내 IPv4 전용 | `playlists/cn_ipv4.m3u` | **{c('cn_ipv4')}** | IPv6 제외 중국 내 접속 최적화 |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 4K/8K 및 CGTN (고화질 `{cctv_hq}`개) |\n"
            f"| 🇨🇳 중국 지역 방송 | `playlists/cn_local.m3u` | **{c('cn_local')}** | 성별 위성 및 지역 채널 |\n"
            f"| 🇨🇳 중국 서드파티 | `playlists/cn_third.m3u` | **{c('cn_third')}** | 홍콩/마카오/대만/영화/음악 |\n"
            f"| 🇺🇸 영어 (`en`) | `playlists/en.m3u` | **{c('en')}** | 영어 채널 |\n"
            f"| 🇯🇵 일본어 (`ja`) | `playlists/ja.m3u` | **{c('ja')}** | 일본어 채널 |\n"
            f"| 🇰🇷 한국어 (`ko`) | `playlists/ko.m3u` | **{c('ko')}** | 한국어 채널 |\n"
            f"| 🌐 기타 다국어 (`multi`) | `playlists/multi.m3u` | **{c('multi')}** | 기타 다국어 및 국제 채널 |\n"
            f"| 🔞 18+ 분리 소스 | `adult.m3u` / `adult.txt` | **{apub}** | 중복 제거 `{auniq}`개 채널 |\n"
            f"<!-- STATS_END -->"
        ),
    }
    pattern = re.compile(r"<!-- STATS_START -->.*?<!-- STATS_END -->", re.DOTALL)
    for name, block in blocks.items():
        path = root / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        updated = pattern.sub(block, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
