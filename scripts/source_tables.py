"""Render positive-only repository rankings and expandable file diagnostics."""
from collections import defaultdict

from source_watch import Watch, repository

REASONS = {
    "duplicate": "内容重复|Duplicate|重複|중복",
    "missing": "文件缺失|Missing|ファイルなし|파일 없음",
    "empty": "空模板|Empty template|空テンプレート|빈 템플릿",
    "format": "无 HTTP 地址|No HTTP URL|HTTP なし|HTTP 없음",
    "rtsp": "仅 RTSP|RTSP only|RTSP のみ|RTSP 전용",
    "small": "候选不足 10|Under 10 candidates|候補 10 未満|후보 10개 미만",
    "zero": "本节点零通过|No local passes|当ノード通過なし|이 노드 통과 없음",
    "sample": "抽检有通过|Sample passes|通過あり|일부 통과",
    "failed": "获取失败|Fetch failed|取得失敗|수집 실패",
    "published": "已入选|Published|掲載|게시",
    "changed": "变更待复查|Changed|変更あり|변경됨",
    "pending": "未抽检|Not sampled|未検査|미검사",
    "unknown": "原因未记录|Unrecorded|記録なし|기록 없음",
}


def legacy(gain):
    rows = defaultdict(list)
    stats = {}
    for u, stat in gain.get("sources", {}).items():
        name = repository(u)
        rows[name].append(Watch.details(u, stat))
        if stat.get("published"):
            stats[name] = stat if name not in stats else {}
    return dict(observed=rows, stats=stats, candidates={}, rank={
        "published": sorted((k for k in stats if stats[k]), key=lambda k: -stats[k]["published"])[:20]})


def render(gain, t, fields):
    report = gain.get("source_report") or legacy(gain)
    stats, ranks = report["stats"], report["rank"]
    labels = dict(fields)
    labels.pop("fetch_seconds")
    lines = ["| "+t("来源|Source|配信元|출처")+" | "+" | ".join(map(t, labels.values()))+" |",
             "|---|"+"---:|"*len(labels)]
    for name, row in [(t("全表去重|Overall|全体|전체"), gain)] + [(k, stats[k]) for k in ranks["published"]]:
        lines.append("| "+name+" | "+" | ".join(str(row.get(k, "—")) for k in labels)+" |")
    if "recovery" in report:
        rec = report["recovery"]
        lines.extend(["",t("历史回流线路（不参与外部排名）|Carried routes outside external rankings|外部順位から除外した再収録|외부 순위 제외 재수록")+" · "+str(report["retained_routes"]),
                      "",t("复查来源 / 恢复入选 / 去重贡献线路|Rechecked / republished / distinct routes|再検査 / 復帰 / 配信数|재검 / 복귀 / 경로")+
                      f' · {rec["checked"]} / {rec["published"]} / {rec["routes"]}'])
    if "source_report" not in gain:
        lines.insert(0, t("旧快照仅列可单独核算的重点来源|Legacy snapshot · individually attributable tracked sources only|旧版・集計可能な重点配信元のみ|이전 자료 · 개별 집계 가능한 주요 소스만")+"\n")
    for field in ("exclusive", "new_channels"):
        if ranks.get(field):
            lines.extend(["", "<details><summary>"+t(labels[field])+" · Top 20</summary>", ""])
            lines.extend(f"{i}. {k} · {stats[k][field]}" for i,k in enumerate(ranks[field],1))
            lines.extend(["", "</details>"])
    if report["observed"]:
        title = t("重点来源与观察池 · 文件明细|Tracked files and watchlist|重点・観察ファイル|주요 소스 및 관찰 파일")
        lines.extend(["", "<details><summary>"+title+"</summary>", ""])
        for name, rows in report["observed"].items():
            passed = sum(r["passed"] for r in rows)
            total = sum(r["sampled"] for r in rows)
            n = report["candidates"].get(name, "—")
            published = stats.get(name, {}).get("published", "—" if any(r["published"] for r in rows) else 0)
            sample_total = f"{passed}/{total}" if total else "—"
            lines.append(f"**{name}** · {len(rows)} "+t("文件|files|ファイル|파일")+
                         f" · HTTP(S) {n} · "+t("通过|Passed|通過|통과")+f" {sample_total} · "+
                         t(labels["published"])+f" {published}")
            lines.extend(["", "| "+t("文件|File|ファイル|파일")+" | HTTP(S) / HTTPS / RTSP | "+
                          t("通过/抽检|Pass/sample|通過/検査|통과/표본")+" | "+t(labels["published"])+" | "+
                          t(dict(fields)["fetch_seconds"])+" | "+t("状态|State|状態|상태")+" | "+
                          t("最早复查|Eligible|再検査可|재검 가능")+" UTC+8 |", "|---|---:|---:|---:|---:|---|---|"])
            for r in rows:
                protocols = " / ".join(str(r[k]) if r[k] is not None else "—" for k in ("http","https","rtsp"))
                sample = f'{r["passed"]}/{r["sampled"]}' if r["sampled"] else "—"
                sec = r["seconds"] if r["seconds"] is not None else "—"
                lines.append(f'| {r["file"]} | {protocols} | {sample} | {r["published"]} | {sec} | '+
                             t(REASONS[r["reason"]])+" | "+(r["due"] or "—")+" |")
            lines.append("")
        lines.append("</details>")
    return "\n".join(lines)
