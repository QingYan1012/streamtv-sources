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
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

USER_AGENT = "StreamTV-Aggregator/1.0"
TS_PACKET_SIZE = 188
TS_SYNC_BYTE = 0x47
TS_NULL_PID = 0x1FFF
DEFAULT_EPG_URL = "https://epg.112114.xyz/pp.xml.gz"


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


def load_unified_logo_index() -> dict[str, str]:
    """Fetch complete channel logo index from fanmingming/live tv/ directory."""
    global _UNIFIED_LOGO_INDEX
    if _UNIFIED_LOGO_INDEX:
        return _UNIFIED_LOGO_INDEX
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for br in ("main", "master"):
        try:
            tree_url = f"https://api.github.com/repos/fanmingming/live/git/trees/{br}?recursive=1"
            data = json.loads(fetch_text(tree_url, timeout=12.0, headers=headers))
            mapping: dict[str, str] = {}
            for node in data.get("tree", []):
                path = node.get("path") or ""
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
                print(f"[logo] loaded {len(mapping)} unified logos from fanmingming/live")
                return _UNIFIED_LOGO_INDEX
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] logo index fetch failed ({br}): {exc}")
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
    """Strip HD and resolution/codec tags from channel display names (keep CCTV-4K/8K)."""
    trimmed = name.strip()
    if re.match(r"^cctv[\s\-_]*(4k|8k)(?:\b|$)", trimmed, flags=re.IGNORECASE):
        cleaned = re.sub(
            r"[\(\[（【]\s*(?:uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr|s)\s*[\)\]）】]",
            " ",
            trimmed,
            flags=re.IGNORECASE,
        )
        return re.sub(r"\s+", " ", cleaned).strip()
    cleaned = re.sub(
        r"[\(\[（【]\s*(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr|s|\d{3,4})\s*[\)\]）】]",
        " ",
        trimmed,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"\b(?:8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|720i|576p|576i|480p|480i|360p|240p|hevc|h\.?265|h\.?264|hdr|sdr)\b",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"(超高清|全高清|超蓝光|蓝光|超清|标清|高清|极清|原画)", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    cleaned = re.sub(r"[\s\-_]+$", "", cleaned).strip()
    return cleaned or trimmed


_CN_FRIENDLY_HINTS = ("mursor", "ottiptv", "miguvideo", "myalicdn", "jdshipin", "jsdelivr")


def _route_priority_key(entry: ChannelEntry) -> tuple[int, int, int]:
    """Prefer IPv4 & China-reachable hosts, then sort by measured probe latency."""
    parsed = urllib.parse.urlsplit(entry.url)
    host = parsed.hostname or ""
    is_ipv6 = 1 if ":" in host else 0
    low_url = entry.url.lower()
    cn_penalty = 0 if any(h in low_url for h in _CN_FRIENDLY_HINTS) or re.match(r"^\d+\.\d+\.\d+\.\d+$", host) else 1
    latency = entry.latency_ms if entry.latency_ms is not None else 999999
    return (is_ipv6, cn_penalty, latency)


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
        picked = routes[:max_per_channel]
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
            natural_pinyin_sort_key(e.name),
        )
    )
    return final_entries, len(grouped)


