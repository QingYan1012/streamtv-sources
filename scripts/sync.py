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


def normalize_name(name: str) -> str:
    cleaned = re.sub(
        r"\b(8k|4k|uhd|fhd|full ?hd|hd|sd|2160p|1080p|1080i|720p|576p|480p|360p|240p)\b",
        " ",
        name,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"(超高清|全高清|超蓝光|蓝光|超清|标清|高清|极清|原画)", " ", cleaned)
    cleaned = re.sub(r"\[[^\]]*\]", " ", cleaned)
    return re.sub(r"[\s\-_.()\[\]]+", "", cleaned.lower()) or name.strip().lower()


def infer_group(name: str, existing: str) -> str:
    upper = name.upper()
    if "CCTV" in upper or "CGTN" in upper or "央视" in name:
        return "央视频道"
    if "卫视" in name:
        return "卫视频道"
    if any(k in name for k in ("翡翠", "明珠", "凤凰", "TVB", "香港", "澳门", "台湾", "东森", "中天")):
        return "港澳台"
    if existing and existing.lower() not in ("undefined", "general", "未分组", ""):
        return existing
    return "其他频道"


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
    "iptv m3u cn in:name,description",
    "iptv-api in:name,description",
    "iptv ipv4 m3u txt in:name,description",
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


def discover_github_playlists(
    *,
    own_repo: str,
    max_repos_per_query: int = 6,
    max_files_per_repo: int = 3,
    max_total: int = 30,
) -> list[str]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    seen_repos: set[str] = {own_repo.lower()}
    candidates: list[str] = []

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
            if not full_name or full_name.lower() in seen_repos:
                continue
            seen_repos.add(full_name.lower())

            tree_url = f"https://api.github.com/repos/{full_name}/git/trees/{branch}?recursive=1"
            try:
                tree_data = json.loads(fetch_text(tree_url, timeout=12.0, headers=headers))
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] tree fetch failed ({full_name}): {exc}")
                continue

            picked = 0
            for node in tree_data.get("tree", []):
                if node.get("type") != "blob":
                    continue
                path = node.get("path") or ""
                size = int(node.get("size") or 0)
                if not _is_playlist_candidate(path, size):
                    continue
                encoded_path = "/".join(urllib.parse.quote(part) for part in path.split("/"))
                candidates.append(f"https://raw.githubusercontent.com/{full_name}/{branch}/{encoded_path}")
                picked += 1
                if picked >= max_files_per_repo or len(candidates) >= max_total:
                    break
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


def probe_stream(entry: ChannelEntry, timeout: float) -> tuple[ChannelEntry, bool]:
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
                if "#EXTINF" not in text and ".ts" not in text and ".m3u8" not in text and "http" not in text:
                    return entry, False
            elif not has_non_null_ts_packet(chunk):
                return entry, False
            entry.latency_ms = int((time.monotonic() - started) * 1000)
            return entry, True
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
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
    parser.add_argument("--timeout", type=float, default=7.0)
    parser.add_argument("--workers", type=int, default=24)
    parser.add_argument("--max-per-channel", type=int, default=4)
    args = parser.parse_args()

    root = Path(args.root)
    raw_entries: list[ChannelEntry] = []

    seed_file = root / "seed.m3u"
    if seed_file.exists():
        raw_entries.extend(parse_playlist(seed_file.read_text(encoding="utf-8", errors="replace")))

    upstream_file = root / "upstream.txt"
    manual_urls, auto_urls = load_upstream_sections(upstream_file)
    manual_set = set(manual_urls)

    if not args.merge_only:
        discovered_candidates = (
            discover_github_playlists(own_repo=args.repo) if args.discover else []
        )
        valid_auto: list[str] = []
        for url in dict.fromkeys([*auto_urls, *discovered_candidates]):
            if url in manual_set:
                try:
                    raw_entries.extend(parse_playlist(fetch_text(url)))
                except Exception as exc:  # noqa: BLE001
                    print(f"[warn] skip manual upstream {url}: {exc}")
                continue
            try:
                parsed = parse_playlist(fetch_text(url))
                if len(parsed) >= 5:
                    raw_entries.extend(parsed)
                    valid_auto.append(url)
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] skip auto upstream {url}: {exc}")

        for url in manual_urls:
            try:
                raw_entries.extend(parse_playlist(fetch_text(url)))
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] skip manual upstream {url}: {exc}")

        if args.discover:
            save_upstream_sections(upstream_file, manual_urls, valid_auto[:40])

    # Deduplicate strictly by stream URL.
    seen_urls: set[str] = set()
    unique_entries: list[ChannelEntry] = []
    for entry in raw_entries:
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

    group_order = {"央视频道": 0, "卫视频道": 1, "港澳台": 2, "其他频道": 3}
    grouped: dict[str, list[ChannelEntry]] = {}
    for entry in healthy:
        grouped.setdefault(normalize_name(entry.name), []).append(entry)

    final_entries: list[ChannelEntry] = []
    for key in sorted(grouped.keys()):
        routes = sorted(grouped[key], key=lambda e: e.latency_ms if e.latency_ms is not None else 999999)
        final_entries.extend(routes[: args.max_per_channel])

    final_entries.sort(key=lambda e: (group_order.get(e.group, 99), e.group, normalize_name(e.name)))

    sub_url = f"https://fastly.jsdelivr.net/gh/{args.repo}@{args.branch}/live.m3u"
    (root / "live.m3u").write_text(render_m3u(final_entries, sub_url=sub_url), encoding="utf-8")
    (root / "live.txt").write_text(render_txt(final_entries), encoding="utf-8")
    status = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "total_scanned": len(unique_entries),
        "healthy_streams": len(healthy),
        "published_streams": len(final_entries),
        "unique_channels": len(grouped),
        "subscription_url": sub_url,
    }
    (root / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"scanned={len(unique_entries)} healthy={len(healthy)} published={len(final_entries)} channels={len(grouped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
