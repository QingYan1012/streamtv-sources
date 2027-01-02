#!/usr/bin/env python3
"""V4 Bitstream Inspector (MPEG-TS PAT/PMT/SDT + H.264/HEVC SPS), Alias/Blacklist/Stability & Provincial/Lite Packager."""
from __future__ import annotations
import asyncio, multiprocessing, os, time, urllib.parse
import collections, concurrent.futures, datetime as dt, functools, html, json, pathlib, re, urllib.request, zlib

import probe_tuning
import network_health

TS_PKT, TS_SYNC = 188, 0x47

PROVINCE_SPECS: tuple[tuple[str, str, re.Pattern[str]], ...] = tuple(
    (slug, label, re.compile(pat))
    for slug, label, pat in (
        ("beijing", "北京", r"北京|brtv|btv|卡酷"),
        ("shanghai", "上海", r"上海|东方卫视|东方影视|五星体育|炫动|纪实人文|第一财经"),
        ("tianjin", "天津", r"天津"),
        ("chongqing", "重庆", r"重庆"),
        ("guangdong", "广东", r"广东|广州|深圳|珠江|大湾区|南方|嘉佳|佛山|东莞|汕头|珠海|惠州|中山|江门|湛江|茂名|梅州|潮州"),
        ("zhejiang", "浙江", r"浙江|杭州|宁波|温州|嘉兴|湖州|绍兴|金华|台州|钱江|之江"),
        ("jiangsu", "江苏", r"江苏|南京|无锡|徐州|常州|苏州|南通|扬州|镇江|泰州|优漫"),
        ("shandong", "山东", r"山东|济南|青岛|烟台|潍坊|济宁|临沂|威海|齐鲁"),
        ("sichuan", "四川", r"四川|成都|绵阳|泸州|德阳|宜宾|南充|康巴"),
        ("hubei", "湖北", r"湖北|武汉|宜昌|襄阳|荆州|黄石|十堰"),
        ("hunan", "湖南", r"湖南|长沙|株洲|湘潭|衡阳|岳阳|常德|金鹰|芒果|潇湘|茶频道|快乐垂钓"),
        ("henan", "河南", r"河南|郑州|洛阳|开封|南阳|新乡|安阳|商丘"),
        ("hebei", "河北", r"河北|石家庄|唐山|保定|邯郸|秦皇岛|沧州"),
        ("fujian", "福建", r"福建|东南卫视|福州|厦门|泉州|漳州|莆田|海峡"),
        ("anhui", "安徽", r"安徽|合肥|芜湖|蚌埠|马鞍山|安庆|阜阳"),
        ("jiangxi", "江西", r"江西|南昌|九江|赣州|景德镇|宜春|上饶"),
        ("liaoning", "辽宁", r"辽宁|沈阳|大连|鞍山|抚顺|锦州|营口"),
        ("heilongjiang", "黑龙江", r"黑龙江|哈尔滨|齐齐哈尔|牡丹江|佳木斯|大庆"),
        ("jilin", "吉林", r"吉林|长春|延边|四平|通化"),
        ("shaanxi", "陕西", r"陕西|西安|宝鸡|咸阳|渭南|延安|榆林|农林卫视"),
        ("shanxi", "山西", r"山西|太原|大同|长治|晋城|临汾|运城"),
        ("yunnan", "云南", r"云南|昆明|曲靖|玉溪|大理|丽江|西双版纳"),
        ("guizhou", "贵州", r"贵州|贵阳|遵义|六盘水|安顺|黔南"),
        ("guangxi", "广西", r"广西|南宁|柳州|桂林|梧州|北海|玉林"),
        ("hainan", "海南", r"海南|海口|三亚|三沙|旅游卫视"),
        ("gansu", "甘肃", r"甘肃|兰州|天水|酒泉|张掖|敦煌"),
        ("qinghai", "青海", r"青海|西宁|海东|安多"),
        ("ningxia", "宁夏", r"宁夏|银川|石嘴山|吴忠"),
        ("xinjiang", "新疆", r"新疆|乌鲁木齐|兵团|伊犁|喀什|克拉玛依"),
        ("xizang", "西藏", r"西藏|拉萨|日喀则|林芝"),
        ("neimenggu", "内蒙古", r"内蒙|呼和浩特|包头|鄂尔多斯|赤峰"),
    )
)

DEFAULT_ALIASES: dict[str, tuple[str, str]] = {
    "cctv5plus": ("cctv5+", "CCTV-5+"),
    "央视体育赛事": ("cctv5+", "CCTV-5+"),
    "cctv5体育赛事": ("cctv5+", "CCTV-5+"),
    "cgtndocumentary": ("cgtn纪录", "CGTN纪录"),
    "cgtn纪录频道": ("cgtn纪录", "CGTN纪录"),
    "凤凰卫视中文": ("凤凰中文", "凤凰中文"),
    "凤凰卫视中文台": ("凤凰中文", "凤凰中文"),
    "phoenixchinese": ("凤凰中文", "凤凰中文"),
    "凤凰卫视资讯": ("凤凰资讯", "凤凰资讯"),
    "凤凰卫视资讯台": ("凤凰资讯", "凤凰资讯"),
    "phoenixinfonews": ("凤凰资讯", "凤凰资讯"),
    "凤凰卫视香港": ("凤凰香港", "凤凰香港"),
    "凤凰卫视香港台": ("凤凰香港", "凤凰香港"),
    "tvb翡翠": ("翡翠台", "翡翠台"),
    "tvb翡翠台": ("翡翠台", "翡翠台"),
    "无线翡翠": ("翡翠台", "翡翠台"),
    "无线翡翠台": ("翡翠台", "翡翠台"),
    "tvb明珠": ("明珠台", "明珠台"),
    "tvb明珠台": ("明珠台", "明珠台"),
    "无线明珠": ("明珠台", "明珠台"),
    "无线明珠台": ("明珠台", "明珠台"),
    "gdtv体育": ("广东体育", "广东体育"),
    "广东体育频道": ("广东体育", "广东体育"),
    "上海东方卫视": ("东方卫视", "东方卫视"),
    "福建东南卫视": ("东南卫视", "东南卫视"),
    "旅游卫视": ("海南卫视", "海南卫视"),
    "南方卫视": ("大湾区卫视", "大湾区卫视"),
    "广东南方卫视": ("大湾区卫视", "大湾区卫视"),
    "btv北京卫视": ("北京卫视", "北京卫视"),
    "brtv北京卫视": ("北京卫视", "北京卫视"),
}

DEFAULT_LITE_ORDER: tuple[str, ...] = (
    "cctv1", "cctv2", "cctv3", "cctv4", "cctv5", "cctv5+", "cctv6", "cctv7", "cctv8", "cctv9",
    "cctv10", "cctv11", "cctv12", "cctv13", "cctv14", "cctv15", "cctv16", "cctv17", "cctv4k", "cctv8k",
    "cgtn", "cgtn纪录", "湖南卫视", "浙江卫视", "江苏卫视", "东方卫视", "北京卫视", "广东卫视", "深圳卫视", "山东卫视",
    "四川卫视", "湖北卫视", "安徽卫视", "河南卫视", "天津卫视", "重庆卫视", "东南卫视", "江西卫视", "辽宁卫视", "黑龙江卫视",
    "吉林卫视", "河北卫视", "山西卫视", "陕西卫视", "广西卫视", "云南卫视", "贵州卫视", "海南卫视", "甘肃卫视", "青海卫视",
    "宁夏卫视", "新疆卫视", "西藏卫视", "内蒙古卫视", "大湾区卫视", "凤凰中文", "凤凰资讯", "凤凰香港", "翡翠台", "明珠台",
    "广东体育", "五星体育", "金鹰卡通", "卡酷少儿", "嘉佳卡通", "第一财经",
)

_POISON_URL_RE = re.compile(r"/(?:placard|testcard|offline|expired|ban|copyright_block|error_loop)(?:[._/-]|$)", re.I)