def infer_group(name: str, existing: str) -> str:
    upper = name.upper()
    if any(k in upper for k in ("4K", "8K", "UHD")) or "超高清" in name:
        return "4K/超高清"
    if "CCTV" in upper or "CGTN" in upper or "央视" in name:
        return "央视频道"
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
        "cn_cctv": [],
        "cn_local": [],
        "cn_third": [],
    }
    for e in entries:
        lang = classify_language(e)
        buckets[lang].append(e)
        if lang == "zh":
            buckets["cn"].append(e)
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
                name = pending_line.split(",", 1)[-1].strip() or line
                group = infer_group(name, _extract_attr(pending_line, "group-title"))
                entries.append(
                    ChannelEntry(
                        name=name,
                        url=line,
                        group=group,
                        tvg_id=_extract_attr(pending_line, "tvg-id"),
                        tvg_name=_extract_attr(pending_line, "tvg-name") or name,
                        tvg_logo=_extract_attr(pending_line, "tvg-logo"),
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
                u = candidate_url.strip()
                if u.startswith(("http://", "https://")):
                    entries.append(
                        ChannelEntry(
                            name=left,
                            url=u,
                            group=infer_group(left, current_group),
                            tvg_name=left,
                        )
                    )
    return entries


def fetch_text(url: str, timeout: float = 15.0, headers: dict[str, str] | None = None) -> str:
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("gbk", errors="replace")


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
    "CCSH/IPTV",
    "fanmingming/live",
    "lqtv/lqtv.github.io",
)


def discover_github_playlists(
    *,
    own_repo: str,
    extra_repos: list[str] | None = None,
    max_repos_per_query: int = 10,
    max_files_per_repo: int = 4,
    max_total: int = 120,
) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    seen_repos: set[str] = {own_repo.lower()}
    candidates: list[str] = []

    def _scan_repo(full_name: str, branch: str | None = None) -> None:
        if not full_name or full_name.lower() in seen_repos:
            return
        seen_repos.add(full_name.lower())
        branches = [branch] if branch else ["main", "master"]
        tree_data = None
        used_branch = branches[0]
        for br in branches:
            tree_url = f"https://api.github.com/repos/{full_name}/git/trees/{br}?recursive=1"
            try:
                tree_data = json.loads(fetch_text(tree_url, timeout=12.0, headers=headers))
                used_branch = br
                break
            except Exception:  # noqa: BLE001
                continue
        if not tree_data:
            return
        picked = 0
        readme_path = ""
        for node in tree_data.get("tree", []):
            if node.get("type") != "blob":
                continue
            path = node.get("path") or ""
            if not readme_path and path.lower() in ("readme.md", "readme.zh-cn.md"):
                readme_path = path
            size = int(node.get("size") or 0)
            if not _is_playlist_candidate(path, size):
                continue
            encoded_path = "/".join(urllib.parse.quote(part) for part in path.split("/"))
            candidates.append(f"https://raw.githubusercontent.com/{full_name}/{used_branch}/{encoded_path}")
            picked += 1
            if picked >= max_files_per_repo or len(candidates) >= max_total:
                break
        if readme_path and len(candidates) < max_total:
            try:
                readme_url = f"https://raw.githubusercontent.com/{full_name}/{used_branch}/{readme_path}"
                readme_text = fetch_text(readme_url, timeout=8.0)
                for ext_link in extract_playlist_links(readme_text, readme_url)[:4]:
                    if ext_link not in candidates:
                        candidates.append(ext_link)
            except Exception:  # noqa: BLE001
                pass

    for repo_name in [*CURATED_GITHUB_REPOS, *(extra_repos or [])]:
        if len(candidates) >= max_total:
            break
        _scan_repo(repo_name)

    for q in DISCOVERY_QUERIES:
        if len(candidates) >= max_total:
            break
        query = urllib.parse.quote(q)
        api_url = (
            f"https://api.github.com/search/repositories"
            f"?q={query}&sort=updated&order=desc&per_page={max_repos_per_query}"
        )
        try:
            payload = json.loads(fetch_text(api_url, timeout=12.0, headers=headers))
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] GitHub search failed ({q}): {exc}")
            continue

        for repo in payload.get("items", []):
            full_name = repo.get("full_name") or ""
            branch = repo.get("default_branch") or "main"
            _scan_repo(full_name, branch)
            if len(candidates) >= max_total:
                break

    return list(dict.fromkeys(candidates))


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
    return list(dict.fromkeys(manual)), list(dict.fromkeys(auto))


def save_upstream_sections(upstream_file: Path, manual: list[str], auto: list[str]) -> None:
    lines = ["# 每行一个上游直播源地址（支持 M3U / M3U8 / TXT 格式，# 开头为注释）"]
    lines.extend(manual)
    if auto:
        lines.append("")
        lines.append(DISCOVERY_MARKER)
        lines.extend(auto)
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


def _first_hls_target(m3u8_text: str, base_url: str) -> str | None:
    for raw in m3u8_text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        return urllib.parse.urljoin(base_url, line)
    return None


def _verify_media_payload(data: bytes, content_type: str) -> bool:
    if not data or len(data) < 2048:
        return False
    low_ct = content_type.lower()
    if "html" in low_ct or data.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
        return False
    if data[0] == TS_SYNC_BYTE and len(data) >= TS_PACKET_SIZE * 2:
        return has_non_null_ts_packet(data)
    return True


