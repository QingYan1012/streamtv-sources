"""Render the replaceable data section of each README from the published snapshot."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re
import json

import smart
import dashboard
import readme_panels
import quality_packs
import source_tables

LANGS = ("README.md", "README.en.md", "README.ja.md", "README.ko.md")
CDN = "https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main"
FAST = "https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main"
RAW = "https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main"
LABELS = {
    **quality_packs.LABELS,
    "hongkong": "香港优选|Hong Kong|香港|홍콩",
    "hongkong_hq": "香港高清|Hong Kong HD|香港 HD|홍콩 HD",
    "hongkong_stable": "香港稳定版|Hong Kong stable|香港・安定版|홍콩 안정판",
    "hongkong_global": "香港与海外通用|Hong Kong + overseas|香港と海外|홍콩 및 해외",
    "domestic_stable": "国内稳定版|Mainland stable|中国本土・安定版|중국 안정판",
    "overseas_stable": "海外稳定版|Overseas stable|海外・安定版|해외 안정판",
    "global_stable": "双区稳定版|Both regions stable|両地域・安定版|양 지역 안정판",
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
    "cn_ipv6": "中文 IPv6 全量候选|Chinese IPv6 candidates|中国語 IPv6 候補|중국어 IPv6 후보",
    "cn_ipv6_best": "中文 IPv6 优选|Chinese IPv6 picks|中国語 IPv6 厳選|중국어 IPv6 추천",
    "cn_ipv6_hq": "IPv6 高清|IPv6 HD|IPv6 高画質|IPv6 고화질",
    "cn_ipv6_cctv": "IPv6 央视|IPv6 CCTV|IPv6 CCTV|IPv6 CCTV",
    "cn_ipv6_satellite": "IPv6 卫视|IPv6 satellite|IPv6 衛星局|IPv6 위성",
    "cn_ipv6_local": "IPv6 地方台|IPv6 local TV|IPv6 地方局|IPv6 지역 방송",
    "overseas_ipv6": "海外 IPv6（非中文）|IPv6 non-Chinese|IPv6 中国語以外|IPv6 중국어 외",
    "dualstack_best": "双栈优选|Dual-stack picks|デュアルスタック厳選|듀얼 스택 추천",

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


AREAS = (
    ("华北|North China|華北|화북", "beijing tianjin hebei shanxi neimenggu"),
    ("东北|Northeast|東北|동북", "liaoning jilin heilongjiang"),
    ("华东|East China|華東|화동", "shanghai jiangsu zhejiang anhui fujian jiangxi shandong"),
    ("华中|Central China|華中|화중", "henan hubei hunan"),
    ("华南|South China|華南|화남", "guangdong guangxi hainan"),
    ("西南|Southwest|西南|서남", "chongqing sichuan guizhou yunnan xizang"),
    ("西北|Northwest|西北|서북", "shaanxi gansu qinghai ningxia xinjiang"),
)


def logbook(root, t):
    file = root / "docs" / "dashboard" / "history.json"
    if not file.exists():
        return []
    points = json.loads(file.read_text(encoding="utf8"))
    rows = ["| " + " | ".join([t("发布 (UTC+8)|Release (UTC+8)|公開 (UTC+8)|게시 (UTC+8)"),
            t("主表线路|Streams|配信|스트림"), t("新增 / 移除|Added / removed|追加 / 削除|추가 / 제외"),
            t("候选通过率（去重后）|Candidate yield|候補採用率|후보 통과율")]) + " |", "|---|---:|---:|---:|"]
    for i in range(len(points)-1, max(-1, len(points)-8), -1):
        point = points[i]
        n = point.get("published_streams")
        streams = f"{n:,}" if n is not None else "—"
        change = point.get("changes")
        delta = f"+{change['added']:,} / −{change['removed']:,}" if change else "—"
        rate = 100*point["healthy"]/point["scanned"]
        pct = f"{rate:.2f}%"
        if i:
            old = points[i-1]
            diff = rate - 100*old["healthy"]/old["scanned"]
            pct += f" ({diff:+.2f} pp)"
        rows.append(f"| {stamp(point['time'])[5:]} | {streams} | {delta} | {pct} |")
    return ['<a name="history"></a>', "### " + t("最近七次正式发布|Last seven releases|直近 7 回の公開|최근 게시 7회"),
            "\n".join(rows), t("按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。|URLs are compared exactly, including temporary parameters. pp means percentage points.|一時パラメータを含む URL で比較します。pp はパーセントポイントです。|임시 매개변수를 포함한 전체 URL을 비교합니다. pp는 퍼센트포인트입니다.")]


def qr_gallery(root, available, t, provider):
    cards = []
    for key in available:
        name = ("live" if key=="live" else "playlists/"+key)+".m3u"
        mirror = provider(name)
        if mirror in ("pinned","fastly_sha"):
            mirror = "smart"
        src = f"docs/qr/{key}.png" if mirror=="gcore" else f"docs/qr/{mirror}/{key}.png"
        if (root / src).is_file():
            cards.append(f'<td align="center"><a href="{src}"><img src="{src}" width="144" alt="{key} M3U"></a><br>{t(LABELS[key])} · {smart.NAMES[mirror]}</td>')
    if not cards:
        return []
    title = t("扫码导入 M3U · 点图放大|Scan an M3U code · Click to enlarge|M3U 読み取り・クリックで拡大|M3U QR 코드 · 누르면 확대")
    table = ["<table>"] + ["<tr>" + "".join(cards[i:i+2]) + "</tr>" for i in range(0,len(cards),2)] + ["</table>"]
    return [f"<details>\n<summary>{title}</summary>", "\n".join(table), "</details>"]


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

    report = smart.current(root,status)
    hosts = smart.bases(repo,branch,report.get("revision"))
    def provider(name, rank=0):
        choices = smart.order(report,name)
        return choices[rank] if rank < len(choices) else "smart"
    def url(name,rank=0):
        return hosts[provider(name,rank)]+"/"+name
    def direct(stem, rank=0):
        return " · ".join(f"[{ext.upper()} · {smart.NAMES[provider(stem+'.'+ext,rank)]}]({url(stem+'.'+ext,rank)})" for ext in ("m3u","txt"))
    epg_links = ["[Pages]("+hosts["smart"]+"/epg.xml.gz)"]
    for key in smart.order(report,"epg.xml.gz"):
        if key != "smart":
            epg_links.append(f"[{smart.NAMES[key]}]({hosts[key]}/epg.xml.gz)")
    def count(key):
        return f"{status.get(key, 0):,}"

    def links(stem, host):
        return f"[M3U]({host}/{stem}.m3u) · [TXT]({host}/{stem}.txt)"

    def table(keys):
        head = t("订阅|Playlist|プレイリスト|재생목록")
        number = t("线路|Streams|配信数|스트림")
        fixed = t("固定入口|Fixed URL|固定 URL|고정 주소")
        preferred = t("当前推荐|Recommended|推奨|추천")
        backup = t("备用|Backup|予備|예비")
        result = [f"| {head} | {number} | {fixed} | {preferred} | {backup} |", "|---|---:|---|---|---|"]
        missing = []
        for key in keys:
            stem = key if key in ("live", "adult") else "playlists/" + key
            meta = status if key == "live" else status.get("adult", {}) if key == "adult" else cats.get(key, {})
            total = meta.get("streams", meta.get("published_streams", 0))
            region = key.removesuffix("_hq").removesuffix("_stable")
            state = regions.get(region, {}).get("state")
            label = t(LABELS[key])
            if state == "stale":
                label += " 🟡"
            ipv6=key.startswith("cn_ipv6_") or key=="overseas_ipv6"
            if ipv6 and meta.get("state")=="stale":
                label+=" · "+t("沿用，验证于|Retained, verified|前回検証|이전 검증")+" "+stamp(meta.get("verified_at"))+" UTC+8"
            elif ipv6 and meta.get("state")=="expired":
                label+=" · "+t("已过期|Expired|期限切れ|만료")
            elif ipv6 and not total and key in cats:
                tested=status.get("performance",{}).get("families",{}).get("6",{}).get("tested")
                label+=" · "+(t("本轮无入选|No picks|該当なし|선정 없음") if tested else t("未检测|Untested|未検査|미검사"))
            if (not total and not ((ipv6 or key in quality_packs.LABELS) and key in cats)) or not all((root / (stem + ext)).is_file() for ext in (".m3u", ".txt")):
                missing.append(label)
            else:
                result.append(f"| {label} | {total:,} | {links(stem, hosts['smart'])} | {direct(stem)} | {direct(stem,1)} |")
        if missing:
            note = t("待发布|Not yet available|未配信|아직 제공되지 않음")
            result.extend(["", f"*{note} · " + " / ".join(missing) + "*"])
        return "\n".join(result)

    title = t("快速订阅|Quick subscriptions|すぐに視聴|빠른 구독")
    summary = t("更新于|Updated|更新|업데이트")
    channels = t("个频道|channels|チャンネル|개 채널")
    streams = t("条线路|streams|配信|개 스트림")
    intro = t("复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。|Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.|M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。|M3U 링크를 복사해 플레이어에 등록하세요. 지원하는 TV 박스에서는 TXT도 사용할 수 있습니다. CDN 갱신이 늦으면 GitHub Raw를 사용하세요.")
    lang = ("zh", "en", "ja", "ko")[index]
    def image(key, alt):
        return f"![{alt}](docs/dashboard/{key}-{lang}.svg)"

    overview = t("线路、频道、高码率线路与活跃上游|Streams, channels, high bitrate and active sources|配信数・チャンネル・高ビットレート・取得元|스트림·채널·고비트레이트·활성 소스")
    label = t("完整地址与备用镜像|Copyable URLs and mirrors|URL とミラー|주소 복사 및 미러")
    featured = ("domestic", "overseas", "global", "cn_lite", "live", "domestic_hq", "overseas_hq", "domestic_stable", "overseas_stable", "global_stable", "hongkong", "hongkong_hq", "hongkong_stable", "hongkong_global")
    copies = []
    available = []
    for key in featured:
        stem = "live" if key == "live" else "playlists/" + key
        if key != "live" and not cats.get(key, {}).get("streams"):
            continue
        if not all((root / (stem + ext)).is_file() for ext in (".m3u", ".txt")):
            continue
        available.append(key)
        copies.append(f"**{t(LABELS[key])}** · {direct(stem,1)}")
        copies.append("```text\n" + "\n".join(url(stem+"."+ext) for ext in ("m3u", "txt")) + "\n```")
    def section(num):
        return "## " + image(f"part-{num}", t(readme_panels.TITLES[num-1]))

    top = t("[↑ 返回顶部](#top)|[↑ Back to top](#top)|[↑ ページ上部へ](#top)|[↑ 맨 위로](#top)")
    picks = [(t("客厅电视|TV box|テレビ|TV 박스"), "cn_lite"),
             (t("手机与平板|Mobile|スマホ|모바일"), "domestic" if "domestic" in available else "live"),
             (t("海外网络|Overseas|海外|해외"), "overseas"),
             (t("跨区使用|Travel|旅行|여행"), "global"),
             (t("高清大屏|HD|高画質|HD"), "domestic_hq" if "domestic_hq" in available else "overseas_hq")]
    shortcuts = []
    for device, key in picks:
        if key in available:
            path = "live" if key == "live" else "playlists/" + key
            shortcuts.append(f"[{device}]({url(path+'.m3u')})")
    compact = (f'<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-{lang}.svg">'
               f'<img src="docs/dashboard/overview-{lang}.svg" alt="{overview}"></picture>')
    cap=status.get("upstream_capacity")
    active_label=t("已收录且活跃|Active retained|稼働中の登録元|활성 등록 소스") if cap else t("本轮贡献上游|Contributing sources|今回の貢献元|이번 기여 소스")
    source_line=f"{active_label} {count('active_upstreams')} · "+t("已收录|Retained|登録済み|등록")+" "+count("total_upstreams")
    if cap:
        source_line+=f" / {cap['total_limit']} · "+t("容量利用率|Capacity used|使用率|사용률")+f" {cap['utilization_pct']:g}% · "+t("本轮新增|Added|新規|신규")+f" +{cap['added']}"
    lines = [compact, source_line,
             f"**{summary}**　{stamp(status.get('updated_at'))} (UTC+8)　·　**{count('unique_channels')}** {channels}　·　**{count('published_streams')}** {streams}",
             '<a name="subscribe"></a>', section(1), "**" + title + " · M3U**　" + "　/　".join(shortcuts), intro,
             t("按使用地选内地、香港或海外。双区通用取内地与海外交集，香港与海外通用单独统计。带宽充足时再选对应的高清包。|On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.|スマホでは接続地域に合わせて選びます。旅行中は両地域で同時期に確認したリスト、回線に余裕があれば HD を選びます。|휴대폰에서는 현재 네트워크에 맞는 지역을 선택하세요. 여행 중에는 양쪽 검사를 통과한 공통 목록을, 대역폭이 넉넉할 때는 HD를 권장합니다."),
             t("长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。|Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.|長期利用には公開ごとに更新される固定 URL を登録してください。リンクと QR はファイル別の検査結果に従います。|자동 갱신은 고정 주소를 사용하세요. 바로가기와 QR은 파일별 검사 결과를 따릅니다."),
             "**EPG** · " + " · ".join(epg_links),
             table(featured), *(qr_gallery(root, available, t, provider) if base == CDN else []),
             f"<details>\n<summary>{label}</summary>", *copies, "</details>", top,
             '<a name="health"></a>', section(2),
             image("nodes", t("各区域探测通过率|Regional pass rates|地域別通過率|지역별 통과율"))]
    metrics_names = ["状态|Status|状態|상태", "检测时间 (UTC+8)|Checked (UTC+8)|検査 (UTC+8)|검사 (UTC+8)",
                     "通过 / 实测|Passed / tested|通過 / 検査|통과 / 검사",
                     "探测通过率|Pass rate|通過率|통과율", "检测覆盖|Coverage|検査率|검사 범위",
                     "解码抽测|Decoded / sampled|デコード成功 / 標本|디코딩 성공 / 표본"]
    nodes = ["| " + " | ".join(t(x) for x in ("指标|Metric|項目|지표", "国内|Mainland China|中国本土|중국 본토", "香港|Hong Kong|香港|홍콩", "海外|Overseas|海外|해외")) + " |", "|---|---:|---:|---:|"]
    columns = []
    for key in ("domestic", "hongkong", "overseas"):
        data = regions.get(key, {})
        state = t({"ready":"🟢 本轮已更新|🟢 Updated|🟢 更新済み|🟢 갱신됨",
                   "stale":"🟡 沿用上轮|🟡 Previous data|🟡 前回分|🟡 이전 결과"}.get(data.get("state"),
                   "⚪ 暂无结果|⚪ No result|⚪ 未取得|⚪ 결과 없음"))
        passed, checked = data.get("passed", 0), data.get("checked", 0)
        sample = data.get("sample", {})
        result = f"{sample['decoded']} / {sample['attempts']}" if sample.get("attempts") else "—"
        totals = f"{passed:,} / {checked:,}" if checked else "—"
        rate = f"{passed / checked:.2%}" if checked else "—"
        coverage = f"{checked / data['candidates']:.2%}" if data.get("candidates") else "—"
        if key=="hongkong" and (not data or data.get("state")=="disabled"):
            state = t("未启用|Disabled|無効|비활성")
        columns.append([state, stamp(data.get("checked_at")), totals, rate, coverage, result,
                        cats.get(key,{}).get("channels","—"), cats.get(key+"_stable",{}).get("streams","—"),
                        data.get("cross_passed") if data.get("cross_passed") is not None else "—"])
    metrics_names.extend(["优选频道|Channels|チャンネル|채널","稳定线路|Stable streams|安定配信|안정 경로",
                          "另一区也通过|Also passed elsewhere|他地域でも合格|타 지역도 통과"])
    for name, a, hk, b in zip(metrics_names, *columns):
        nodes.append(f"| {t(name)} | {a} | {hk} | {b} |")
    lines.append("["+t("香港节点部署与验收|Hong Kong node setup|香港ノード設定|홍콩 노드 설정")+"](docs/hongkong-node.md)")
    lines.extend(["\n".join(nodes), t("节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。|Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.|配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。|미디어 데이터 검사와 별도로 FFmpeg가 세 프레임을 디코딩하는지 표본 검사합니다. 대시는 데이터 없음, 노란색은 이전 결과를 뜻합니다.")])
    lines.extend([image("health", t("稳定频道、多主机备选与全量检测覆盖率|Channel reliability and coverage|安定性と検査率|채널 안정성과 검사 범위")),
                  t("前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。|The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.|最初の 2 項目は安定した配信先または複数ホストを持つ局の割合です。全体は重複除外後の URL、拠点別は各候補数が分母です。|앞의 두 항목은 안정적인 경로 또는 여러 호스트가 있는 채널 비율입니다. 전체는 고유 URL 수, 각 노드는 배정된 후보 수가 기준입니다.")])
    trend_label = t("近 7 天与 30 天 · 候选通过率（去重后）|7 and 30 days · Unique healthy streams per URL tested|7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合|7일 및 30일 · 검사한 URL 대비 중복 제거 후 정상 스트림 비율")
    ratio = status.get("healthy_streams", 0) / status["total_scanned"] if status.get("total_scanned") else None
    latest = f" · {ratio:.2%}" if ratio is not None else ""
    lines.extend(["### " + trend_label + latest, image("trends", trend_label),
                  t("一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。|Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records.|各点は公開 1 回分です。全区分の正常配信数を重複除外後に検査した URL 数で割ります。空白は記録なしです。|점 하나는 게시 한 회차입니다. 전체 분류의 중복 제거 후 정상 스트림 수를 검사한 URL 수로 나눈 값입니다. 빈 구간은 기록이 없습니다.") + " [JSON](docs/dashboard/history.json)"])
    lines.extend(logbook(root, t))
    lines.extend(quality(status, t, root))
    lines.extend(delivery(root,status,t,raw))
    stats = (f"URL去重：`{count('url_unique')}` 条 · 去重已测：`{count('total_scanned')}` 条 · 未入测队列：`{count('unqueued_unique')}` 条",
             f"URL-unique: `{count('url_unique')}` · Scanned: `{count('total_scanned')}` · Unqueued: `{count('unqueued_unique')}`",
             f"重複除外後 {count('url_unique')} · 検査済み {count('total_scanned')} · 未検査 {count('unqueued_unique')}",
             f"고유 URL {count('url_unique')} · 검사 {count('total_scanned')} · 미검사 {count('unqueued_unique')}")[index]
    details = t("采集统计与备用线路|Collection details and mirrors|収集統計とミラー|수집 통계 및 미러")
    metrics = [("已收录上游|Retained sources|登録済み取得元|등록 소스", count("total_upstreams")),
               ("采集|Collected|収集|수집", count("raw_collected")), ("测活后去重|Unique passing streams|検査後の重複除外|통과 후 중복 제거", count("healthy_streams")),
               ("高码率|High bitrate|高ビットレート|고비트레이트", count("high_bitrate_streams")),
               ("节目数|Programmes|番組数|프로그램", f"{epg.get('programmes', 0):,}")]
    if cap:
        metrics.extend([("自动收录 / 上限|Automatic / limit|自動登録 / 上限|자동 등록 / 한도",f"{cap['auto']}/{cap['auto_limit']}"),
                        ("有贡献但未留存|Contributed but not retained|貢献後に未登録|기여 후 미등록",str(cap["outside"]))])
    lines.extend([f"<details>\n<summary>{details}</summary>", stats, " · ".join(f"{t(k)} {v}" for k,v in metrics),
                  direct("live",1) + f" · [EPG]({url('epg.xml.gz',1)}) · [status.json](status.json)", "</details>",
                  top, '<a name="catalog"></a>', section(3),
                  image("distribution", t("主表线路分组与语言占比|Stream counts and language distribution|配信と使用言語の内訳|그룹 및 언어별 스트림 비율")),
                  t("左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。|Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.|左は配信グループ別、右は言語別の内訳です。同じ局に複数の配信があります。国際は番組分類です。|왼쪽은 그룹별, 오른쪽은 언어별 스트림 수입니다. 채널마다 경로가 여러 개일 수 있습니다. 국제는 콘텐츠 분류입니다."),
                  table(("cn","cn_cctv","cn_local","cn_third","cn_hq","cn_ipv4","cn_ipv6","zh","en","ja","ko","multi"))])
    summary = status.get("performance",{}).get("families",{})
    if summary:
        lines.append("### "+t("IPv6 专区与双栈优选|IPv6 and dual-stack|IPv6 とデュアルスタック|IPv6 및 듀얼 스택"))
        lines.append(t("六类 IPv6 订阅每轮同步发布，0 条表示本轮为空。全量表含未验证候选。新入选线路须通过本轮对应协议的媒体检测，双栈表合并两组结果。无 IPv6 出口时显示未检测。|Six IPv6 feeds publish together each cycle. Zero means an empty feed. The full list includes untested candidates. New picks must pass this release’s per-family media check. Dual-stack combines both sets. No IPv6 connectivity means untested.|IPv6 の 6 種類を毎回同時に公開します。0 件は空のリストです。全候補には未検証の配信も含みます。新規採用は今回の通信方式別検査に合格した配信のみ。デュアルは両方の合格分です。IPv6 未接続時は未検査。|IPv6 목록 6개를 매번 함께 게시합니다. 0개는 빈 목록입니다. 전체 목록에는 미검증 후보가 포함됩니다. 새 추천은 이번 프로토콜별 미디어 검사 통과분이며 듀얼은 두 목록의 합집합입니다. IPv6 미연결 시 미검사로 표시됩니다."))
        six=summary["6"]
        if six.get("alert"):
            lines.append(t("⚠️ IPv6 连续至少两轮未检测|⚠️ IPv6 untested for two or more releases|⚠️ IPv6 は 2 回以上未検査|⚠️ IPv6 연속 2회 이상 미검사"))
        if "network" in six:
            lines.append(t("出口不可用时可沿用上次验证结果，满 24 小时停用。|During outages verified feeds expire after 24 hours.|接続障害時は検証済みの配信を最長 24 時間維持します。|연결 장애 시 검증 목록은 24시간 후 만료됩니다."))
        if "candidate_channels" in six:
            lines.append(t("中文候选频道 / 来源|Chinese candidate channels / sources|中国語候補局 / 配信元|중국어 후보 채널 / 출처")+
                         f" · {six['candidate_channels']} / {six['candidate_sources']} · "+
                         t("全语种实测通过频道|Verified channels, all languages|全言語の合格局|전체 언어 통과 채널")+
                         " · "+str(six["verified_channels"] if six["verified_channels"] is not None else "—"))
        for v in ("4","6"):
            info=summary[v]
            ratio=f"{info['passed']}/{info['tested']} ({info['pct']}%)" if info["tested"] else t("未检测|Untested|未検査|미검사")
            trend=" → ".join("—" if row["v"+v] is None else str(row["v"+v])+"%" for row in summary["trend"])
            lines.append(f"**IPv{v}** · {ratio} · "+t("近七轮|Last seven|直近 7 回|최근 7회")+" · "+trend)
        lines.append(table(('cn_ipv6_best', 'cn_ipv6_hq', 'cn_ipv6_cctv', 'cn_ipv6_satellite', 'cn_ipv6_local', 'overseas_ipv6', 'dualstack_best')))
    quality_stats=status.get("performance",{}).get("contributions",{}).get("quality")
    if quality_stats:
        q=quality_stats
        lines.extend(["### "+t("频道质量与多线路容灾|Quality and redundancy|品質と冗長化|품질과 다중 경로"),
            t("节目单匹配（修复前 → 修复后 / 主表）|Guide matches (before → after / main)|番組表（補正前 → 補正後 / 全体）|편성표 (보정 전 → 보정 후 / 전체)")+
            f" · {q['before']:,} → {q['matched']:,} / {q['lines']:,}",
            t("深度解码通过 / 抽样|Decoded / sampled|デコード成功 / 検査|디코딩 성공 / 표본")+
            f" · {q['deep'].get('decoded',0)} / {q['deep'].get('attempts',0)}",
            t("一台三源最多保留三个不同主机。实测画质仅采用解码样本，0 条表示本轮没有符合条件的线路。|Up to three distinct hosts per channel. Verified resolutions require decoding. Zero means no qualifying routes.|各局最大 3 ホスト。画質はデコードした標本に限定し、0 は該当なし。|채널당 최대 3개 호스트입니다. 실측 화질은 디코딩된 표본만 사용하며 0은 해당 없음입니다."),
            table(tuple(quality_packs.LABELS))])
    provinces = cats.get("provinces", {})
    groups = []
    total = 0
    for area, slugs in AREAS:
        names = []
        for slug in slugs.split():
            info = provinces.get(slug, {})
            stem = f"playlists/provinces/{slug}"
            if info.get("streams") and all((root / (stem + ext)).is_file() for ext in (".m3u", ".txt")):
                name = info["label"] if not index else f"{info['label']} · {slug.title()}"
                names.append(f"[{name}]({url(stem+'.m3u')}) [TXT]({url(stem+'.txt')}) · [Pages M3U]({hosts['smart']}/{stem}.m3u)")
        if names:
            groups.append(f"**{t(area)}**　" + "　/　".join(names))
            total += len(names)
    if groups:
        caption = t("按省份订阅|Provincial playlists|省・地域別|성·지역별 구독")
        lines.extend([f"<details>\n<summary>🗺️ {caption} · {total} (M3U / TXT)</summary>", *groups, "</details>"])
    lines.extend(["<details>\n<summary>🔞 " + t(LABELS["adult"]) + "</summary>", table(("adult",)), "</details>"])
    lines.append(top)
    return "<!-- STATS_START -->\n" + "\n\n".join(lines) + "\n<!-- STATS_END -->"


def quality(status, t, root=None):
    def rate(data, field="passed"):
        n = data.get("checked", 0)
        return f"{data[field]/n:.1%} ({data[field]:,}/{n:,})" if n else "—"

    regions = status.get("regions", {})
    local = regions.get("domestic", {})
    result = ["### "+t("订阅复测与稳定性|Playback and reliability|再検査と安定性|재검사 및 안정성")]
    receipt = status.get("domestic_receipt",{})
    if receipt:
        tuning = receipt.get("tuning",{})
        net = tuning.get("network",{})
        relay = tuning.get("relay",{})
        def metric(group,key):
            n = group.get(key+"_total",0)
            ok = group.get(key+"_ok",0)
            return f"{ok:,}/{n:,} ({ok/n:.1%})" if n else "—"
        if net:
            result.append(t("内地网络实测|Mainland network|国内ネットワーク|중국 본토 네트워크")+" · "+
                          " · ".join(k.upper()+" "+metric(net,k) for k in ("dns","tcp","tls")))
            result.append(t("DNS 缓存跳过 / 主机恢复 / 补测新增频道|DNS holds / host recovery / extra channels|DNS 保留 / ホスト復旧 / 追加チャンネル|DNS 보류 / 호스트 복구 / 추가 채널")
                          +f" · {net.get('dns_cached',0)} / {net.get('host_recovered',0)}∕{net.get('host_trial',0)} / {net.get('extra_channels',0)}")
            result.append(t("主机跳过 / 降频 / DNS 重试恢复|Host skips / deferred / DNS recoveries|ホスト保留 / 頻度低減 / DNS 復旧|호스트 건너뜀 / 보류 / DNS 복구")
                          +f" · {net.get('host_deferred',0)} / {tuning.get('host_adjustments',{}).get('deferred',0)} / {net.get('dns_recovered',0)}")
        if relay:
            result.append(t("中继最近 128 次请求以内 · 默认 / 直连 / 重试恢复|Relay up to 128 requests · default / direct / recovered|中継直近128件以内 · 通常 / 直接 / 復旧|중계 최근 최대 128건 · 기본 / 직접 / 복구")
                          +" · "+metric(relay,"default")+" / "+metric(relay,"direct")+f" / {relay.get('recovered',0)}")
        peak = tuning.get("peak","—")
        mean = str(tuning["mean_x100"]/100) if "mean_x100" in tuning else "—"
        age = receipt.get("age_at_slot_seconds")
        coverage = receipt.get("coverage_pct")
        result.append(t("国内检测覆盖率 / 峰值与平均并发 / 结果年龄 / 出口|Domestic coverage / peak and mean concurrency / age / exit|国内カバー率 / 最大・平均並列数 / 経過時間 / 出口|국내 검사율 / 최대·평균 동시성 / 경과 시간 / 출구")
            +" · "+(f"{coverage:.2f}%" if coverage is not None else "—")+f" / {peak} · {mean} / "
            +(f"{age//60} min" if age is not None else "—")+" / "+tuning.get("exit","—"))
        result.append(t("领取 / 有效回传 / 采用|Pickup / return / adoption|受取 / 返信 / 採用|수신 / 회신 / 적용")
            +" · "+" / ".join("—" if x is None else "✓" if x else "×" for x in
                              (receipt.get("downloads"),receipt.get("returned"),receipt.get("accepted"))))
        if receipt.get("channels_total"):
            result.append(t("独立频道检测覆盖|Unique channels tested|検査済みチャンネル|검사 채널")
                          +f" · {receipt['channels_checked']:,}/{receipt['channels_total']:,} ({receipt['channels_checked']/receipt['channels_total']:.1%})")
        if receipt.get("failures"):
            result.append(t("国内失败分布|Domestic failures|国内失敗内訳|국내 실패 원인")+" · "+
                " / ".join(f"{k} {v}" for k,v in sorted(receipt["failures"].items()))+
                f" / decode {receipt.get('decode_failed',0)}")
    guard = status.get("domestic_guard",{})
    if guard:
        rescue = guard.get("rescue",{})
        result.append(t("历史线路补测 / 重新通过 / 新覆盖|Historical checks / recovered / extra coverage|再検査 / 復旧 / 追加検査|재검사 / 복구 / 추가 검사")
                      +" · "+" / ".join(str(rescue.get(k,"—")) for k in ("checked","recovered","additional")))
        if guard.get("below"):
            result.append("> ⚠️ "+t("较上轮减少至少 20%|Down at least 20%|前回比20%以上減|이전 대비 20% 이상 감소")
                          +" · "+", ".join(f"{k} {guard['before'][k]} → {guard['after'][k]}" for k in guard["below"]))
    if local.get("state") != "ready":
        alert = {"rejected":"国内回传未达质量门槛|Domestic result rejected|国内結果が基準未満|국내 결과 기준 미달",
                 "not_collected":"未观察到国内节点领取本轮候选，沿用可用历史订阅|No domestic pickup observed. Previous feeds retained where available.|国内受取未確認。前回分を維持|국내 수신 미확인. 이전 결과 유지",
                 "send_failed":"候选发送失败|Relay unavailable|送信失敗|전송 실패"}.get(status.get("domestic_alert"),
                 "未收到本轮有效国内结果，节点可能离线或回传超时|No current domestic result. Check node availability and delivery.|国内結果なし。接続と送信を確認してください|국내 결과 없음. 연결 및 전송 확인")
        result.append("> ⚠️ "+t(alert)+" · "+t("上次检测|Last check|前回検査|마지막 검사")+" "+stamp(local.get("checked_at")))
    previous = status.get("published_streams",0) - status.get("changes",{}).get("added",0)
    old = previous + status.get("changes",{}).get("removed",0)
    retained = f"{previous/old:.2%}" if old and "changes" in status else "—"
    lag = "—"
    if status.get("release_slot"):
        lag = str(max(0,int((datetime.fromisoformat(status["updated_at"])-datetime.fromisoformat(status["release_slot"])).total_seconds())))+" s"
    result.append(t("主表海外复测|Main feed overseas retest|海外からの再検査|메인 해외 재검사")+" **"+rate(status.get("retest",{}))+"** · "+
                  t("原地址保留|URL retention|URL 維持率|주소 유지율")+" **"+retained+"** · "+
                  t("发布延迟|Release delay|公開遅延|배포 지연")+" **"+lag+"**")
    result.append(t("候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。|Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.|候補率は別枠を含み、再生率とは異なります。下表は当回有効なノードの通常 URL 検査で集計します。|후보 비율에는 별도 목록이 포함되며 재생률과 다릅니다. 현재 결과가 있는 노드의 일반 검사 기준입니다."))
    if lag != "—" and int(lag.split()[0]) >= 60:
        result.append("> ⚠️ "+t("本轮发布晚于计划时间|Published after the target time|予定時刻を超過|예약 시각 초과")+" · "+str(int(lag.split()[0])//60)+" min")
    history = root / "docs/dashboard/history.json" if root else None
    if history and history.exists():
        points = json.loads(history.read_bytes())
        timed = [p for p in points if p.get("performance",{}).get("seconds",{}).get("ready")][-7:]
        if timed:
            result.append("#### "+t("最近七轮准备耗时（秒）|Last seven preparations (seconds)|直近 7 回の準備時間（秒）|최근 7회 준비 시간(초)"))
            headers = ("UTC+8","采集|Collect|収集|수집","排队筛选|Filter|選別|선별","检测|Probe|検査|검사",
                       "打包及区域复核|Package + regional checks|出力・地域検査|패키징 및 지역 검사","合计|Total|合計|합계")
            rows = ["| "+" | ".join(t(h) if "|" in h else h for h in headers)+" |","|---|---:|---:|---:|---:|---:|"]
            for point in reversed(timed):
                sec = point["performance"]["seconds"]
                parts = [sec.get(k,0) for k in ("collection","queue","probe")]
                values = parts+[max(0,sec["ready"]-sum(parts)),sec["ready"]]
                rows.append("| "+stamp(point["time"])+" | "+" | ".join(f"{v:.1f}" for v in values)+" |")
            result.append("\n".join(rows))
            tiers = timed[-1]["performance"].get("tiers",{})
            result.append(t("上游分级|Source tiers|配信元ランク|소스 등급")+" · "+" / ".join(f"{k} {tiers.get(k,0)}" for k in "SABCD"))
        gain = status.get("performance",{}).get("contributions",{})
        if gain:
            result.append("#### "+t("本轮主表贡献|Main playlist contributions|今回の貢献|이번 주기 기여도"))
            if audit:=gain.get("filtering"):
                result.append(t("逐源过滤（异常 / 成人标记 / 新增指纹 / 暂时隔离）|Feed checks (blocked / adult flags / new fingerprints / temporary holds)|配信元別（除外 / 成人 / 新規指紋 / 一時保留）|소스별 (차단 / 성인 / 새 지문 / 임시 격리)")+
                              " · "+" / ".join(str(audit[k]) for k in ("blocked","adult","new","quarantine")))
            if "channel_review" in gain:
                rev=gain["channel_review"]
                result.append(t("新增频道三轮跟踪（首轮 / 次轮 / 连续三轮入选 / 中断）|New channels (first / second / three consecutive releases / interrupted)|新規局（初回 / 2 回目 / 3 回連続 / 中断）|신규 채널(첫 회 / 두 번째 / 3회 연속 / 중단)")+
                              " · "+" / ".join(str(rev[k]) for k in ("started","second","confirmed","interrupted")))
            fields = [("published","入选线路|Published|掲載|게시"),
                      ("exclusive","独立贡献|Exclusive|独自|단독"),
                      ("fetch_seconds","获取秒数|Fetch seconds|取得秒数|수집 초"),
                      ("new_routes","新增线路|New routes|新規配信|새 경로"),
                      ("new_channels","新增频道|New channels|新規局|새 채널"),
                      ("new_hosts","新增频道与主机组合|New channel-host pairs|新規局とホストの組|새 채널·호스트 조합"),
                      ("stable","稳定线路|Stable routes|安定配信|안정 경로")]
            result.append(source_tables.render(gain, t, fields))
            result.append(t("新增指标与上轮主表比较。多个来源可贡献同一线路，分项不可相加。|New items are relative to the previous release. Sources may overlap.|前回比。配信元別の数値は重複します。|이전 배포 대비이며 출처별 수치는 중복될 수 있습니다."))
            if "pools" in gain:
                pools = gain["pools"]
                result.append(t("优质储备|Reserve|予備|예비")+f" **{pools.get('reserve',0)}** · "+
                              t("等待恢复|Recovery|復帰待ち|복구 대기")+f" **{pools.get('recovery',0)}** · "+
                              t("高度重复|Near duplicates|重複候補|중복 후보")+f" **{gain.get('near_duplicates',0)}**")
            for days in ("7d","30d"):
                if gain.get(days):
                    header = t("来源贡献排行|Source contributions|配信元ランキング|출처 순위")
                    if "source_report" in gain:
                        header += t("（旧轮次按同仓文件最大值保守估算）| (legacy slots use per-repo maxima)|（旧回は最大値）| (기존 회차는 최댓값)")
                    cols = [t(x) for x in ("来源|Source|配信元|출처","累计新增频道|Channel additions|新規局累計|신규 채널 누계","稳定线路累计|Stable route appearances|安定配信累計|안정 경로 누계")]
                    table = ["| "+" | ".join(cols)+" |","|---|---:|---:|"]
                    table += [f"| {row['source']} | {row['new']} | {row['stable']} |" for row in gain[days]]
                    result.append(f"<details><summary>{header} · {days}</summary>\n\n"+"\n".join(table)+"\n\n</details>")
        sample = regions.get("overseas",{}).get("sample",{})
        if sample.get("focus"):
            focus = sample["focus"]
            result.append(t("重点频道加测|Additional priority sample|重点局の追加検査|주요 채널 추가 검사")+
                          f" **{focus['decoded']}/{focus['attempts']}** · "+
                          t("连续分片抽检|Segment pairs checked|連続区間検査|연속 구간 검사")+
                          f" **{sample.get('pairs',0)+focus.get('pairs',0)}**")
            issues = [f"{k} {sample.get('flags',{}).get(k,0)+focus.get('flags',{}).get(k,0)}"
                      for k in sorted(sample.get("flags",{}).keys() | focus.get("flags",{}).keys())]
            if issues:
                result.append(t("短样本疑似异常，供复查|Short sample flags for review|短い検査の要確認項目|짧은 표본 재확인 항목")+" · "+" / ".join(issues))
        delays = [p["delay"] for p in points if "delay" in p]
        ready = [p["domestic_ready"] for p in points if "domestic_ready" in p]
        if delays or ready:
            result.append(t("近 30 天有记录的发布 · 国内有效回传|Recorded releases in 30 days · Domestic delivery|30 日の記録 · 国内結果取得|30일간 기록 · 국내 수신")+" **"+
                          rate(dict(checked=len(ready),passed=sum(ready)))+"** · "+
                          t("准时发布（延迟 <60 秒）|On time (<60 s late)|定刻公開（遅延 60 秒未満）|정시 배포 (지연 60초 미만)")+" **"+
                          rate(dict(checked=len(delays),passed=sum(x<60 for x in delays)))+"**")
    table = ["| "+t("节点|Node|ノード|노드")+" | 7d | 30d | "+t("隔离线路|Quarantine|隔離|격리")+" |","|---|---:|---:|---:|"]
    for key in ("domestic","hongkong","overseas"):
        node = regions.get(key,{})
        data = node.get("rolling",{}) if node.get("state") == "ready" else {}
        table.append(f"| {t(LABELS[key])} | {rate(data.get('7',{}))} | {rate(data.get('30',{}))} | {data.get('quarantined','—')} |")
    result.extend(["\n".join(table),t("稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。|Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.|安定版は今回合格、7 日で 3 回以上かつ 80% 以上、30 日で 70% 以上。導入時から集計。|안정판은 이번 검사 통과, 7일 3회 이상 및 80% 이상, 30일 70% 이상이 필요합니다. 도입일부터 집계합니다.")])
    return result


def delivery(root,status,t,raw):
    report = root/"docs/dashboard/delivery.json"
    data = json.loads(report.read_bytes()) if report.exists() else {}
    if not data or data.get("release") != status.get("updated_at"):
        return [t("Gcore CDN 本轮待核验，建议使用 GitHub Raw。|Gcore CDN check pending. Use GitHub Raw.|Gcore CDN 確認待ち。GitHub Raw を利用してください。|Gcore CDN 확인 대기 중. GitHub Raw를 이용하세요.")]
    issues = data["failures"]
    label = t("可推荐|eligible|推奨可能|추천 가능")
    checked = stamp(data["checked_at"])
    total = data["total"]
    result = [f"**Gcore CDN** · {total-len(issues)}/{total} {label} · {checked} UTC+8 · [JSON](docs/dashboard/delivery.json)"]
    if data.get("health"):
        columns = [t(x) for x in ("镜像|Mirror|ミラー|미러","通过|Passed|合格|통과","首选|Preferred|優先|우선",
            "耗时中位数|Median|中央値|중앙값","最大缓存年龄|Max age|最大経過|최대 경과",
            "最长连续失败|Max failure streak|最大連続失敗|최대 연속 실패","最近恢复|Recovered|最終復旧|최근 복구")]
        lines = ["| "+" | ".join(columns)+" |", "|"+"---|"*len(columns)]
        for key, info in data["health"].items():
            age = "—" if info["max_age"] is None else str(info["max_age"]//60)+" min"
            latency = "—" if info["p50_ms"] is None else str(info["p50_ms"])+" ms"
            recovered = stamp(info["recovered"]) if info["recovered"] else "—"
            lines.append(f"| {smart.NAMES[key]} | {info['ok']}/{info['total']} | {data['preferred'].get(key,0)} | {latency} | {age} | {info['max_errors']} | {recovered} |")
        result.extend([chr(10).join(lines),t("连续两次校验通过后恢复推荐。SHA 为当轮快照，长期订阅请使用固定入口。|Mirrors return after two successful checks. SHA links are snapshots. Subscribe via Pages.|2 回合格で復帰します。SHA は当回限りです。継続利用は Pages へ。|두 번 연속 통과 후 복구됩니다. SHA는 단일 버전이며 구독은 Pages를 사용하세요.")+" · [30d JSON](docs/dashboard/mirror-history.json)"])
        if any("match_pct" in x for x in data["health"].values()):
            labels = [t(x) for x in ("镜像|Mirror|ミラー|미러","内容匹配|Matched|一致率|일치율",
                "可推荐|Eligible|推奨可能|추천 가능","变更匹配|Changed match|変更分一致|변경 일치",
                "待确认|Confirming|確認中|확인 중","最大落后轮数|Max releases behind|最大遅延回数|최대 지연 회차",
                "请求错误|Request errors|通信エラー|요청 오류","30 天平均恢复|30d mean recovery|30 日平均復旧|30일 평균 복구")]
            rows = ["| "+" | ".join(labels)+" |","|"+"---|"*len(labels)]
            for k,x in data["health"].items():
                def metric(field,unit="%"):
                    return str(x[field])+unit if x.get(field) is not None else "—"
                errors = ", ".join(f"{e} × {n}" for e,n in x.get("errors_by_type",{}).items())
                rows.append("| "+" | ".join([smart.NAMES[k],metric("match_pct"),metric("eligible_pct"),
                    metric("changed_pct"),str(x["confirming"]),metric("max_lag",""),errors or "—",metric("recovery_mean"," s")])+" |")
            result.append(chr(10).join(rows))
        if data.get("checkpoints"):
            labels=t("复查分钟 / 实际开始（UTC+8） / 合并节点 / 切换文件数|Minute / start (UTC+8) / merged / switches|分 / 開始 (UTC+8) / 統合 / 切替数|분 / 시작 (UTC+8) / 병합 / 전환 수")
            result.append(labels+"\n\n"+"\n".join(
                f"- {row['minute'] if row['minute'] is not None else '—'} / {stamp(row['started'])} / "+
                (','.join(map(str,row['merged'])) or "—")+f" / {sum(row['switches'].values())}"
                for row in data["checkpoints"]))
        if data.get("ranking"):
            result.append(t("近七轮同步率|Last seven releases|直近 7 回の同期率|최근 7회 동기화율")+" · "+
                          " / ".join(f"{smart.NAMES[k]} {data['recent_pct'][k]}%" for k in data["ranking"]))
            timings = sorted((v["recovery_median"],k,v["recovery_count"]) for k,v in data["health"].items() if v.get("recovery_count"))
            if timings:
                result.append(t("30 天恢复耗时排行（中位秒数，样本量）|30d recovery ranking (median seconds, samples)|30 日間の復帰順位（中央値秒、件数）|30일 복구 순위(초 중앙값, 건수)")+" · "+
                              " / ".join(f"{smart.NAMES[k]} {sec:g}s ({n})" for sec,k,n in timings))
    if data.get("timings"):
        keys=("discovery","collection","dedup_queue","probe_wall","packaging","active","wait","push","new_per_min")
        labels=[t(v) for v in ("发布|Release|公開|배포","寻源|Discovery|探索|탐색","采集|Collection|収集|수집",
            "去重排队|Dedup & queue|重複排除|중복 제거","检测|Probe|検査|검사","打包|Package|生成|패키징",
            "准备合计|Active|準備|준비","等待|Wait|待機|대기","推送|Push|送信|전송","新增线路/分钟|New/min|新規/分|신규/분")]
        rows=["| "+" | ".join(labels)+" |","|"+"---|"*len(labels)]
        for row in reversed(data["timings"]):
            rows.append("| "+" | ".join([stamp(row["release"])]+[str(row[k]) if row.get(k) is not None else "—" for k in keys])+" |")
        result.extend([t("#### 最近七轮耗时（秒，寻源与采集重叠）|#### Last seven releases (seconds, discovery overlaps collection)|#### 直近 7 回（秒、探索と収集は並行）|#### 최근 7회(초, 탐색과 수집 병행)"),chr(10).join(rows)])
    for key in ("pinned","fastly_sha"):
        x=data.get("health",{}).get(key,{})
        if "first_match_s" in x:
            result.append("**"+smart.NAMES[key]+"** · "+t("首次匹配 / 核心就绪 / 全量就绪（秒）|First match / core / all (s)|初回 / 主要 / 全体（秒）|첫 일치 / 핵심 / 전체(초)")+" · "+
                          " / ".join(str(x[k]) if x.get(k) is not None else "—" for k in ("first_match_s","core_ready_s","all_ready_s")))
    if data.get("stale_files"):
        title=t("缓存滞留前十（落后轮数）|Top ten stale files (releases behind)|遅延上位 10 件（回）|지연 상위 10개(회)")
        result.append("<details><summary>"+title+"</summary>\n\n"+"\n".join(
            f"- {smart.NAMES[r['provider']]} · {r['path']} · {r['lag']}" for r in [item for item in data["stale_files"] if not item["path"].startswith("adult.")][:10])+"\n\n</details>")
    if issues:
        result.append("> ⚠️ "+t("以下文件使用已验证备用线路，恢复后重新参与排序。|Recovered mirrors rejoin the ranking after verification.|同期確認まで代替リンクに切り替えています。|동기화 확인 시까지 대체 경로를 사용합니다."))
        host = smart.bases(revision=data.get("revision"))
        links = ["- " + name + " · " + " / ".join("["+smart.NAMES[k]+"]("+(raw if k=="raw" else host[k])+"/"+name+")"
                 for k in smart.order(data,name)) for name in issues if not name.startswith("adult.")]
        if links:
            result.extend(["<details><summary>CDN · "+str(len(links))+"</summary>",chr(10).join(links),"</details>"])
    return result