class _BitReader:
    __slots__ = ("b", "n", "p")

    def __init__(self, rbsp: bytes) -> None:
        self.b, self.n, self.p = rbsp, len(rbsp) * 8, 0

    def u(self, k: int) -> int:
        if k <= 0 or self.p + k > self.n:
            if k == 0:
                return 0
            raise EOFError
        v = 0
        for _ in range(k):
            v = (v << 1) | ((self.b[self.p >> 3] >> (7 - (self.p & 7))) & 1)
            self.p += 1
        return v

    def skip(self, k: int) -> None:
        if self.p + k > self.n:
            raise EOFError
        self.p += k

    def ue(self) -> int:
        z = 0
        while self.u(1) == 0:
            z += 1
            if z > 31:
                raise ValueError
        return ((1 << z) - 1 + self.u(z)) if z else 0

    def se(self) -> int:
        v = self.ue()
        return ((v + 1) >> 1) if (v & 1) else -(v >> 1)


def _unescape_rbsp(nal: bytes, limit: int = 160) -> bytes:
    out, i, end = bytearray(), 0, min(len(nal), limit)
    while i < end:
        if i + 2 < end and nal[i] == 0 and nal[i + 1] == 0 and nal[i + 2] == 3:
            out.append(0)
            out.append(0)
            i += 3
        else:
            out.append(nal[i])
            i += 1
    return bytes(out)


def parse_h264_sps(nal_body: bytes) -> tuple[int, int, int]:
    """Parse H.264 SPS RBSP (excluding 1B NAL header) -> (width, height, fps)."""
    br = _BitReader(_unescape_rbsp(nal_body))
    prof = br.u(8)
    br.skip(16)
    br.ue()
    chroma = 1
    if prof in (100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134, 135):
        chroma = br.ue()
        if chroma == 3:
            br.skip(1)
        br.ue()
        br.ue()
        br.skip(1)
        if br.u(1):
            for idx in range(8 if chroma != 3 else 12):
                if br.u(1):
                    nxt, last = 8, 8
                    for _ in range(16 if idx < 6 else 64):
                        if nxt != 0:
                            nxt = (last + br.se() + 256) % 256
                        last = nxt if nxt != 0 else last
    br.ue()
    poc = br.ue()
    if poc == 0:
        br.ue()
    elif poc == 1:
        br.skip(1)
        br.se()
        br.se()
        for _ in range(min(br.ue(), 256)):
            br.se()
    br.ue()
    br.skip(1)
    w_mbs, h_units, mbs_only = br.ue(), br.ue(), br.u(1)
    if not mbs_only:
        br.skip(1)
    br.skip(1)
    cl = cr = ct = cb = 0
    if br.u(1):
        cl, cr, ct, cb = br.ue(), br.ue(), br.ue(), br.ue()
    sub_w = 1 if chroma in (0, 3) else 2
    sub_h = (2 if chroma == 1 else 1) * (2 - mbs_only)
    w = (w_mbs + 1) * 16 - sub_w * (cl + cr)
    h = (2 - mbs_only) * (h_units + 1) * 16 - sub_h * (ct + cb)
    if not (160 <= w <= 8192 and 120 <= h <= 4352 and (w & 1) == 0 and (h & 1) == 0):
        return 0, 0, 0
    fps = 0
    try:
        if br.u(1):
            if br.u(1) and br.u(8) == 255:
                br.skip(32)
            if br.u(1):
                br.skip(1)
            if br.u(1):
                br.skip(4)
                if br.u(1):
                    br.skip(24)
            if br.u(1):
                br.ue()
                br.ue()
            if br.u(1):
                units, scale = br.u(32), br.u(32)
                if units > 0 and scale > 0:
                    rf = scale / (2.0 * units)
                    if rf < 18.0 and (scale / units) <= 120.5:
                        rf = scale / float(units)
                    if 10.0 <= rf <= 120.5:
                        fps = int(round(rf))
    except (EOFError, ValueError):
        pass
    return w, h, fps


def parse_hevc_sps(nal_body: bytes) -> tuple[int, int]:
    """Parse H.265/HEVC SPS RBSP (excluding 2B NAL header) -> (width, height)."""
    br = _BitReader(_unescape_rbsp(nal_body))
    br.skip(4)
    max_sub = br.u(3)
    br.skip(1 + 96)
    sub_flags = [(br.u(1), br.u(1)) for _ in range(max_sub)]
    if max_sub > 0:
        br.skip((8 - max_sub) * 2)
    for pp, lp in sub_flags:
        if pp:
            br.skip(88)
        if lp:
            br.skip(8)
    br.ue()
    chroma = br.ue()
    if chroma == 3:
        br.skip(1)
    w, h = br.ue(), br.ue()
    if br.u(1):
        wl, wr, wt, wb = br.ue(), br.ue(), br.ue(), br.ue()
        w -= (2 if chroma in (1, 2) else 1) * (wl + wr)
        h -= (2 if chroma == 1 else 1) * (wt + wb)
    return (w, h) if (160 <= w <= 8192 and 120 <= h <= 4352 and (w & 1) == 0 and (h & 1) == 0) else (0, 0)


def _decode_dvb_str(raw: bytes) -> str:
    if not raw:
        return ""
    b = raw[1:] if raw[0] < 0x20 else raw
    for enc in (("utf-8", "gb18030") if raw[0] == 0x15 else (("big5", "utf-8") if raw[0] == 0x14 else ("utf-8", "gb18030"))):
        try:
            return b.decode(enc).strip()
        except UnicodeDecodeError:
            continue
    return b.decode("gb18030", errors="ignore").strip()


def _parse_sdt_section(sec: bytes) -> str:
    if len(sec) < 15 or sec[0] != 0x42:
        return ""
    slen = min(len(sec), 3 + (((sec[1] & 0x0F) << 8) | sec[2]) - 4)
    pos = 11
    while pos + 5 <= slen:
        dlen = ((sec[pos + 3] & 0x0F) << 8) | sec[pos + 4]
        dp, dend = pos + 5, min(slen, pos + 5 + dlen)
        while dp + 2 <= dend:
            tag, l0 = sec[dp], sec[dp + 1]
            if tag == 0x48 and dp + 2 + l0 <= dend and l0 >= 3:
                d = sec[dp + 2 : dp + 2 + l0]
                np = 2 + d[1]
                if np < len(d) and (nm := _decode_dvb_str(d[np + 1 : np + 1 + d[np]])):
                    return nm
            dp += 2 + l0
        pos += 5 + dlen
    return ""


def _iter_nals(buf: bytes):
    i, n = 0, len(buf) - 4
    while i < n:
        idx = buf.find(b"\x00\x00\x01", i)
        if idx < 0:
            break
        nxt = buf.find(b"\x00\x00\x01", idx + 3)
        end = nxt if nxt >= 0 else len(buf)
        if idx + 3 < end:
            yield buf[idx + 3 : min(end, idx + 180)]
        i = idx + 3