def probe_stream(entry: ChannelEntry, timeout: float) -> tuple[ChannelEntry, bool]:
    if "[not 24/7]" in entry.name.lower() or "[geo-blocked]" in entry.name.lower():
        return entry, False
    started = time.monotonic()
    req = urllib.request.Request(entry.url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if not (200 <= resp.status < 300):
                return entry, False
            chunk = resp.read(32768)
            if not chunk:
                return entry, False
            content_type = (resp.headers.get("Content-Type") or "").lower()
            if "html" in content_type and b"#EXTM3U" not in chunk:
                return entry, False
            if b"#EXTM3U" in chunk:
                text = chunk.decode("utf-8", errors="ignore")
                target = _first_hls_target(text, resp.geturl() or entry.url)
                if not target:
                    return entry, False
                seg_req = urllib.request.Request(target, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(seg_req, timeout=timeout) as seg_resp:
                    if not (200 <= seg_resp.status < 300):
                        return entry, False
                    seg_chunk = seg_resp.read(16384)
                    if not seg_chunk:
                        return entry, False
                    seg_ct = seg_resp.headers.get("Content-Type") or ""
                    if b"#EXTM3U" in seg_chunk:
                        # Master playlist -> follow 1 hop into actual media segment
                        sub_target = _first_hls_target(
                            seg_chunk.decode("utf-8", errors="ignore"),
                            seg_resp.geturl() or target,
                        )
                        if not sub_target:
                            return entry, False
                        m_req = urllib.request.Request(sub_target, headers={"User-Agent": USER_AGENT})
                        with urllib.request.urlopen(m_req, timeout=timeout) as m_resp:
                            if not (200 <= m_resp.status < 300):
                                return entry, False
                            m_chunk = m_resp.read(16384)
                            if not _verify_media_payload(m_chunk, m_resp.headers.get("Content-Type") or ""):
                                return entry, False
                    elif not _verify_media_payload(seg_chunk, seg_ct):
                        return entry, False
            elif not has_non_null_ts_packet(chunk):
                return entry, False
            entry.latency_ms = int((time.monotonic() - started) * 1000)
            return entry, True
    except Exception:  # noqa: BLE001
        return entry, False


def render_m3u(entries: list[ChannelEntry], sub_url: str) -> str:
    lines = [
        f'#EXTM3U x-tvg-url="{DEFAULT_EPG_URL}"',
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
    parser.add_argument("--max-per-channel", type=int, default=12)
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
            discovered_candidates = list(
                dict.fromkeys([*web_playlists, *idx_playlists, *gh_playlists])
            )
        else:
            discovered_candidates = []
        valid_auto = []
        for url in dict.fromkeys([*auto_urls, *discovered_candidates]):
            adult_source = is_adult_url(url)
            if url in manual_set:
                try:
                    parsed = parse_playlist(fetch_text(url))
                    for e in parsed:
                        e.source_url = url
                        if adult_source:
                            e.is_adult = True
                    raw_entries.extend(parsed)
                except Exception as exc:  # noqa: BLE001
                    print(f"[warn] skip manual upstream {url}: {exc}")
                continue
            try:
                parsed = parse_playlist(fetch_text(url))
                for e in parsed:
                    e.source_url = url
                    if adult_source:
                        e.is_adult = True
                # 已入库的自动源要求至少 5 条；新发现的候选源走精选准入（抽检通过才入库）。
                if url in auto_urls:
                    if len(parsed) >= 5:
                        raw_entries.extend(parsed)
                        valid_auto.append(url)
                elif is_curated_source(parsed):
                    raw_entries.extend(parsed)
                    valid_auto.append(url)
                    print(f"[curated] added {url} ({len(parsed)} channels)")
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] skip auto upstream {url}: {exc}")

        for url in manual_urls:
            try:
                parsed = parse_playlist(fetch_text(url))
                for e in parsed:
                    e.source_url = url
                    if is_adult_url(url):
                        e.is_adult = True
                raw_entries.extend(parsed)
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] skip manual upstream {url}: {exc}")

    # Deduplicate strictly by stream URL and filter ad/spam channels.
    seen_urls: set[str] = set()
    unique_entries: list[ChannelEntry] = []
    for entry in raw_entries:
        if is_ad_entry(entry):
            continue
        if entry.url not in seen_urls:
            seen_urls.add(entry.url)
            unique_entries.append(entry)

    if args.merge_only:
        healthy = unique_entries
    else:
        healthy = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(probe_stream, entry, args.timeout) for entry in unique_entries]
            for fut in concurrent.futures.as_completed(futures):
                entry, ok = fut.result()
                if ok:
                    healthy.append(entry)

    # 死源自动淘汰：连续 2 轮 0 条存活流的自动源从 upstream.txt 中剔除
    next_fail_streaks: dict[str, int] = {}
    if not args.merge_only:
        healthy_counts: dict[str, int] = {}
        for e in healthy:
            if e.source_url:
                healthy_counts[e.source_url] = healthy_counts.get(e.source_url, 0) + 1
        kept_auto: list[str] = []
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
        if args.discover:
            save_upstream_sections(upstream_file, manual_urls, kept_auto[:150])

    normal_healthy = [e for e in healthy if not is_adult_entry(e)]
    adult_healthy = [e for e in healthy if is_adult_entry(e)]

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
    status = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "total_scanned": len(unique_entries),
        "healthy_streams": len(healthy),
        "published_streams": len(final_normal),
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
        f"scanned={len(unique_entries)} healthy={len(healthy)} "
        f"normal={len(final_normal)}({normal_channels}ch) adult={len(final_adult)}({adult_channels}ch)"
    )
    return 0


