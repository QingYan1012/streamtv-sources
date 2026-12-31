"""Build the four README dashboards from main's published measurements only."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

CST = timezone(timedelta(hours=8))
LANGS = ("zh", "en", "ja", "ko")
MINT, SKY, LILAC, GOLD = "#50e1c1", "#6cc6ff", "#b4a1ff", "#ffc472"
WHITE, GRAY = "#f4f8ff", "#a9c0dd"


def dt(value):
    return datetime.fromisoformat(value).astimezone(CST)


def history(old, status):
    """Keep the last 30 Beijing calendar days, ignoring retries of the same snapshot."""
    now = dt(status["updated_at"])
    lower = now.date() - timedelta(days=29)
    points = {p["time"]: p for p in old if lower <= dt(p["time"]).date() and dt(p["time"]) <= now}
    scanned = status.get("total_scanned", 0)
    if scanned and "healthy_streams" in status:
        item = points.setdefault(now.isoformat(), {})
        item.update(time=now.isoformat(), healthy=status["healthy_streams"], scanned=scanned)
        if status.get("release_slot"):
            item["delay"] = max(0, int((now - dt(status["release_slot"])).total_seconds()))
        if status.get("regions", {}).get("domestic", {}).get("state"):
            item["domestic_ready"] = status["regions"]["domestic"]["state"] == "ready"
        for key in ("published_streams", "unique_channels", "high_bitrate_streams", "active_upstreams", "changes", "performance"):
            if key in status:
                item[key] = status[key]
    return sorted(points.values(), key=lambda p: dt(p["time"]))


def text(x, y, label, size=20, color=WHITE, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(label))}</text>')


def svg(height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="{height}" viewBox="0 0 1120 {height}" '
            'font-family="Arial, Microsoft YaHei, Hiragino Sans, Malgun Gothic, sans-serif">\n'
            + "\n".join(body) + "\n</svg>\n")


def rect(x, y, w, h, radius=16, color="#0d203b"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'


def overview(status, lang, previous=None, compact=False):
    body = []
    stats = [
        ("直播线路|Streams|配信数|스트림", "published_streams", MINT, "M0 4h26v18H0z M10 9l8 4-8 4z"),
        ("独立频道|Channels|チャンネル|채널", "unique_channels", SKY, "M0 0h10v10H0zM16 0h10v10H16zM0 16h10v10H0zM16 16h10v10H16z"),
        ("高码率线路|High bitrate|高ビットレート|고비트레이트", "high_bitrate_streams", LILAC, "M2 25V17M9 25V12M16 25V6M23 25V0"),
        ("活跃上游|Active sources|稼働中の取得元|활성 소스", "active_upstreams", GOLD, "M13 13L3 3M13 13L23 3M13 13V24M0 0h6v6H0zM20 0h6v6h-6zM10 21h6v6h-6z"),
    ]
    for j, (name, key, accent, icon) in enumerate(stats):
        if key=="active_upstreams" and not status.get("upstream_capacity"):
            name="贡献上游|Contributors|貢献元|기여 소스"
        x = 283*(j%2 if compact else j)
        y = 166*(j//2) if compact else 0
        body.append(f'<g transform="translate(0 {y})">')
        body.extend([rect(x, 0, 271, 155), rect(x+22, 124, 32, 4, 2, accent),
                     text(x+21, 40, name.split("|")[lang], 21, GRAY),
                     text(x+20, 95, f"{status.get(key, 0):,}", 44, WHITE, 700),
                     f'<path d="{icon}" transform="translate({x+221} 21)" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'])
        if key == "active_upstreams":
            total=status.get("total_upstreams",0)
            if cap:=status.get("upstream_capacity"):
                body.append(text(x+115, 94, f"/ {total}", 25, GRAY))
                body.append(text(x+68,133,f"{cap['utilization_pct']:g}%   +{cap['added']}",19,GOLD,600))
            else:
                label=("已收录","Retained","登録済み","등록")[lang]
                body.append(text(x+68,133,f"{label} {total}",19,GOLD,600))
        elif previous and key in previous:
            delta = status.get(key, 0) - previous[key]
            sign = "▲ +" if delta > 0 else "▼ −" if delta < 0 else "＝ "
            body.append(text(x+68, 133, sign + f"{abs(delta):,}", 20, MINT if delta > 0 else GOLD if delta < 0 else GRAY, 600))
        body.append('</g>')
    result = svg(321 if compact else 155, body)
    return result.replace('width="1120"', 'width="554"').replace('0 0 1120 ', '0 0 554 ') if compact else result


def checks(status, lang):
    body = [rect(0, 0, 1120, 214)]
    for j, (key, label, color) in enumerate([
        ("domestic", "国内节点|Mainland China|中国本土|중국 본토", MINT),
        ("hongkong", "香港节点|Hong Kong|香港|홍콩", SKY),
        ("overseas", "海外节点|Overseas|海外|해외", LILAC)]):
        data = status.get("regions", {}).get(key, {})
        x = 31 + j*373
        n = data.get("checked", 0)
        state = data.get("state", "disabled" if key=="hongkong" else None)
        if state == "stale":
            color = GOLD
        fraction = data.get("passed", 0) / n if n else None
        body.extend([text(x, 44, label.split("|")[lang], 21, WHITE, 700),
                     rect(x, 73, 310, 12, 6, "#243d59")])
        if fraction is not None:
            body.extend([text(x+310, 46, f"{fraction:.2%}", 26, color, 700, "end"),
                         rect(x, 73, round(310*min(1, max(0, fraction)), 1), 12, 6, color)])
        note = {"disabled":"未启用|Disabled|無効|비활성", "ready": "本轮更新|Current|更新済み|갱신됨",
                "stale": "上轮数据|Previous|前回分|이전 결과"}.get(state, "等待首次发布|Awaiting first release|初回公開待ち|첫 게시 대기")
        body.append(text(x, 126, note.split("|")[lang], 16, GRAY))
        if data.get("checked_at"):
            body.append(text(x+310, 126, dt(data["checked_at"]).strftime("%m/%d  %H:%M  UTC+8"), 14, GRAY, 500, "end"))
        total = data.get("candidates")
        coverage = f"{n/total:.1%}" if n and total else "—"
        age = None
        if data.get("checked_at") and status.get("updated_at"):
            age = max(0, int((dt(status["updated_at"])-dt(data["checked_at"])).total_seconds()/60))
        age_label = f"{age} min" if age is not None else "—"
        body.extend([text(x, 176, ["检测覆盖", "Coverage", "検査率", "검사 범위"][lang]+"  "+coverage, 14, SKY),
                     text(x+310, 176, ["发布时距检测", "Age at release", "公開時の経過", "게시 시 경과"][lang]+"  "+age_label, 14, GRAY, 500, "end")])
    return svg(214, body)


def trends(points, now, lang):
    body = []
    for j, (days, color) in enumerate(((7, SKY), (30, MINT))):
        x = 566*j
        start = now.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=days-1)
        subset = [p for p in points if start <= dt(p["time"]) <= now]
        title = f"{days}" + [" 天", " days", " 日間", "일"][lang]
        body.extend([rect(x, 0, 554, 265), text(x+24, 40, title, 24, WHITE, 700),
                     text(x+528, 40, str(len(subset))+[" 次发布", " releases", " 件", "회"][lang], 19, GRAY, 500, "end")])
        if subset:
            recent = [100*p["healthy"]/p["scanned"] for p in subset[-2:]]
            body.append(text(x+126, 40, f"{recent[-1]:.2f}%", 24, color, 700))
            if len(recent) == 2:
                body.append(text(x+250, 40, f"{recent[1]-recent[0]:+.2f} pp", 19, GRAY))
        for value in (0, 50, 100):
            y = 207 - 1.36*value
            body.extend([text(x+67, y+6, f"{value}%", 16, GRAY, 400, "end"), rect(x+80, y, 440, 1, 0, "#34506e")])
        body.extend([text(x+80, 242, start.strftime("%m/%d"), 17, GRAY),
                     text(x+520, 242, now.strftime("%m/%d"), 17, GRAY, 400, "end")])
        prev = None
        for p in subset:
            when = dt(p["time"])
            px = x+80+440*(when-start).total_seconds()/(86400*days)
            py = 207-136*p["healthy"]/p["scanned"]
            if prev and when-prev[2] <= timedelta(hours=12):
                body.append(f'<path d="M{prev[0]:.2f} {prev[1]:.2f} L{px:.2f} {py:.2f}" stroke="{color}" stroke-width="3"/>')
            body.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="3.5" fill="{color}"/>')
            prev = px, py, when
    return svg(265, body)


def build(root, status):
    out = root / "docs" / "dashboard"
    out.mkdir(parents=True, exist_ok=True)
    path = out / "history.json"
    points = history(json.loads(path.read_text(encoding="utf8")) if path.exists() else [], status)
    path.write_text(json.dumps(points, indent=2)+"\n", encoding="utf8")
    import readme_panels as panels
    groups = panels.group_counts(root / "live.m3u")
    prev = points[-2] if len(points) >= 2 else None
    for index, lang in enumerate(LANGS):
        charts = {"overview": overview(status, index, prev), "compact": overview(status, index, prev, True),
                  "nodes": checks(status, index), "trends": trends(points, dt(status["updated_at"]), index),
                  "distribution": panels.breakdown(groups, status.get("categories", {}), index),
                  "health": panels.health(status, index), "timeline": panels.timeline(status, index)}
        for i, title in enumerate(panels.TITLES, 1):
            charts[f"part-{i}"] = panels.section(i, title, index)
        for key, data in charts.items():
            (out/f"{key}-{lang}.svg").write_text(data, encoding="utf8")


def changes(before, after):
    """Diff exact playback URLs, not aggregate count differences."""
    def urls(path):
        with path.open(encoding="utf-8-sig") as f:
            return {line.strip() for line in f if line.startswith(("http://", "https://"))}
    old, new = urls(before), urls(after)
    return {"added": len(new-old), "removed": len(old-new)}


if __name__ == "__main__":
    build(Path("."), json.loads(Path("status.json").read_text(encoding="utf8")))