@functools.lru_cache(maxsize=256)
def inspect_ts_bitstream(data: bytes) -> tuple[int, int, int, str, str]:
    """Zero-FFmpeg MPEG-TS PAT/PMT/SDT + H.264/HEVC SPS parser -> (width, height, fps, codec, sdt_name)."""
    n = len(data)
    if n < TS_PKT * 3:
        return 0, 0, 0, "", ""
    sync = next((i for i in range(min(n - TS_PKT * 2, TS_PKT * 3)) if data[i] == TS_SYNC and data[i + TS_PKT] == TS_SYNC and data[i + TS_PKT * 2] == TS_SYNC), -1)
    if sync < 0:
        return 0, 0, 0, "", ""
    pmt_pids: set[int] = set()
    vid_codecs: dict[int, str] = {}
    psi_bufs: dict[int, bytearray] = {}
    pes_bufs: dict[int, bytearray] = collections.defaultdict(bytearray)
    sdt_name = ""
    for off in range(sync, min(n - TS_PKT + 1, sync + TS_PKT * 88), TS_PKT):
        if data[off] != TS_SYNC:
            break
        pusi = bool(data[off + 1] & 0x40)
        pid = ((data[off + 1] & 0x1F) << 8) | data[off + 2]
        afc = (data[off + 3] >> 4) & 0x03
        if pid == 0x1FFF or not (afc & 0x01):
            continue
        p = off + 4 + ((1 + data[off + 4]) if (afc & 0x02) else 0)
        if p >= off + TS_PKT:
            continue
        pay = data[p : off + TS_PKT]
        if pid == 0 or pid == 0x0011 or pid in pmt_pids:
            if pusi:
                ptr = pay[0]
                psi_bufs[pid] = bytearray(pay[1 + ptr :])
            elif pid in psi_bufs:
                psi_bufs[pid].extend(pay)
            sec = psi_bufs.get(pid)
            if not sec or len(sec) < 8:
                continue
            need = 3 + (((sec[1] & 0x0F) << 8) | sec[2])
            if len(sec) < need:
                continue
            if pid == 0 and sec[0] == 0x00:
                for q in range(8, need - 4, 4):
                    if ((sec[q] << 8) | sec[q + 1]) != 0:
                        pmt_pids.add(((sec[q + 2] & 0x1F) << 8) | sec[q + 3])
            elif pid == 0x0011 and not sdt_name:
                sdt_name = _parse_sdt_section(bytes(sec[:need]))
            elif pid in pmt_pids and sec[0] == 0x02 and need >= 16:
                q = 12 + (((sec[10] & 0x0F) << 8) | sec[11])
                while q + 5 <= need - 4:
                    st, epid, ilen = sec[q], ((sec[q + 1] & 0x1F) << 8) | sec[q + 2], ((sec[q + 3] & 0x0F) << 8) | sec[q + 4]
                    if st in (0x1B, 0x24, 0x02, 0x42):
                        vid_codecs[epid] = "HEVC" if st == 0x24 else ("H264" if st == 0x1B else "MPEG2")
                    q += 5 + ilen
        elif len(pes_bufs[pid]) < 12288:
            pes_bufs[pid].extend(pay)
    codec = "HEVC" if "HEVC" in vid_codecs.values() else (next(iter(vid_codecs.values()), ""))
    cand_pids = [*vid_codecs.keys(), *(k for k in pes_bufs if k not in vid_codecs)]
    for cpid in cand_pids:
        hint = vid_codecs.get(cpid, "")
        for nal in _iter_nals(bytes(pes_bufs[cpid])):
            b0 = nal[0]
            if (b0 & 0x80) != 0:
                continue
            if hint != "H264" and len(nal) >= 8 and ((b0 >> 1) & 0x3F) == 33 and (nal[1] & 0x07) >= 1:
                try:
                    w, h = parse_hevc_sps(nal[2:])
                    if w and h:
                        return w, h, 0, "HEVC", sdt_name
                except (EOFError, ValueError):
                    pass
            if hint != "HEVC" and len(nal) >= 6 and (b0 & 0x1F) == 7 and ((b0 >> 5) & 0x03) != 0:
                try:
                    w, h, fps = parse_h264_sps(nal[1:])
                    if w and h:
                        return w, h, fps, "H264", sdt_name
                except (EOFError, ValueError):
                    pass
    return 0, 0, 0, codec, sdt_name