def _update_readmes(root: Path, status: dict) -> None:
    cats = status.get("categories", {})
    adult = status.get("adult", {})
    raw_ts = status.get("updated_at")
    try:
        parsed_ts = dt.datetime.fromisoformat(raw_ts) if raw_ts else dt.datetime.now(dt.timezone.utc)
        ts = parsed_ts.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    except Exception:  # noqa: BLE001
        ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    scanned = f"{status.get('total_scanned', 0):,}"
    healthy = f"{status.get('healthy_streams', 0):,}"
    pub = f"{status.get('published_streams', 0):,}"
    uniq = f"{status.get('unique_channels', 0):,}"
    apub = f"{adult.get('published_streams', 0):,}"
    auniq = f"{adult.get('unique_channels', 0):,}"
    c = lambda k: f"{cats.get(k, {}).get('streams', 0):,}"

    blocks = {
        "README.md": (
            f"<!-- STATS_START -->\n"
            f"## 可用订阅源数量汇总\n\n"
            f"> 最近更新：`{ts}` ｜ 本轮扫描：`{scanned}` 条 ｜ 测活通过：`{healthy}` 条\n\n"
            f"| 分类 | 文件 | 可用源数量 | 说明 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 正常频道总表 | `live.m3u` / `live.txt` | **{pub}** | 去重频道 `{uniq}` 个（已过滤 18+） |\n"
            f"| 🇨🇳 中文 / 国内汇整 | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | 央视 + 地方 + 国内三方 |\n"
            f"| 🇨🇳 央视频道 | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 全套 + CGTN |\n"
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
            f"> Last Updated: `{ts}` | Scanned: `{scanned}` | Healthy: `{healthy}`\n\n"
            f"| Category | File | Streams | Notes |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 Full Clean Playlist | `live.m3u` / `live.txt` | **{pub}** | `{uniq}` unique channels (18+ filtered) |\n"
            f"| 🇨🇳 Chinese / China All-in-One | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + Local + Third-party |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV & CGTN |\n"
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
            f"> 最終更新：`{ts}` ｜ スキャン：`{scanned}` ｜ 疎通確認済：`{healthy}`\n\n"
            f"| カテゴリ | ファイル | 件数 | 備考 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 全チャンネル（通常） | `live.m3u` / `live.txt` | **{pub}** | 重複排除後 `{uniq}` 局（18+ 除外） |\n"
            f"| 🇨🇳 中国語（`zh` / `cn`） | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + 地方局 + サードパーティ |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 全般 + CGTN |\n"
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
            f"> 최근 업데이트: `{ts}` | 스캔: `{scanned}` | 정상 확인: `{healthy}`\n\n"
            f"| 분류 | 파일 | 수량 | 비고 |\n"
            f"| :--- | :--- | ---: | :--- |\n"
            f"| 🌐 전체 정상 채널 | `live.m3u` / `live.txt` | **{pub}** | 중복 제거 `{uniq}`개 채널 (18+ 제외) |\n"
            f"| 🇨🇳 중국어 (`zh` / `cn`) | `playlists/zh.m3u` / `cn.m3u` | **{c('zh')}** | CCTV + 지역 + 서드파티 |\n"
            f"| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **{c('cn_cctv')}** | CCTV 및 CGTN |\n"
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
