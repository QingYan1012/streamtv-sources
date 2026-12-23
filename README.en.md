<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>Live TV and programme guides · Two regions · Four releases a day</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[Monitor & QR codes](https://qingyan1012.github.io/streamtv-sources/)　·　[Subscribe](#subscribe)　·　[Health](#health)　·　[Release log](#history)　·　[Directory](#catalog)　·　[Player guide](#players)　·　[Setup](#setup)　·　[History](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-en.svg"><img src="docs/dashboard/overview-en.svg" alt="Streams, channels, high bitrate and active sources"></picture>

**Updated**　2026-12-23 10:23 (UTC+8)　·　**19,203** channels　·　**33,270** streams

<a name="subscribe"></a>

## ![Subscriptions & QR codes](docs/dashboard/part-1-en.svg)

**Quick subscriptions · M3U**　[TV box](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[Mobile](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u)　/　[Overseas](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[Travel](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u)　/　[HD](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u)

Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.

On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.

Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz)

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Mainland China 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| Outside mainland China | 31,081 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| Both regions 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| TV box essentials | 1,300 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| All channels | 33,270 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| Mainland China · HD 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| Overseas · HD | 19,651 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) |
| Overseas stable | 25,116 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*Not yet available · Mainland stable 🟡 / Both regions stable 🟡*

<details>
<summary>Scan an M3U code · Click to enlarge</summary>

<table>
<tr><td align="center"><a href="docs/qr/domestic.png"><img src="docs/qr/domestic.png" width="144" alt="domestic M3U"></a><br>Mainland China · Gcore</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>Outside mainland China · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/global.png"><img src="docs/qr/global.png" width="144" alt="global M3U"></a><br>Both regions · Gcore</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>TV box essentials · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/live.png"><img src="docs/qr/live.png" width="144" alt="live M3U"></a><br>All channels · Gcore</td><td align="center"><a href="docs/qr/domestic_hq.png"><img src="docs/qr/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>Mainland China · HD · Gcore</td></tr>
<tr><td align="center"><a href="docs/qr/overseas_hq.png"><img src="docs/qr/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>Overseas · HD · Gcore</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>Overseas stable · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>Copyable URLs and mirrors</summary>

**Mainland China** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt
```

**Outside mainland China** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**Both regions** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt
```

**TV box essentials** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt
```

**All channels** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt
```

**Mainland China · HD** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt
```

**Overseas · HD** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt
```

**Overseas stable** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt
```

</details>

[↑ Back to top](#top)

<a name="health"></a>

## ![Nodes & health](docs/dashboard/part-2-en.svg)

![Regional pass rates](docs/dashboard/nodes-en.svg)

| Metric | Mainland China | Overseas |
|---|---:|---:|
| Status | 🟡 Previous data | 🟢 Updated |
| Checked (UTC+8) | 2026-12-21 09:09 | 2026-12-23 10:20 |
| Passed / tested | 2,587 / 17,740 | 39,779 / 68,098 |
| Pass rate | 14.58% | 58.41% |
| Coverage | 17.65% | 100.00% |
| Decoded / sampled | 36 / 100 | 69 / 100 |

Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.

![Channel reliability and coverage](docs/dashboard/health-en.svg)

The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.

### 7 and 30 days · Unique healthy streams per URL tested · 55.26%

![7 and 30 days · Unique healthy streams per URL tested](docs/dashboard/trends-en.svg)

Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### Last seven releases

| Release (UTC+8) | Streams | Added / removed | Candidate yield |
|---|---:|---:|---:|
| 12-23 10:23 | 33,270 | +4,236 / −3,624 | 55.26% (-1.84 pp) |
| 12-23 04:11 | 32,658 | +3,572 / −3,917 | 57.10% (+0.54 pp) |
| 12-22 22:58 | 33,003 | +4,777 / −4,038 | 56.56% (+2.55 pp) |
| 12-22 16:25 | 32,264 | +3,656 / −4,751 | 54.01% (-2.98 pp) |
| 12-22 10:08 | 33,359 | +4,370 / −4,349 | 56.99% (+2.60 pp) |
| 12-22 03:41 | 33,338 | +4,286 / −3,802 | 54.39% (+16.91 pp) |
| 12-22 00:33 | 32,854 | +4,853 / −4,110 | 37.48% (-1.73 pp) |

URLs are compared exactly, including temporary parameters. pp means percentage points.

### Playback and reliability

> ⚠️ No domestic pickup observed. Previous feeds retained where available. · Last check 2026-12-21 09:09

Main feed overseas retest **97.0% (97/100)** · URL retention **88.90%** · Release delay **2773 s**

Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.

> ⚠️ Published after the target time · 46 min

Recorded releases in 30 days · Domestic delivery **18.2% (2/11)** · On time (<60 s late) **18.2% (2/11)**

| Node | 7d | 30d | Quarantine |
|---|---:|---:|---:|
| Mainland China | — | — | — |
| Outside mainland China | 50.4% (348,762/692,606) | 50.4% (348,762/692,606) | 66057 |

Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.

**Gcore CDN** · 102/113 matching files · 2026-12-23 10:45 UTC+8 · [JSON](docs/dashboard/delivery.json)

> ⚠️ These files use fallback mirrors until Gcore matches again.

<details><summary>Raw / Fastly / Pages · 9</summary>

- epg.xml.gz · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_cctv.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_lite.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- playlists/overseas.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_stable.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/provinces/guangdong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/hunan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/liaoning.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)

</details>

<details>
<summary>Collection details and mirrors</summary>

URL-unique: `222,762` · Scanned: `76,098` · Unqueued: `146,664`

Active sources 319/327 · Collected 753,076 · Unique passing streams 42,048 · High bitrate 20,734 · Programmes 110,000

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [status.json](status.json)

</details>

[↑ Back to top](#top)

<a name="catalog"></a>

## ![Channels & regions](docs/dashboard/part-3-en.svg)

![Stream counts and language distribution](docs/dashboard/distribution-en.svg)

Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| China collection | 26,054 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| CCTV and CGTN | 3,991 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| Satellite and local TV | 3,830 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| Other Chinese TV | 18,233 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| Chinese HD and high bitrate | 13,701 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| Chinese IPv4 | 26,054 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| Chinese IPv6 | 1,741 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| Chinese | 26,056 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| English | 1,250 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| Japanese | 209 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| Korean | 312 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| Other languages | 5,443 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

<details>
<summary>🗺️ Provincial playlists · 31 (M3U / TXT)</summary>

**North China**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**Northeast**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**East China**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**Central China**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**South China**　[广东 · Guangdong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**Southwest**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**Northwest**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 Adult channels (18+)</summary>

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Adult channels (18+) | 5,013 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

</details>

[↑ Back to top](#top)
<!-- STATS_END -->

<a name="players"></a>

## ![Players & TV guide](docs/dashboard/part-4-en.svg)

### Choose a player

**Windows / macOS**　Open the M3U URL as a network stream in [VLC](https://www.videolan.org/vlc/). If only the first entry starts, use the playlist pane to switch channels.

**Android TV**　Install [Kodi](https://kodi.tv/download/android/) and enable [IPTV Simple Client](https://kodi.wiki/view/Add-on:IPTV_Simple_Client). Set the M3U URL for channels and the XMLTV URL below for the guide.

**iPhone / iPad**　Test the network URL in [VLC](https://apps.apple.com/app/id650377962). For a full programme guide, choose an app supporting M3U and XMLTV.

<details>
<summary>Import and refresh</summary>

Copy a link from the table above. Add it as a remote playlist for automatic refresh. Downloaded files are snapshots.

**TV and set-top box**　Open the [portal](https://qingyan1012.github.io/streamtv-sources/) on your phone and choose the TV box list. Add the M3U URL to your TV app or use its QR import if supported. Test one channel before enabling refresh.

**Phone or tablet**　Long-press M3U to copy the link. Create a playlist in your IPTV app and import the URL. If it loads empty, try GitHub Raw in the same row.

**Desktop**　Open a network stream in an M3U-compatible player. Paste the URL and open the playlist pane to switch channels. Repeated names usually indicate alternate routes.

</details>

### 🗓️ Programme guide · EPG

Paste this XMLTV URL into the guide settings. Compatible players can also read the guide URL from the M3U header.

```text
https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [EPG sources](epg_upstream.txt)

[↑ Back to top](#top)

## ![Sync & publication](docs/dashboard/part-5-en.svg)

![UTC+8](docs/dashboard/timeline-en.svg)

The timeline shows actual times from the last release. The schedule is below. Dashes indicate missing measurements.

Four runs per day in Beijing time (UTC+8). The preparation window opens 105 minutes before publication. Queues, network errors and caching may delay availability.

| Stage | ① | ② | ③ | ④ |
|---|---|---|---|---|
| Collection starts | 01:52 | 07:52 | 13:52 | 19:52 |
| Target publication | 03:37 | 09:37 | 15:37 | 21:37 |

### How the two nodes work

```mermaid
flowchart TD
    A["Collect and deduplicate"] --> B["Mainland China"]
    A --> C["GitHub Actions"]
    B --> D["domestic / domestic_hq"]
    C --> E["overseas / overseas_hq"]
    B --> F["global"]
    C --> F
    classDef source fill:#122846,stroke:#72cbff,color:#fff
    classDef cn fill:#0b4947,stroke:#56e1bd,color:#fff
    classDef os fill:#372c67,stroke:#bfabff,color:#fff
    classDef shared fill:#563716,stroke:#ffc36a,color:#fff
    class A source
    class B,D cn
    class C,E os
    class F shared
```

We collect URLs from public repositories, indexes and upstream lists. Both nodes check media segments independently and rank routes by latency and recent reliability. If the mainland node misses a run, previously published mainland and shared feeds stay available. Links appear after the first successful release.

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

**Route selection**　Routes are grouped by latency. Preference goes to routes that passed the last two checks and at least four of the last eight. Alternate hosts provide fallbacks.

**HD selection**　Video routes qualify at 2.5 Mbps, 1080 vertical pixels or 50 fps. Values may come from manifests or estimates. Actual quality can vary.

<a name="setup"></a>

[↑ Back to top](#top)

## ![Setup & support](docs/dashboard/part-6-en.svg)

[Windows and Linux nodes (Chinese)](docs/regional-node.md)　·　[Docker portal (Chinese)](docs/docker.md)

<details>
<summary>How do I host the portal locally?</summary>

```bash
git clone https://github.com/QingYan1012/streamtv-sources.git
cd streamtv-sources
docker compose up -d --build
```

Open the [local portal](http://localhost:8080/). The container serves a snapshot. Update the checkout and rebuild to refresh it.

</details>

<details>
<summary>No picture, buffering or outdated playlists?</summary>

**Blank screen or 403**　Refresh and try the same channel on another host. Record its group and failure time if only one route fails.

**Buffering**　Try the standard feed instead of HD. If several routes stall, retest over Ethernet.

**Empty guide**　Check the XMLTV URL and time zone. For missing individual listings, match the M3U tvg-id against XMLTV channel IDs.

**No IPv6 connectivity**　Use the IPv4 list until the device, router and provider all support IPv6.

**Regional availability**　Choose the list for your connection. Two successful probes do not cover every provider. Use sources licensed for your location.

**Outdated subscription**　Check the release and node times. Confirm a URL was saved, clear the player cache, then try the GitHub Raw link in the same row.

</details>

## 🤝 Contributing

[★ Star](https://github.com/QingYan1012/streamtv-sources)　·　[⑂ Fork](https://github.com/QingYan1012/streamtv-sources/fork)　·　[Report an issue](https://github.com/QingYan1012/streamtv-sources/issues/new)　·　[Pull requests](https://github.com/QingYan1012/streamtv-sources/pulls)

Report unavailable or mislabeled channels in [Issues](https://github.com/QingYan1012/streamtv-sources/issues) with the channel, playlist, region, ISP and test time. Omit URLs containing credentials. Run the tests below before submitting changes.

```bash
python -m unittest discover -s tests -v
```

---

> [!IMPORTANT]
> **Disclaimer & Open-Source License**:
> - All playlists and channel links are collected from public internet resources for educational, research, and testing purposes only. Commercial use is strictly prohibited.
> - This repository does not host or store any media streams. For copyright or takedown requests, please contact **chuxinbengui@gmail.com** and we will remove the content promptly.
> - Open-sourced under the **[MIT License](LICENSE)**.

[↑ Back to top](#top)