def load_v4_rules(root: pathlib.Path) -> tuple[dict[str, tuple[str, str]], tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    """Load optional sources/{alias,blacklist,whitelist,template_cn_lite}.txt merged with built-in defaults."""
    reset_vote_state()
    sdir = root / "sources"
    aliases = dict(DEFAULT_ALIASES)
    if (ap := sdir / "alias.txt").exists():
        for ln in ap.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            if (s := ln.strip()) and not s.startswith("#") and "," in s:
                parts = [x.strip() for x in s.split(",") if x.strip()]
                if len(parts) >= 2:
                    canon_disp = parts[0]
                    canon_key = re.sub(r"[\s\-_.()\[\]（）【】]+", "", canon_disp.lower())
                    for al in parts:
                        ak = re.sub(r"[\s\-_.()\[\]（）【】]+", "", al.lower())
                        if ak:
                            aliases[ak] = (canon_key, canon_disp)
    bl = tuple(
        s.lower()
        for raw in ((sdir / "blacklist.txt").read_text(encoding="utf-8-sig", errors="replace").splitlines() if (sdir / "blacklist.txt").exists() else ())
        if (s := raw.strip()) and not s.startswith("#")
    )
    wl = tuple(
        s.lower()
        for raw in ((sdir / "whitelist.txt").read_text(encoding="utf-8-sig", errors="replace").splitlines() if (sdir / "whitelist.txt").exists() else ())
        if (s := raw.strip()) and not s.startswith("#")
    )
    lite_keys: list[str] = []
    if (tp := sdir / "template_cn_lite.txt").exists():
        for ln in tp.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            if (s := ln.strip()) and not s.startswith("#") and not s.endswith("#genre#"):
                ch = s.split(",", 1)[1].strip() if "," in s else s
                nk = re.sub(r"[\s\-_.()\[\]（）【】]+", "", ch.lower())
                nk = aliases.get(nk, (nk, ch))[0]
                if nk and nk not in lite_keys:
                    lite_keys.append(nk)
    return aliases, bl, wl, (tuple(lite_keys) if lite_keys else DEFAULT_LITE_ORDER)


def is_blacklisted_url(url: str, extra_bl: tuple[str, ...] = ()) -> bool:
    low = url.lower()
    return bool(_POISON_URL_RE.search(low) or (extra_bl and any(b in low for b in extra_bl)))


_AUDIO_NAME_RE = re.compile(r"伴音|半音|广播(?!电视)|电台|纯音频|音频版|(?<!美国)(?<!德国)(?<!俄罗斯)之声|(?:^|[^a-z0-9])(?:fm|am)\s*\d{2,4}(?:\.\d)?(?:[^a-z0-9]|$)", re.I)
_AUDIO_URL_RE = re.compile(r"/audio/|satellitepull\.cnr\.cn|ngcdn\d*\.cnr\.cn|sk\.cri\.cn|qingting\.fm|xmcdn\.com|ajmide\.com|lizhi\.fm|radiolive|audiolive|sdradio|taiwan-radio\.tw|uforadio\.com|anison\.fm|/fm\d{2,4}[._/]", re.I)


@functools.lru_cache(maxsize=65536)
def is_audio_stream(name: str, group: str = "", url: str = "") -> bool:
    return bool(_AUDIO_NAME_RE.search(name) or (group and _AUDIO_NAME_RE.search(group)) or (url and _AUDIO_URL_RE.search(url)))


_VALID_CCTV_IDS = frozenset({*(str(i) for i in range(1, 18)), "5+", "4k", "8k"})
_CC_TV_US_RE = re.compile(r"^cc[\s\-_]+tv\b", re.I)
_CCTV_UHD_ANY_RE = re.compile(r"(?:^|[\s\[\]()（）【】\-_])cctv[\s\-_]*(4k|8k)(?![0-9a-z])", re.I)
_CCTV_STRIP_RE = re.compile(r"[\(\[（【][^)\]）】]*[\)\]）】]|\b(?:8k|4k|uhd|fhd|hd|sd|2160p|1080[pi]|720[pi]|576[pi]|[56]0fps|hevc|h\.?26[45]|ipv[46])\b|超高清|高清|超清|标清|高码", re.I)
_CCTV_EXACT_RE = re.compile(r"^cctv0*(\d{1,2}\+?)(plus)?(?:综合|财经|综艺|中文国际|亚洲|欧洲|美洲|体育赛事|体育|电影|国防军事|军事农业|电视剧|纪录|科教|戏曲|社会与法|新闻|少儿|音乐|奥林匹克|农业农村)?(?:频道|台)?$")
_URL_CCTV_SLUG_RE = re.compile(r"(?<![a-z0-9])cctv[-_]?0*(\d{1,2}\+?|[48]k)(plus)?(?=$|[^a-z0-9]|hd|sd|fhd|uhd|gq|bq|live|m3u8)")
_GENERIC_SDT_RE = re.compile(r"^(?:service|program|channel|stream|ch|tv|prog|enc|live|hls|iptv|test|av|hd|sd|uhd|ffmpeg|lavf)[\s\-_]*\d*$", re.I)
_ZH_HAS_RE = re.compile(r"[\u4e00-\u9fff]")
_SAT_NAME_RE = re.compile(r"([\u4e00-\u9fff]{2,5})卫视")
_SAT_PROV_ALIASES = {"东方": "上海", "上海东方": "上海", "东南": "福建", "福建东南": "福建", "旅游": "海南", "大湾区": "广东", "南方": "广东", "广东南方": "广东", "农林": "陕西", "陕西农林": "陕西", "兵团": "新疆", "延边": "吉林", "康巴": "四川", "安多": "青海", "厦门": "厦门", "深圳": "深圳"}
_PROVINCE_NAMES = ("北京", "上海", "天津", "重庆", "广东", "广州", "深圳", "浙江", "江苏", "山东", "四川", "湖北", "湖南", "河南", "河北", "福建", "福州", "厦门", "安徽", "江西", "辽宁", "黑龙江", "吉林", "陕西", "山西", "云南", "贵州", "广西", "海南", "内蒙古", "宁夏", "甘肃", "青海", "新疆", "西藏")
_OFFICIAL_DOMAIN_PROVS: tuple[tuple[str, str], ...] = (
    ("cztv.com", "浙江"), ("cztvcloud.com", "浙江"), ("gztv.com", "广州"), ("gdtv.cn", "广东"),
    ("zohi.tv", "福州"), ("jlntv.cn", "吉林"), ("hebtv.com", "河北"), ("iqilu.com", "山东"),
    ("hndt.com", "河南"), ("vojs.cn", "江苏"), ("jstv.com", "江苏"), ("rbc.cn", "北京"),
    ("btime.com", "北京"), ("kankanews.com", "上海"), ("sctv.com", "四川"), ("ysxtv.cn", "营山"),
    ("cbg.cn", "重庆"), ("hbtv.com.cn", "湖北"), ("hljtv.com", "黑龙江"), ("jxntv.cn", "江西"),
    ("ahtv.cn", "安徽"), ("yntv.cn", "云南"), ("gzstv.com", "贵州"), ("hnntv.cn", "海南"),
    ("nmtv.cn", "内蒙古"), ("sxrtv.com", "山西"), ("sxtvs.com", "陕西"),
)
_MULTI_TENANT_HOSTS = ("jsdelivr.net", "githubusercontent.com", "myalicdn.com", "miguvideo.com", "cctv.cn", "cctvplus.com", "jdshipin.com", "ottiptv.cc")
_URL_VOTES: dict[str, collections.Counter[str]] = {}
_URL_VOTED_SRCS: dict[str, set[str]] = {}


def reset_vote_state() -> None:
    _URL_VOTES.clear()
    _URL_VOTED_SRCS.clear()
    is_mismatched_channel_url.cache_clear()


def split_extinf(inf_body: str) -> tuple[str, str]:
    if '"' not in inf_body and "'" not in inf_body:
        meta, _, tail = inf_body.partition(",")
        return meta, tail
    q = ""
    for i, ch in enumerate(inf_body):
        if q:
            if ch == q:
                q = ""
        elif ch in ('"', "'"):
            q = ch
        elif ch == ",":
            return inf_body[:i], inf_body[i + 1 :]
    return inf_body, ""


@functools.lru_cache(maxsize=32768)
def extract_cctv_id(name: str) -> str:
    t = name.strip()
    if not t or _CC_TV_US_RE.match(t) or is_audio_stream(t):
        return ""
    if mu := _CCTV_UHD_ANY_RE.search(t):
        return mu[1].lower()
    comp = re.sub(r"[\s\-_.()\[\]（）【】·:：,，]+", "", _CCTV_STRIP_RE.sub(" ", t).lower())
    if m := _CCTV_EXACT_RE.match(comp):
        cid = m[1] + ("+" if m[2] and not m[1].endswith("+") else "")
        return cid if cid in _VALID_CCTV_IDS else ""
    return ""


@functools.lru_cache(maxsize=32768)
def extract_sat_province(name: str) -> str:
    if m := _SAT_NAME_RE.search(name):
        raw = m[1]
        if raw in _SAT_PROV_ALIASES:
            return _SAT_PROV_ALIASES[raw]
        for p in _PROVINCE_NAMES:
            if raw.startswith(p) or raw.endswith(p):
                return p
        return raw
    return ""


@functools.lru_cache(maxsize=65536)
def is_mismatched_channel_url(name: str, url: str) -> bool:
    if not name or not url:
        return False
    low_n, low_u = name.lower(), url.lower()
    if "239.253.254.89:8000" in low_u and "天津" not in low_n:
        return True
    if ("id=rthk" in low_u or "/rthk" in low_u) and not any(k in low_n for k in ("rthk", "港台", "香港电台")):
        return True
    if "/gfjs." in low_u and not any(k in low_n for k in ("cctv", "国防", "军事")):
        return True
    want_cctv = extract_cctv_id(name)
    if want_cctv:
        for um in _URL_CCTV_SLUG_RE.finditer(low_u):
            got = um[1] + ("+" if um[2] and not um[1].endswith("+") else "")
            if got in _VALID_CCTV_IDS and got != want_cctv:
                return True
    p = low_u.find("://")
    host = (low_u[p + 3 :] if p >= 0 else low_u).split("/", 1)[0].split(":", 1)[0]
    for dom, dom_prov in _OFFICIAL_DOMAIN_PROVS:
        if host == dom or host.endswith("." + dom):
            if want_cctv or low_n.startswith("cgtn") or "央视" in low_n:
                return True
            if (sat_prov := extract_sat_province(name)) and sat_prov != dom_prov:
                return True
            break
    return False


def reconcile_sdt_channel(claimed_name: str, sdt_name: str) -> str:
    s = sdt_name.strip()
    if len(s) < 2 or s.isdigit() or _GENERIC_SDT_RE.match(s):
        return ""
    cl = claimed_name.strip()
    if not cl or cl.startswith(("http://", "https://")) or cl.isdigit() or cl.lower().startswith(("unknown", "stream", "channel")):
        return s
    c_cctv, s_cctv = extract_cctv_id(cl), extract_cctv_id(s)
    if s_cctv and c_cctv != s_cctv:
        return f"CCTV-{s_cctv.upper()}"
    c_sat, s_sat = extract_sat_province(cl), extract_sat_province(s)
    if s_sat and c_sat != s_sat:
        return s
    if c_cctv and _ZH_HAS_RE.search(s) and not any(k in s.lower() for k in ("cctv", "cgtn", "央视", "中央")):
        return s
    if c_sat and _ZH_HAS_RE.search(s):
        for p in _PROVINCE_NAMES:
            if s.startswith(p) and p != c_sat:
                return s
    return ""


def vote_and_reconcile_entry(ex, inc, infer_grp_fn) -> None:
    u = ex.url
    srcs = _URL_VOTED_SRCS.get(u)
    if srcs is None:
        srcs = set()
        _URL_VOTED_SRCS[u] = srcs
        cnt = collections.Counter()
        _URL_VOTES[u] = cnt
        if ex.name:
            cnt[ex.name] += 1
            if ex.source_url:
                srcs.add(ex.source_url)
    else:
        cnt = _URL_VOTES[u]
    inc_src = inc.source_url or f"__anon_{len(srcs)}"
    if inc_src not in srcs and inc.name:
        srcs.add(inc_src)
        cnt[inc.name] += 1
    if len(cnt) > 1:
        best = max(cnt.items(), key=lambda kv: (kv[1] + (0.6 if _ZH_HAS_RE.search(kv[0]) else 0.0), len(kv[0])))[0]
        if best != ex.name and (cnt[best] > cnt[ex.name] or (_ZH_HAS_RE.search(best) and not _ZH_HAS_RE.search(ex.name))):
            ex.name = best
            ex.group = infer_grp_fn(best, inc.group or ex.group)


def filter_playlist_anomalies(entries: list) -> list:
    if len(entries) < 4:
        return entries
    seen_gw_cctv: dict[tuple[str, str], str] = {}
    cctv_ids = [extract_cctv_id(e.name) for e in entries]
    for i, cid in enumerate(cctv_ids):
        if not cid:
            continue
        u = entries[i].url
        p = u.find("://")
        gw = (u[p + 3 :] if p >= 0 else u).split("/", 1)[0]
        prev_ok = i > 0 and (bool(cctv_ids[i - 1]) or entries[i - 1].group == "央视频道")
        next_ok = i + 1 < len(entries) and (bool(cctv_ids[i + 1]) or entries[i + 1].group == "央视频道")
        if (prev_ok or next_ok) and (gw, cid) not in seen_gw_cctv:
            seen_gw_cctv[(gw, cid)] = u
    if not seen_gw_cctv:
        return entries
    out = []
    for i, e in enumerate(entries):
        cid = cctv_ids[i]
        if cid:
            p = e.url.find("://")
            gw = (e.url[p + 3 :] if p >= 0 else e.url).split("/", 1)[0]
            first_u = seen_gw_cctv.get((gw, cid))
            if first_u and first_u != e.url:
                prev_c = i > 0 and bool(cctv_ids[i - 1])
                next_c = i + 1 < len(entries) and bool(cctv_ids[i + 1])
                if not prev_c and not next_c:
                    continue
        out.append(e)
    return out


def prioritize_diverse_hosts(sorted_routes: list) -> list:
    if len(sorted_routes) <= 2:
        return sorted_routes
    vid_p1, vid_p2, aud_all = [], [], []
    seen_hosts: set[str] = set()
    for r in sorted_routes:
        if is_audio_stream(r.name, r.group, r.url):
            aud_all.append(r)
            continue
        p = r.url.find("://")
        host = (r.url[p + 3 :] if p >= 0 else r.url).split("/", 1)[0].rsplit(":", 1)[0] if "]" not in r.url else (r.url[p + 3 :] if p >= 0 else r.url).split("/", 1)[0].split("]", 1)[0] + "]"
        if any(host.endswith(m) for m in _MULTI_TENANT_HOSTS) or host not in seen_hosts:
            seen_hosts.add(host)
            vid_p1.append(r)
        else:
            vid_p2.append(r)
    return [*vid_p1, *vid_p2, *aud_all]


BACKUP_PROBE_PER_CHANNEL, BACKUP_PROBE_CAP = 6, 8_000


def url_stability_id(url: str) -> str:
    return f"{zlib.crc32(url.encode('utf-8')) & 0xFFFFFFFF:08x}"


def consecutive_success_count(mask: int) -> int:
    n, bits = 0, int(mask) & 0xFF
    while bits & 1:
        n, bits = n + 1, bits >> 1
    return n


def url_success_streak(url: str, stability_map: dict[str, list[int]]) -> int:
    rec = stability_map.get(url_stability_id(url))
    return consecutive_success_count(rec[0]) if rec else 0


def promote_consecutive_success_route(routes: list, stability_map: dict[str, list[int]]) -> list:
    """Keep current order unless a later route has a strictly longer recent success streak."""
    if len(routes) <= 1:
        return routes
    best_i, best_s = 0, url_success_streak(routes[0].url, stability_map)
    for i in range(1, len(routes)):
        streak = url_success_streak(routes[i].url, stability_map)
        if streak > best_s:
            best_i, best_s = i, streak
    if best_i == 0:
        return routes
    chosen = routes[best_i]
    return [chosen, *[route for i, route in enumerate(routes) if i != best_i]]


def single_line_channel_keys(entries: list, name_fn) -> set[str]:
    counts: dict[str, int] = collections.Counter(name_fn(e.name) for e in entries)
    return {key for key, n in counts.items() if n == 1}


def index_channel_leftovers(by_url: dict, queued_entries: list, *, adult_fn, name_fn) -> dict[str, list]:
    queued = {e.url for e in queued_entries}
    leftovers: dict[str, list] = collections.defaultdict(list)
    for entry in by_url.values():
        if entry.url in queued or adult_fn(entry):
            continue
        leftovers[name_fn(entry.name)].append(entry)
    return leftovers


def _backup_host(url: str) -> str:
    rest = url.split("://", 1)[-1]
    return rest.split("/", 1)[0]


def select_backup_probe_entries(
    healthy_entries: list,
    leftovers: dict[str, list],
    *,
    name_fn,
    adult_fn,
    stability_map: dict[str, list[int]],
    prev_single: set[str] | None = None,
    per_channel: int = BACKUP_PROBE_PER_CHANNEL,
    cap: int = BACKUP_PROBE_CAP,
    quality_fn=None,
) -> list:
    """Pick unqueued same-channel candidates for channels with at most one healthy line.

    Local retest files are not available during sync, so need is inferred from this
    run's probe: 0 healthy lines on a previously single-line channel, or exactly 1
    healthy line. Adult entries are ignored. Caps keep this off the global queue.
    """
    counts: dict[str, int] = collections.Counter()
    sole: dict[str, object] = {}
    for entry in healthy_entries:
        if adult_fn(entry):
            continue
        key = name_fn(entry.name)
        counts[key] = counts.get(key, 0) + 1
        sole[key] = entry
    prev_single = prev_single or set()
    ranked: list[tuple[int, int, str]] = []
    for key in set(counts) | prev_single:
        n_ok = counts.get(key, 0)
        if n_ok > 1 or not leftovers.get(key):
            continue
        if n_ok == 0 and key not in prev_single:
            continue
        streak = url_success_streak(sole[key].url, stability_map) if n_ok == 1 else 0
        ranked.append((0 if n_ok == 0 else (1 if streak < 3 else 2), streak, key))
    ranked.sort()
    picked: list = []
    for _, _, key in ranked:
        if len(picked) >= cap:
            break
        ordered = sorted(
            leftovers.get(key) or [],
            key=lambda e: (
                quality_fn(e) if quality_fn else 0,
                -len(getattr(e, "source_urls", None) or ()),
                -int(getattr(e, "bitrate_kbps", 0) or 0),
                e.url,
            ),
        )
        seen_hosts = {_backup_host(sole[key].url)} if counts.get(key)==1 else set()
        primary, secondary = [], []
        for entry in ordered:
            host = _backup_host(entry.url)
            (primary if host not in seen_hosts else secondary).append(entry)
            seen_hosts.add(host)
        for entry in [*primary, *secondary][:per_channel]:
            if len(picked) >= cap:
                break
            picked.append(entry)
    return picked


def load_stability_table(root: pathlib.Path) -> dict[str, list[int]]:
    p = root / "playlists" / ".stability.json"
    if not p.exists():
        return {}
    try:
        obj = json.loads(p.read_text(encoding="utf-8"))
        return {str(k): [int(v[0]) & 0xFF, int(v[1])] for k, v in obj.items() if isinstance(v, list) and len(v) == 2} if isinstance(obj, dict) else {}
    except Exception:  # noqa: BLE001
        return {}


def update_and_save_stability(root: pathlib.Path, prev: dict[str, list[int]], healthy_latencies: dict[str, int], *, cap: int = 36000, checked=None) -> dict[str, list[int]]:
    nxt: dict[str, list[int]] = {}
    for uid, lat in healthy_latencies.items():
        old = prev.get(uid)
        mask = (((old[0] << 1) | 1) & 0xFF) if old else 1
        ewma = int(old[1] * 0.6 + lat * 0.4) if old else lat
        nxt[uid] = [mask, ewma]
    for uid, old in prev.items():
        if checked is not None and uid not in checked and uid not in nxt:
            nxt[uid] = old
        elif uid not in nxt and (m := (old[0] << 1) & 0xFF):
            nxt[uid] = [m, old[1]]
    if len(nxt) > cap:
        nxt = dict(sorted(nxt.items(), key=lambda kv: (kv[0] not in healthy_latencies, -kv[1][0].bit_count(), kv[1][1]))[:cap])
    out_p = root / "playlists" / ".stability.json"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_p.with_name(".stability.json.tmp")
    tmp.write_text(json.dumps(nxt, separators=(",", ":")), encoding="utf-8")
    tmp.replace(out_p)
    return nxt


def build_lite_and_provinces(
    entries: list,
    *,
    norm_fn,
    lite_order: tuple[str, ...] = DEFAULT_LITE_ORDER,
    lite_per_ch: int = 20,
) -> tuple[list, dict[str, tuple[str, list]]]:
    """Build template-ordered cn_lite entries + 31 provincial sub-playlists from packaged normal entries."""
    by_norm: dict[str, list] = collections.defaultdict(list)
    prov_buckets: dict[str, list] = {slug: [] for slug, _, _ in PROVINCE_SPECS}
    for e in entries:
        nk = norm_fn(e.name)
        if not is_audio_stream(e.name, e.group, e.url) and len(by_norm[nk]) < lite_per_ch:
            by_norm[nk].append(e)
        hay = f"{e.name} {e.group}".lower()
        for slug, _, rx in PROVINCE_SPECS:
            if rx.search(hay):
                prov_buckets[slug].append(e)
    lite = [e for nk in lite_order for e in by_norm.get(nk, ())]
    provs = {slug: (label, sorted(prov_buckets[slug], key=lambda x: is_audio_stream(x.name, x.group, x.url))) for slug, label, _ in PROVINCE_SPECS if prov_buckets[slug]}
    return lite, provs


YSP_OFFICIAL_PIDS: tuple[tuple[str, str], ...] = (
    ("CCTV-1", "600001859"), ("CCTV-2", "600001800"), ("CCTV-3", "600001801"), ("CCTV-4", "600001814"),
    ("CCTV-5", "600001818"), ("CCTV-5+", "600001817"), ("CCTV-6", "600108442"), ("CCTV-7", "600004092"),
    ("CCTV-8", "600001803"), ("CCTV-9", "600004078"), ("CCTV-10", "600001805"), ("CCTV-11", "600001806"),
    ("CCTV-12", "600001807"), ("CCTV-13", "600001811"), ("CCTV-14", "600001809"), ("CCTV-15", "600001815"),
    ("CCTV-16", "600098637"), ("CCTV-17", "600001810"), ("CCTV-4K", "600002264"), ("CCTV-8K", "600156816"),
    ("CGTN", "600014550"), ("CGTN法语", "600084704"), ("CGTN俄语", "600084758"), ("CGTN阿语", "600084782"),
    ("CGTN西语", "600084744"), ("CGTN纪录", "600084781"), ("北京卫视", "600002309"), ("江苏卫视", "600002521"),
    ("东方卫视", "600002483"), ("浙江卫视", "600002520"), ("湖南卫视", "600002475"), ("湖北卫视", "600002508"),
    ("广东卫视", "600002485"), ("广西卫视", "600002509"), ("黑龙江卫视", "600002498"), ("海南卫视", "600002506"),
    ("重庆卫视", "600002531"), ("深圳卫视", "600002481"), ("四川卫视", "600002516"), ("河南卫视", "600002525"),
    ("东南卫视", "600002484"), ("贵州卫视", "600002490"), ("江西卫视", "600002503"), ("辽宁卫视", "600002505"),
    ("安徽卫视", "600002532"), ("河北卫视", "600002493"), ("山东卫视", "600002513"), ("天津卫视", "600152137"),
    ("吉林卫视", "600190405"), ("陕西卫视", "600190400"), ("甘肃卫视", "600190408"), ("宁夏卫视", "600190737"),
    ("内蒙古卫视", "600190401"), ("云南卫视", "600190402"), ("山西卫视", "600190407"), ("青海卫视", "600190406"),
    ("西藏卫视", "600190403"), ("新疆卫视", "600152138"), ("CETV-1", "600171827"),
)


def _read_varint(buf: bytes, pos: int, end: int) -> tuple[int, int]:
    val, shift = 0, 0
    while pos < end and shift <= 63:
        b = buf[pos]
        pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, pos
        shift += 7
    raise ValueError("truncated varint")


def decode_ysp_epg_protobuf(buf: bytes) -> list[tuple[str, int, int]]:
    """Decode capi.yangshipin.cn/api/yspepg/program/{pid}/{YYYYMMDD} Protobuf -> [(title, start_sec, end_sec)]."""
    out: list[tuple[str, int, int]] = []
    pos, n = 0, len(buf)
    try:
        while pos < n:
            key, pos = _read_varint(buf, pos, n)
            field, wire = key >> 3, key & 7
            if wire == 0:
                _, pos = _read_varint(buf, pos, n)
            elif wire == 1:
                pos += 8
            elif wire == 5:
                pos += 4
            elif wire == 2:
                ln, pos = _read_varint(buf, pos, n)
                sub_end = pos + ln
                if sub_end > n:
                    break
                if field == 2:
                    sp, title, st, et = pos, "", 0, 0
                    while sp < sub_end:
                        sk, sp = _read_varint(buf, sp, sub_end)
                        sf, sw = sk >> 3, sk & 7
                        if sw == 0:
                            sv, sp = _read_varint(buf, sp, sub_end)
                            if sf == 3:
                                st = sv
                            elif sf == 4:
                                et = sv
                        elif sw == 2:
                            sl, sp = _read_varint(buf, sp, sub_end)
                            if sp + sl > sub_end:
                                break
                            if sf == 2:
                                title = buf[sp : sp + sl].decode("utf-8", errors="replace").strip()
                            sp += sl
                        elif sw == 1:
                            sp += 8
                        elif sw == 5:
                            sp += 4
                        else:
                            break
                    if title and st > 0 and et > st:
                        out.append((title, st, et))
                pos = sub_end
            else:
                break
    except ValueError:
        pass
    return out


def render_ysp_xmltv(items_by_channel: dict[str, list[tuple[str, int, int]]]) -> str:
    cst = dt.timezone(dt.timedelta(hours=8))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<tv generator-info-name="ysp-official">']
    for ch, progs in items_by_channel.items():
        if not progs:
            continue
        ec = html.escape(ch, quote=True)
        lines.append(f'<channel id="{ec}"><display-name>{ec}</display-name></channel>')
        for title, st, et in progs:
            s_str = dt.datetime.fromtimestamp(st, cst).strftime("%Y%m%d%H%M%S +0800")
            e_str = dt.datetime.fromtimestamp(et, cst).strftime("%Y%m%d%H%M%S +0800")
            lines.append(f'<programme start="{s_str}" stop="{e_str}" channel="{ec}"><title>{html.escape(title, quote=False)}</title></programme>')
    lines.append("</tv>")
    return "\n".join(lines)


def fetch_ysp_official_xmltv(*, days: tuple[int, ...] = (0, 1), timeout: float = 4.0, workers: int = 12) -> str:
    cst = dt.timezone(dt.timedelta(hours=8))
    now_cst = dt.datetime.now(cst)
    dates = [(now_cst + dt.timedelta(days=d)).strftime("%Y%m%d") for d in days]
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    hdrs = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.yangshipin.cn/"}

    def _one(task: tuple[str, str, str]) -> tuple[str, list[tuple[str, int, int]]]:
        ch, pid, ymd = task
        try:
            req = urllib.request.Request(f"https://capi.yangshipin.cn/api/yspepg/program/{pid}/{ymd}", headers=hdrs)
            with opener.open(req, timeout=timeout) as resp:
                return ch, decode_ysp_epg_protobuf(resp.read(262144))
        except Exception:  # noqa: BLE001
            return ch, []

    tasks = [(ch, pid, ymd) for ch, pid in YSP_OFFICIAL_PIDS for ymd in dates]
    by_ch: dict[str, list[tuple[str, int, int]]] = collections.defaultdict(list)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for ch, progs in ex.map(_one, tasks):
            if progs:
                by_ch[ch].extend(progs)
    return render_ysp_xmltv(by_ch) if by_ch else ""


def is_stable(mask: int) -> bool:
    # The last two runs succeeded, with at least four hits in eight runs.
    return (mask & 3) == 3 and mask.bit_count() >= 4


def probe_order(entries, history_map, quality_tier, normalize, bucket=None):
    ordered = sorted(entries, key=lambda e: (quality_tier(e), -len(e.source_urls or ()), -e.bitrate_kbps))
    proven, other = collections.deque(), collections.deque()
    for entry in ordered:
        history = history_map.get(url_stability_id(entry.url))
        (proven if history and is_stable(history[0]) else other).append(entry)
    # Prefer an additional host to another path on the same host.
    def host_key(e):
        return normalize(e.name), urllib.parse.urlsplit(e.url).hostname

    seen = {host_key(e) for e in proven}
    backups, repeats = collections.deque(), []
    for entry in other:
        key = host_key(entry)
        (repeats if key in seen else backups).append(entry)
        seen.add(key)
    if bucket:
        backups = collections.deque(sorted(backups, key=lambda e: bucket(e) not in ("cctv", "local")))
    backups.extend(repeats)
    other = backups
    while proven and other:
        for _ in range(min(3, len(proven))):
            yield proven.popleft()
        yield other.popleft()
    yield from proven
    yield from other


def channel_health(entries, history_map, profile):
    hosts = collections.defaultdict(set)
    stable = set()
    for e in entries:
        channel = profile(e.name)[0]
        host = urllib.parse.urlsplit(e.url).hostname
        channel_hosts = hosts[channel]
        if host:
            channel_hosts.add(host)
        if is_stable(history_map.get(url_stability_id(e.url), (0,))[0]):
            stable.add(channel)
    total = len(hosts)
    multi = sum(len(h) >= 2 for h in hosts.values())
    return {"channels": total, "stable_channels": len(stable), "multi_host_channels": multi,
            "stable_pct": percent(len(stable), total), "multi_host_pct": percent(multi, total)}


def percent(count, total):
    return round(100 * count / total, 2) if total else 0.0


class ProbeLanes:
    """One shared pool with guaranteed worker shares and work stealing."""
    def __init__(self, entries):
        self.queues = [collections.deque() for _ in range(3)]
        for entry in entries:
            self.queues[getattr(entry, "_probe_tier", 1)].append(entry)

    def take(self, worker):
        # 4:3:1 for protected/proven, ordinary and low-yield routes.
        # Idle workers borrow from other lanes, so no tier stalls the tail.
        lane = (0, 1, 0, 1, 0, 1, 0, 2)[worker % 8]
        for i in (lane, 0, 1, 2):
            if self.queues[i]:
                return self.queues[i].popleft()
        raise IndexError("empty probe lanes")


async def scan_lanes(entries, pool, probe_one, timeout, concurrency, budget, log_progress):
    lanes = ProbeLanes(entries)
    healthy = []
    total = len(entries)
    issued = done = 0

    async def worker(index):
        nonlocal issued, done
        while issued < total:
            if budget is not None and not budget.start():
                return
            item = lanes.take(index)
            issued += 1
            if budget is not None:
                budget.dispatched.append(item.url)
            memory = getattr(budget,"hosts",None)
            actual = timeout
            if memory:
                host = urllib.parse.urlsplit(item.url).hostname
                actual = memory.timeout(host, timeout, getattr(item,"_probe_tier",1))
                start = time.monotonic()
            activity = getattr(budget,"activity",None)
            if activity is not None:
                activity.append((time.monotonic_ns(),1))
            try:
                entry, ok = await probe_one(item, pool, actual, budget)
            finally:
                if activity is not None:
                    activity.append((time.monotonic_ns(),-1))
            if memory:
                memory.observe(host,getattr(entry,"latency_ms",None),ok,time.monotonic()-start)
            if ok:
                if getattr(budget,"mainland",False):
                    budget.losses.pop(urllib.parse.urlsplit(item.url).hostname,None)
                healthy.append(entry)
            done += 1
            if log_progress and (done % 2500 == 0 or done == total):
                print(f"[probe] {done}/{total} checked, healthy={len(healthy)}", flush=True)

    await asyncio.gather(*(worker(i) for i in range(min(total, max(1, concurrency)))))
    return healthy


class ProbeBudget:
    def __init__(self, deadline, retry_limit=0):
        self.deadline = deadline
        self.started = 0
        self.retry_limit = retry_limit
        self.dispatched = []
        self.losses = collections.Counter()
        self.network_detail = collections.Counter()
        self.metrics = collections.Counter()
        self.unreached = set()
        self.blocked_routes = set()
        self.review_routes = {}
        self.timeouts = []
        self.failures = collections.Counter()

    def start(self):
        if time.monotonic() >= self.deadline:
            return False
        self.started += 1
        return True


def failed_probe(entry, exc, budget):
    import socket
    if budget:
        kind = ("host_skip" if str(exc) == "dead host" else
                "dns_hold" if isinstance(exc,network_health.Deferred) else
                "tls" if isinstance(exc,network_health.HandshakeError) else
                "restricted" if isinstance(exc,PermissionError) else
                "timeout" if isinstance(exc, TimeoutError) else
                "dns" if isinstance(exc, socket.gaierror) else
                "network" if isinstance(exc, OSError) else "other")
        if getattr(budget,"mainland",False):
            if kind in ("host_skip","dns_hold","restricted"):
                budget.unreached.add(entry.url)
            elif kind in ("timeout","network","tls"):
                host = urllib.parse.urlsplit(entry.url).hostname
                budget.losses[host] += 1
                if kind=="network":
                    detail = {10061:"refused",111:"refused",61:"refused",10054:"reset",104:"reset",54:"reset",
                              10051:"unreachable",10065:"unreachable",101:"unreachable",113:"unreachable"}.get(
                                  getattr(exc,"winerror",None) or getattr(exc,"errno",None),"other")
                    budget.network_detail[detail] += 1
        budget.failures[kind] += 1
        if kind in ("timeout", "network", "dns","tls") and len(budget.timeouts) < budget.retry_limit:
            budget.timeouts.append(entry.url)
    return entry, False


def rejected(entry, budget, kind):
    if budget:
        budget.failures[kind] += 1
    return entry, False


def adapt_probe(workers, speed, base, current, n, hits, failures, remaining):
    """React to transport congestion, never treat an HTTP rejection as a timeout."""
    if n < 64:
        return speed, current, "small"
    lost = (failures["network"] + failures["dns"] + failures.get("tls",0)) / n
    slow = failures["timeout"] / n
    floor = max(1, workers // 2)
    if lost >= .25:
        return max(floor, int(speed*.75)), base, "network"
    if slow > .35:
        # Give slower responses a little headroom only well before the deadline.
        limit = min(base*1.15, base+.5) if remaining > 120 else base
        return max(floor, int(speed*.8)), limit, "timeout"
    if hits < n*.005 and slow+lost > .10:
        return max(floor, int(speed*.8)), base, "anomaly"
    if slow+lost < .15 and hits >= n*.04:
        return min(workers, speed+max(1, workers//8)), base, "clear"
    return speed, base, "steady"


def _run_partition(task):
    import copy
    entries, probe, timeout, workers, deadline, retry_cap, mainland = task
    cutoff = deadline - 2 * timeout
    budget = ProbeBudget(cutoff, retry_cap)
    budget.hosts = probe_tuning.Hosts()
    budget.mainland = mainland
    widths = []
    retry = ProbeBudget(cutoff - 6)
    retry.mainland = mainland
    budget.activity = retry.activity = [] if mainland else None
    feedback = collections.Counter()

    async def scan():
        passed = []
        recovered = 0
        pending = []
        speed, current = min(workers, 3*workers//4) if mainland and workers>=16 else workers, timeout
        size = probe_window(len(entries),workers)
        for pos in range(0, len(entries), size):
            if time.monotonic() >= cutoff:
                break
            chunk = entries[pos:pos+size]
            if mainland:
                # Only thin redundant cold hosts after sustained transport errors.
                # Never count deferred routes as measured, always retain periodic sentinels.
                selected = []
                for e in chunk:
                    host = urllib.parse.urlsplit(e.url).hostname
                    if probe_tuning.defer_host(budget.losses[host],getattr(e,"_probe_tier",1),e.url):
                        budget.hosts.adjustments["deferred"] += 1
                    else:
                        selected.append(e)
                if not selected:
                    continue
                chunk = selected
            widths.append(speed)
            before = budget.started
            previous = budget.failures.copy()
            budget.timeouts.clear()
            found = await probe([copy.copy(e) for e in chunk], timeout=current,
                                concurrency=speed, budget=budget)
            passed.extend(found)
            n = budget.started - before
            if not n:
                break
            # External probe functions can still follow the original prefix contract.
            if len(budget.dispatched) == before:
                budget.dispatched.extend(e.url for e in chunk[:n])
            delta = budget.failures - previous
            transport = delta["dns"] + delta["network"] + delta["timeout"] + delta["tls"]
            attempted_count = max(0,n-delta["host_skip"]-delta["dns_hold"]-delta["restricted"])
            anomalous = attempted_count >= 128 and len(found) < attempted_count * .005 and (transport > 0 or not delta)
            speed, current, reason = adapt_probe(workers, speed, timeout, current, attempted_count, len(found),
                                                 delta, cutoff-time.monotonic())
            if mainland:
                speed = probe_tuning.next_width(workers,widths[-1] if reason=="clear" else speed,reason,delta,attempted_count,len(found))
            feedback[reason] += 1
            left = max(0, retry_cap - retry.started - len(pending))
            if left and retry.deadline > time.monotonic() and (anomalous or budget.timeouts):
                if anomalous:
                    await asyncio.sleep(1)
                seen = {e.url for e in found}
                slow = set(budget.timeouts)
                attempted = set(budget.dispatched[before:])-budget.unreached
                candidates = [e for e in chunk if e.url in attempted and e.url not in seen and
                              (e.url in slow or anomalous)]
                limit = min(left, max(4, n // (20 if anomalous else 60)))
                if candidates:
                    sample = candidates[::max(1, len(candidates)//limit)][:limit]
                    pending.extend(sample)
            # Amortize the slowest retry across up to four consecutive primary batches.
            if pending and (anomalous or len(pending) >= speed*2 or pos//size%4==3
                            or pos+size>=len(entries) or n<len(chunk) or retry.deadline-time.monotonic()<60):
                if retry.deadline > time.monotonic():
                    extra = await probe([copy.copy(e) for e in pending], timeout=6,
                                        concurrency=max(2, speed//2), budget=retry)
                    passed.extend(extra)
                    recovered += len(extra)
                pending.clear()
            if n < len(chunk):
                break
        return passed, recovered

    passed, recovered = asyncio.run(scan())
    reached = {e.url for e in passed}
    dispatched = [u for u in budget.dispatched if u not in budget.unreached or u in reached]
    for key,count in budget.network_detail.items():
        budget.hosts.adjustments["network_"+key] += count
    return passed, dispatched, retry.started, recovered, budget.failures, budget.blocked_routes | retry.blocked_routes, budget.review_routes | retry.review_routes, feedback, widths, budget.hosts.adjustments, budget.activity, budget.metrics+retry.metrics


def probe_window(count, workers):
    # Larger batches reduce repeated pool setup and slow-tail waits. Keep
    # the existing concurrency limit and feedback interval on small jobs.
    return max(512, workers * (48 if count>=workers*128 and workers>=32 else 32))


def spread_hosts(entries, size):
    """Distribute large bursts across the same priority window, in host-local order."""
    for pos in range(0,len(entries),size):
        chunk = entries[pos:pos+size]
        queues = collections.defaultdict(collections.deque)
        for e in chunk:
            queues[urllib.parse.urlsplit(e.url).hostname].append(e)
        # Schedule heavy hosts regularly throughout the window, without grouping
        # the many single-URL hosts into a separate phase at the front.
        if queues and max(map(len,queues.values())) > 8:
            ranked = []
            single = 0
            total = sum(len(q) for q in queues.values() if len(q)<=8)
            for j,q in enumerate(queues.values()):
                for i,entry in enumerate(q):
                    if len(q)<=8:
                        ranked.append((single/total,j,entry))
                        single += 1
                    else:
                        ranked.append((i/len(q),j,entry))
            entries[pos:pos+size] = [e for _,_,e in sorted(ranked)]


def run_probes(entries, probe, timeout, workers, deadline, *, mainland=False):
    """Keep the original host affinity and count each distinct URL only once."""
    queued = len(entries)
    count = min(4, os.cpu_count() or 1, max(1, workers // 16)) if queued >= 1024 else 1
    parts = [[] for _ in range(count)]
    # Balance large hosts across workers without letting one host use
    # several connection pools. Retain priority within each partition.
    hosts = [urllib.parse.urlsplit(e.url).hostname or "" for e in entries]
    load = [0]*count
    owner = {}
    for host, size in collections.Counter(hosts).most_common():
        index = min(range(count), key=load.__getitem__)
        owner[host] = index
        load[index] += size
    for host, e in zip(hosts,entries):
        parts[owner[host]].append(e)
    active = max(1, sum(bool(part) for part in parts))
    tasks = [(part, probe, timeout, max(16, workers // active), deadline, max(1, min(2400, max(600, queued // 50)) // active), mainland)
             for part in parts if part]
    for part, _, _, speed, _, _, _ in tasks:
        spread_hosts(part,probe_window(len(part),speed))
    if len(tasks) > 1:
        with concurrent.futures.ProcessPoolExecutor(
                max_workers=active, mp_context=multiprocessing.get_context("spawn")) as executor:
            results = list(executor.map(_run_partition, tasks))
    else:
        results = list(map(_run_partition, tasks))
    passed = []
    checked = set()
    attempts = recovered = 0
    failures = collections.Counter()
    import channel_guard
    feedback = collections.Counter()
    widths, adjustments = [], collections.Counter()
    activity = []
    network = collections.Counter()
    for ok, dispatched, retries, saved, errors, blocked, review, signals, samples, counts, events, metrics in results:
        network.update(metrics)
        if events:
            activity.extend(events)
        widths.append(samples)
        adjustments.update(counts)
        feedback.update(signals)
        channel_guard.merge_evidence(blocked)
        channel_guard.merge_review(review)
        passed.extend(ok)
        failures.update(errors)
        checked.update(dispatched)
        attempts += retries
        recovered += saved
    entries[:] = [e for e in entries if e.url in checked]
    stats = {"probe_queued": queued, "probe_passed": len(passed),
             "probe_pass_pct": percent(len(passed), len(entries)),
             "probe_deferred": queued - len(entries), "probe_retries": attempts,
             "probe_recovered": recovered, "probe_failures": dict(failures)}
    def tiers(items):
        return dict(collections.Counter(("priority","normal","low")[getattr(e,"_probe_tier",1)]
                                        for e in items))
    stats["probe_feedback"] = dict(feedback)
    stats["probe_tuning"] = dict(host_adjustments=dict(adjustments),network=dict(network),
        **probe_tuning.activity_stats(activity),
        workers_by_partition=widths if mainland else [],
        initial=sum(w[0] for w in widths if w), ceiling=sum(t[3] for t in tasks))
    stats["probe_tiers"] = dict(checked=tiers(entries), passed=tiers(passed))
    print("[probe]", stats, flush=True)
    return passed, stats


def abnormal_result(normal, previous, stats):
    # Compare with the last normal publication, excluding adult and duplicate routes.
    previous_count = previous.get("published_streams", 0)
    if not isinstance(previous_count, int):
        previous_count = 0
    return (normal < max(50, previous_count * 0.5)
            or stats["probe_queued"] - stats["probe_deferred"] < min(78_000, stats["probe_queued"]))
