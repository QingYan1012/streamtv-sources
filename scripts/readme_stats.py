"""Render the replaceable data section of each README from the published snapshot."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re

LANGS = ("README.md", "README.en.md", "README.ja.md", "README.ko.md")
CDN = "https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main"
FAST = "https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main"
RAW = "https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main"
LABELS = {
    "live": "全部频道|All channels|全チャンネル|전체 채널",
    "cn_lite": "电视盒子精选|TV box essentials|テレビ向け厳選|TV 박스 추천",
    "domestic": "国内网络优选|Mainland China|中国本土向け|중국 본토용",
    "overseas": "海外网络优选|Outside mainland China|中国本土以外向け|중국 본토 외 지역용",
    "global": "双区通用|Both regions|両地域対応|두 지역 공통",
    "domestic_hq": "国内高清|Mainland China · HD|中国本土向け HD|중국 본토 HD",
    "overseas_hq": "海外高清|Overseas · HD|海外向け HD|해외 HD",
    "cn": "国内频道汇总|China collection|中国チャンネル|중국 채널 모음",
    "cn_cctv": "央视与 CGTN|CCTV and CGTN|CCTV・CGTN|CCTV 및 CGTN",
    "cn_local": "卫视与地方台|Satellite and local TV|衛星・地方局|위성 및 지역 방송",
    "cn_third": "其他中文频道|Other Chinese TV|その他の中国語放送|기타 중국어 채널",
    "cn_hq": "中文高清与高码率|Chinese HD and high bitrate|中国語 HD・高ビットレート|중국어 HD 및 고화질",
    "cn_ipv4": "中文 IPv4|Chinese IPv4|中国語 IPv4|중국어 IPv4",
    "cn_ipv6": "中文 IPv6|Chinese IPv6|中国語 IPv6|중국어 IPv6",
    "zh": "中文|Chinese|中国語|중국어",
    "en": "英语|English|英語|영어",
    "ja": "日语|Japanese|日本語|일본어",
    "ko": "韩语|Korean|韓国語|한국어",
    "multi": "其他语言|Other languages|その他の言語|기타 언어",
    "adult": "成人频道（18+）|Adult channels (18+)|成人向け（18+）|성인 전용 (18+)",
}


def stamp(value):
    try:
        return datetime.fromisoformat(value).astimezone(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
    except (TypeError, ValueError):
        return "—"


def render(root: Path, status: dict, index: int) -> str:
    def t(text):
        return text.split("|")[index]

    cats = status.get("categories", {})
    regions = status.get("regions", {})
    epg = status.get("epg", {})
    base = status.get("subscription_url", "").removesuffix("/live.m3u")
    if not re.fullmatch(r"https://gcore\.jsdelivr\.net/gh/[\w.-]+/[\w.-]+@[\w./-]+", base):
        base = CDN
    repo, branch = base.split("/gh/", 1)[1].rsplit("@", 1)
    raw = f"https://raw.githubusercontent.com/{repo}/{branch}"
    fast = base.replace("gcore.jsdelivr.net", "fastly.jsdelivr.net")

    def count(key):
        return f"{status.get(key, 0):,}"

    def links(stem, host):
        return f"[M3U]({host}/{stem}.m3u) · [TXT]({host}/{stem}.txt)"

    def table(keys):
        head = t("订阅|Playlist|プレイリスト|재생목록")
        number = t("线路|Streams|配信数|스트림")
        result = [f"| {head} | {number} | CDN | GitHub Raw |", "|---|---:|---|---|"]
        missing = []
        for key in keys:
            stem = key if key in ("live", "adult") else "playlists/" + key
            meta = status if key == "live" else status.get("adult", {}) if key == "adult" else cats.get(key, {})
            total = meta.get("streams", meta.get("published_streams", 0))
            region = key.removesuffix("_hq")
            state = regions.get(region, {}).get("state")
            label = t(LABELS[key])
            if state == "stale":
                label += " 🟡"
            if not total or not all((root / (stem + ext)).is_file() for ext in (".m3u", ".txt")):
                missing.append(label)
            else:
                result.append(f"| {label} | {total:,} | {links(stem, base)} | {links(stem, raw)} |")
        if missing:
            note = t("待发布|Not yet available|未配信|아직 제공되지 않음")
            result.extend(["", f"*{note} · " + " / ".join(missing) + "*"])
        return "\n".join(result)

    title = t("快速订阅|Quick subscriptions|すぐに視聴|빠른 구독")
    summary = t("更新于|Updated|更新|업데이트")
    channels = t("个频道|channels|チャンネル|개 채널")
    streams = t("条线路|streams|配信|개 스트림")
    intro = t("复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。|Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.|M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。|M3U 링크를 복사해 플레이어에 등록하세요. 지원하는 TV 박스에서는 TXT도 사용할 수 있습니다. CDN 갱신이 늦으면 GitHub Raw를 사용하세요.")
    lines = ['<a name="subscribe"></a>', "## " + title,
             f"{summary} **{stamp(status.get('updated_at'))}** (UTC+8)　·　**{count('unique_channels')}** {channels}　·　**{count('published_streams')}** {streams}",
             intro, table(("cn_lite", "live", "domestic", "overseas", "global", "domestic_hq", "overseas_hq")),
             t("按网络选订阅，按语言选分类。双区通用仅收录同轮两端都通过的地址。|Choose a region for your connection or a category for a language. The shared playlist includes only URLs that passed both probes in the same run.|視聴環境に合わせて地域を選び、言語は下の分類から選びます。両地域対応は同じ回に両方で確認できた URL のみです。|네트워크에 따라 지역을 선택하고 언어는 아래 분류에서 선택하세요. 두 지역 공통 목록에는 같은 회차에 양쪽 검사를 통과한 주소만 포함됩니다."),
             '<a name="health"></a>', "## " + t("节点检测|Regional checks|地域別の検査|지역별 검사")]
    nodes = ["| " + " | ".join(t(s) for s in (
        "节点|Node|測定拠点|노드", "状态|Status|状態|상태", "通过 / 实测|Passed / tested|通過 / 検査|통과 / 검사",
        "探测通过率|Pass rate|通過率|통과율", "解码抽测|Decoded / sampled|デコード成功 / 標本|디코딩 성공 / 표본",
        "检测时间|Checked|検査日時|검사 시각")) + " (UTC+8) |", "|---|---|---:|---:|---:|---|"]
    for key, name in (("domestic", "国内|Mainland China|中国本土|중국 본토"), ("overseas", "海外|Overseas|海外|해외")):
        data = regions.get(key, {})
        state = t({"ready":"🟢 本轮已更新|🟢 Updated|🟢 更新済み|🟢 갱신됨",
                   "stale":"🟡 沿用上轮|🟡 Previous data|🟡 前回分|🟡 이전 결과"}.get(data.get("state"),
                   "⚪ 暂无结果|⚪ No result|⚪ 未取得|⚪ 결과 없음"))
        passed, checked = data.get("passed", 0), data.get("checked", 0)
        sample = data.get("sample", {})
        result = f"{sample['decoded']} / {sample['attempts']}" if sample.get("attempts") else "—"
        totals = f"{passed:,} / {checked:,}" if checked else "—"
        rate = f"{passed / checked:.2%}" if checked else "—"
        nodes.append(f"| {t(name)} | {state} | {totals} | {rate} | {result} | {stamp(data.get('checked_at'))} |")
    lines.extend(["\n".join(nodes), t("节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。|Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.|配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。|미디어 데이터 검사와 별도로 FFmpeg가 세 프레임을 디코딩하는지 표본 검사합니다. 대시는 데이터 없음, 노란색은 이전 결과를 뜻합니다.")])
    stats = (f"URL去重：`{count('url_unique')}` 条 · 去重已测：`{count('total_scanned')}` 条 · 未入测队列：`{count('unqueued_unique')}` 条",
             f"URL-unique: `{count('url_unique')}` · Scanned: `{count('total_scanned')}` · Unqueued: `{count('unqueued_unique')}`",
             f"重複除外後 {count('url_unique')} · 検査済み {count('total_scanned')} · 未検査 {count('unqueued_unique')}",
             f"고유 URL {count('url_unique')} · 검사 {count('total_scanned')} · 미검사 {count('unqueued_unique')}")[index]
    details = t("采集统计与备用线路|Collection details and mirrors|収集統計とミラー|수집 통계 및 미러")
    metrics = [("活跃上游|Active sources|稼働中の取得元|활성 소스", f"{count('active_upstreams')}/{count('total_upstreams')}"),
               ("采集|Collected|収集|수집", count("raw_collected")), ("测活后去重|Unique passing streams|検査後の重複除外|통과 후 중복 제거", count("healthy_streams")),
               ("高码率|High bitrate|高ビットレート|고비트레이트", count("high_bitrate_streams")),
               ("节目数|Programmes|番組数|프로그램", f"{epg.get('programmes', 0):,}")]
    lines.extend([f"<details>\n<summary>{details}</summary>", stats, " · ".join(f"{t(k)} {v}" for k,v in metrics),
                  "Fastly · " + links("live", fast) + f" · [EPG]({fast}/epg.xml.gz) · [status.json](status.json)", "</details>",
                  '<a name="catalog"></a>', "## " + t("频道分类|Channel directory|チャンネル一覧|채널 분류"),
                  table(("cn","cn_cctv","cn_local","cn_third","cn_hq","cn_ipv4","cn_ipv6","zh","en","ja","ko","multi"))])
    provinces = cats.get("provinces", {})
    names = [f"[{info['label']} · {slug}]({base}/playlists/provinces/{slug}.m3u) [TXT]({base}/playlists/provinces/{slug}.txt)"
             for slug, info in sorted(provinces.items()) if info.get("streams") and all(
                 (root / "playlists" / "provinces" / (slug + ext)).is_file() for ext in (".m3u", ".txt"))]
    if names:
        caption = t("按省份订阅|Provincial playlists|省・地域別|성·지역별 구독")
        lines.extend([f"<details>\n<summary>{caption} · {len(names)} (M3U / TXT)</summary>",
                      "\n".join("- " + name for name in names), "</details>"])
    lines.extend(["<details>\n<summary>🔞 " + t(LABELS["adult"]) + "</summary>", table(("adult",)), "</details>"])
    return "<!-- STATS_START -->\n" + "\n\n".join(lines) + "\n<!-- STATS_END -->"
