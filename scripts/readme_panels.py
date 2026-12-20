"""SVG panels for the main playlist. Counts use a single, explicit denominator."""
from collections import Counter
import math
import re

from dashboard import GOLD, GRAY, LILAC, MINT, SKY, WHITE, dt, rect, svg, text


def group_counts(path):
    counts = Counter()
    if not path.exists():
        return counts
    with path.open(encoding="utf-8-sig") as stream:
        for line in stream:
            if line.startswith("#EXTINF:"):
                group = re.search(r'group-title="([^"]*)"', line)
                counts[group[1] if group else ""] += 1
    return counts


def bar(x, y, w, value, color):
    return rect(x, y, w, 11, 5, "#243d59") + rect(x, y, round(w*max(0, min(1, value)), 1), 11, 5, color)


def plot(title, labels, values, lang, share=False):
    body = [rect(0, 0, 550, 333), text(24, 41, title.split("|")[lang], 24, WHITE, 700)]
    scale = sum(values) if share else max(values)
    for i, (label, value, color) in enumerate(zip(labels, values, (MINT, SKY, LILAC, GOLD, "#fa99a8"))):
        y = 83 + i*52
        ratio = value / scale if scale else 0
        body += [text(24, y, label.split("|")[lang], 21, GRAY),
                 text(521, y, f"{value:,}" + (f"    {ratio:.1%}" if share else ""), 21, color, 700, "end"),
                 bar(24, y+10, 496, ratio, color)]
    return body


def breakdown(groups, cats, lang):
    labels = ("央视|CCTV|中央テレビ|중앙 방송", "卫视|Satellite|衛星放送|위성 방송",
              "地方|Local|地方局|지역 방송", "国际|International|国際|국제",
              "其余分组|Other groups|その他の分類|기타 분류")
    counts = [groups.get(k, 0) for k in ("央视频道","卫视频道","地方频道","国际频道")]
    counts.append(sum(groups.values()) - sum(counts))
    left = plot("频道分组 · 线路数|Streams by group|分類別の配信数|분류별 스트림", labels, counts, lang)
    languages = ("中文|Chinese|中国語|중국어", "英语|English|英語|영어", "日语|Japanese|日本語|일본어",
                 "韩语|Korean|韓国語|한국어", "其他语言|Other languages|その他|기타 언어")
    sizes = [cats.get(k, {}).get("streams", 0) for k in ("zh", "en", "ja", "ko", "multi")]
    right = plot("语言分布 · 线路占比|Language share|言語別の配信割合|언어별 비율", languages, sizes, lang, True)
    return svg(333, left + ['<g transform="translate(570 0)">', *right, '</g>'])


def gauge(x, name, lang, num, den, color):
    y, radius = 147, 91
    ratio = num/den if num is not None and den else None
    body = [text(x, 39, name.split("|")[lang], 22, GRAY, 600, "middle")]
    for val, ink in [(1, "#243d59"), (ratio, color)]:
        if not val:
            continue
        a = math.pi*(1+min(1, max(0, val)))
        end = f"{x+radius*math.cos(a):.2f} {y+radius*math.sin(a):.2f}"
        body.append(f'<path d="M{x-radius} {y} A{radius} {radius} 0 0 1 {end}" stroke="{ink}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    body.append(text(x, y-1, f"{ratio:.1%}" if ratio is not None else "—", 31, WHITE, 700, "middle"))
    body.append(text(x, 191, f"{num:,} / {den:,}" if ratio is not None else "—", 19, color, 600, "middle"))
    return body


def health(status, lang):
    ch = status.get("channel_health", {})
    body = [rect(0, 0, 1120, 220)]
    body += gauge(187, "稳定频道|Stable channels|安定した局|안정 채널", lang, ch.get("stable_channels"), ch.get("channels"), MINT)
    body += gauge(560, "多主机备选|Multiple hosts|複数ホスト|복수 호스트", lang, ch.get("multi_host_channels"), ch.get("channels"), SKY)
    body += gauge(933, "全量检测覆盖|URLs tested|検査カバー率|URL 검사 범위", lang, status.get("total_scanned"), status.get("url_unique"), LILAC)
    return svg(220, body)


def timeline(status, lang):
    body = [rect(0, 0, 1120, 148)]
    stages = status.get("stages", {})
    times = [stages.get("collection"), stages.get("probe"), stages.get("package"), status.get("updated_at")]
    labels = ("采集开始|Collection|収集開始|수집 시작", "节点检测|Probes start|検査開始|검사 시작",
              "打包完成|Packaged|生成完了|생성 완료", "正式发布|Published|公開|게시")
    for i, label in enumerate(labels):
        x = 140 + 280*i
        color = (SKY, LILAC, MINT, GOLD)[i]
        if i < 3:
            body.append(rect(x+16, 70, 248, 2, 1, "#466288"))
        body.append(f'<circle cx="{x}" cy="71" r="9" fill="{color if times[i] else GRAY}"/>')
        body.extend([text(x, 40, label.split("|")[lang], 23, WHITE, 600, "middle"),
                     text(x, 116, dt(times[i]).strftime("%m/%d  %H:%M") if times[i] else "—", 21, color, 600, "middle")])
    return svg(148, body)


def section(number, label, lang):
    gradient = ('<defs><linearGradient id="stripe"><stop stop-color="#53e7c6"/>'
                '<stop offset=".6" stop-color="#60b5ff"/><stop offset="1" stop-color="#b49cff"/></linearGradient></defs>')
    return svg(74, [gradient, rect(0,0,1120,74,13,"#0c203a"), rect(20,16,65,42,9,"url(#stripe)"),
                    text(52,46,f"{number:02}",25,"#08182c",700,"middle"),
                    text(108,48,label.split("|")[lang],29,WHITE,700),
                    rect(640,36,444,3,1,"url(#stripe)")])


TITLES = ("订阅与扫码|Subscriptions & QR codes|視聴と QR コード|구독 및 QR 코드",
          "节点与健康度|Nodes & health|測定拠点と稼働状況|노드 및 상태",
          "频道与地区|Channels & regions|チャンネルと地域|채널 및 지역",
          "播放器与节目单|Players & TV guide|プレーヤーと番組表|플레이어 및 편성표",
          "同步与发布|Sync & publication|更新と公開|동기화 및 게시",
          "部署与支持|Setup & support|導入とサポート|설치 및 지원")
