<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>Live TV and programme guides · Regional checks · Four releases a day</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[Monitor & QR codes](https://qingyan1012.github.io/streamtv-sources/)　·　[Subscribe](#subscribe)　·　[Health](#health)　·　[Release log](#history)　·　[Directory](#catalog)　·　[Player guide](#players)　·　[Setup](#setup)　·　[History](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-en.svg"><img src="docs/dashboard/overview-en.svg" alt="Streams, channels, high bitrate and active sources"></picture>

**Updated**　2026-12-28 09:37 (UTC+8)　·　**20,183** channels　·　**35,944** streams

<a name="subscribe"></a>

## ![Subscriptions & QR codes](docs/dashboard/part-1-en.svg)

**Quick subscriptions · M3U**　[TV box](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[Mobile](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[Overseas](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[Travel](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[HD](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.

On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.

Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz)

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Mainland China 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| Outside mainland China | 33,123 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| Both regions 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| TV box essentials | 1,306 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| All channels | 35,944 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| Mainland China · HD 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| Overseas · HD | 20,852 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) |
| Overseas stable | 25,836 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*Not yet available · Mainland stable 🟡 / Both regions stable 🟡 / Hong Kong / Hong Kong HD / Hong Kong stable / Hong Kong + overseas*

<details>
<summary>Scan an M3U code · Click to enlarge</summary>

<table>
<tr><td align="center"><a href="docs/qr/raw/domestic.png"><img src="docs/qr/raw/domestic.png" width="144" alt="domestic M3U"></a><br>Mainland China · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>Outside mainland China · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/global.png"><img src="docs/qr/raw/global.png" width="144" alt="global M3U"></a><br>Both regions · GitHub Raw</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>TV box essentials · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/live.png"><img src="docs/qr/raw/live.png" width="144" alt="live M3U"></a><br>All channels · GitHub Raw</td><td align="center"><a href="docs/qr/raw/domestic_hq.png"><img src="docs/qr/raw/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>Mainland China · HD · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/overseas_hq.png"><img src="docs/qr/raw/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>Overseas · HD · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>Overseas stable · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>Copyable URLs and mirrors</summary>

**Mainland China** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**Outside mainland China** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**Both regions** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**TV box essentials** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**All channels** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**Mainland China · HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**Overseas · HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**Overseas stable** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt
```

</details>

[↑ Back to top](#top)

<a name="health"></a>

## ![Nodes & health](docs/dashboard/part-2-en.svg)

![Regional pass rates](docs/dashboard/nodes-en.svg)

[Hong Kong node setup](docs/hongkong-node.md)

| Metric | Mainland China | Hong Kong | Overseas |
|---|---:|---:|---:|
| Status | 🟡 Previous data | Disabled | 🟢 Updated |
| Checked (UTC+8) | 2026-12-21 09:09 | — | 2026-12-28 09:29 |
| Passed / tested | 2,587 / 17,740 | — | 42,562 / 82,283 |
| Pass rate | 14.58% | — | 51.73% |
| Coverage | 17.65% | — | 100.00% |
| Decoded / sampled | 36 / 100 | — | 64 / 100 |
| Channels | 1172 | — | 21238 |
| Stable streams | 0 | — | 25836 |
| Also passed elsewhere | — | — | — |

Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.

![Channel reliability and coverage](docs/dashboard/health-en.svg)

The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.

### 7 and 30 days · Unique healthy streams per URL tested · 49.65%

![7 and 30 days · Unique healthy streams per URL tested](docs/dashboard/trends-en.svg)

Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### Last seven releases

| Release (UTC+8) | Streams | Added / removed | Candidate yield |
|---|---:|---:|---:|
| 12-28 09:37 | 35,944 | +6,670 / −3,724 | 49.65% (-6.64 pp) |
| 12-28 03:37 | 32,998 | +4,178 / −4,113 | 56.29% (+1.35 pp) |
| 12-27 21:37 | 32,933 | +3,966 / −5,189 | 54.95% (-2.12 pp) |
| 12-27 15:37 | 34,156 | +3,638 / −4,301 | 57.07% (-2.42 pp) |
| 12-27 09:37 | 34,819 | +4,179 / −3,725 | 59.49% (-0.86 pp) |
| 12-27 03:37 | 34,365 | +4,402 / −3,897 | 60.35% (+2.06 pp) |
| 12-26 21:37 | 33,860 | +4,020 / −4,525 | 58.28% (-1.10 pp) |

URLs are compared exactly, including temporary parameters. pp means percentage points.

### Playback and reliability

> ⚠️ No domestic pickup observed. Previous feeds retained where available. · Last check 2026-12-21 09:09

Main feed overseas retest **92.0% (92/100)** · URL retention **88.71%** · Release delay **1 s**

Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.

Recorded releases in 30 days · Domestic delivery **6.5% (2/31)** · On time (<60 s late) **64.5% (20/31)**

| Node | 7d | 30d | Quarantine |
|---|---:|---:|---:|
| Mainland China | — | — | — |
| Hong Kong | — | — | — |
| Outside mainland China | 58.4% (1,127,961/1,930,048) | 57.5% (1,165,971/2,027,764) | 98789 |

Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.

**Gcore CDN** · 33/113 eligible · 2026-12-28 11:45 UTC+8 · [JSON](docs/dashboard/delivery.json)

| Mirror | Passed | Preferred | Median | Max age | Max failure streak | Recovered |
|---|---|---|---|---|---|---|
| Gcore | 33/113 | 0 | 120 ms | 517 min | 49 | 2026-12-28 11:45 |
| GitHub Raw | 113/113 | 113 | 171 ms | — | 0 | 2026-12-28 03:52 |
| Fastly | 49/113 | 0 | 207 ms | 618 min | 43 | 2026-12-28 10:37 |
| jsDelivr | 113/113 | 0 | 584 ms | 14 min | 0 | 2026-12-28 10:07 |
| Gcore SHA | 113/113 | 0 | 580 ms | 9 min | 0 | 2026-12-28 09:52 |
| Fastly SHA | 113/113 | 0 | 377 ms | 57 min | 0 | — |

Mirrors return after two successful checks. SHA links are snapshots. Subscribe via Pages. · [30d JSON](docs/dashboard/mirror-history.json)

| Mirror | Matched | Eligible | Changed match | Confirming | Max releases behind | Request errors | 30d mean recovery |
|---|---|---|---|---|---|---|---|
| Gcore | 29.2% | 29.2% | 21.57% | 0 | 3 | — | 5806.4 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Fastly | 43.36% | 43.36% | 37.25% | 0 | 2 | — | 1816.8 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | — |

Last seven releases · GitHub Raw 100.0% / jsDelivr 99.62% / Fastly 41.59% / Gcore 35.78% / Gcore SHA 100.0% / Fastly SHA 100.0%

30d recovery ranking (median seconds, samples) · Fastly 1817s (38) / Gcore 5804s (22)

<details><summary>Top ten stale files (releases behind)</summary>

- Gcore · epg_upstream.txt · 3
- Gcore · playlists/cn_ipv6.m3u · 3
- Gcore · playlists/en.m3u · 3
- Gcore · playlists/overseas_stable.txt · 3
- Gcore · playlists/provinces/anhui.txt · 3
- Gcore · playlists/provinces/chongqing.m3u · 3
- Gcore · playlists/provinces/chongqing.txt · 3
- Gcore · playlists/provinces/fujian.m3u · 3
- Gcore · playlists/provinces/guangdong.txt · 3
- Gcore · playlists/provinces/guangxi.txt · 3

</details>

> ⚠️ Recovered mirrors rejoin the ranking after verification.

<details><summary>CDN · 79</summary>

- live.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/live.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/live.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)
- epg.xml.gz · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- epg_upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/cn.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn_cctv.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_cctv.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_lite.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/en.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/ja.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u)
- playlists/ja.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt)
- playlists/ko.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u)
- playlists/ko.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/multi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/multi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/overseas.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)
- playlists/overseas_stable.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/overseas_stable.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/anhui.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/anhui.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.txt)
- playlists/provinces/beijing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/beijing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/beijing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.txt)
- playlists/provinces/chongqing.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)
- playlists/provinces/chongqing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/fujian.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)
- playlists/provinces/fujian.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.txt)
- playlists/provinces/guangdong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangdong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)
- playlists/provinces/guangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hainan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hainan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.txt)
- playlists/provinces/hebei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/heilongjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)
- playlists/provinces/heilongjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/hubei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hubei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/hunan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hunan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/jiangsu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)
- playlists/provinces/jiangsu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jiangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.txt)
- playlists/provinces/jilin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)
- playlists/provinces/jilin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/liaoning.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)
- playlists/provinces/liaoning.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)
- playlists/provinces/ningxia.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/ningxia.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/ningxia.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.txt)
- playlists/provinces/qinghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shaanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shaanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)
- playlists/provinces/shandong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)
- playlists/provinces/shanghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.txt)
- playlists/provinces/shanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)
- playlists/provinces/shanxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/sichuan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)
- playlists/provinces/sichuan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.txt)
- playlists/provinces/tianjin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/tianjin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.txt)
- playlists/provinces/xinjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xizang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xizang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.txt)
- playlists/provinces/yunnan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)
- playlists/provinces/yunnan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.txt)
- playlists/provinces/zhejiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)
- playlists/provinces/zhejiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.txt)
- playlists/zh.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u)
- playlists/zh.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt)
- upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/upstream.txt)

</details>

<details>
<summary>Collection details and mirrors</summary>

URL-unique: `300,639` · Scanned: `90,283` · Unqueued: `210,356`

Active sources 323/327 · Collected 841,191 · Unique passing streams 44,827 · High bitrate 21,995 · Programmes 110,000

[M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ Back to top](#top)

<a name="catalog"></a>

## ![Channels & regions](docs/dashboard/part-3-en.svg)

![Stream counts and language distribution](docs/dashboard/distribution-en.svg)

Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| China collection | 28,601 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| CCTV and CGTN | 3,046 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| Satellite and local TV | 4,568 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| Other Chinese TV | 20,987 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| Chinese HD and high bitrate | 14,982 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| Chinese IPv4 | 28,601 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| Chinese IPv6 | 1,734 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| Chinese | 28,603 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| English | 1,173 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| Japanese | 341 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| Korean | 279 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| Other languages | 5,548 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

<details>
<summary>🗺️ Provincial playlists · 31 (M3U / TXT)</summary>

**North China**　[北京 · Beijing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**Northeast**　[辽宁 · Liaoning](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**East China**　[上海 · Shanghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**Central China**　[河南 · Henan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**South China**　[广东 · Guangdong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**Southwest**　[重庆 · Chongqing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**Northwest**　[陕西 · Shaanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 Adult channels (18+)</summary>

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Adult channels (18+) | 5,010 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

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

### How regional nodes work

```mermaid
flowchart TD
    A["Collect and deduplicate"] --> B["Mainland China"]
    A --> C["GitHub Actions"]
    B --> D["domestic / domestic_hq"]
    C --> E["overseas / overseas_hq"]
    B --> F["global"]
    C --> F
    A --> H["Hong Kong (optional)"]
    H --> I["hongkong / hongkong_hq / hongkong_stable"]
    H --> J["hongkong_global"]
    C --> J
    classDef source fill:#122846,stroke:#72cbff,color:#fff
    classDef cn fill:#0b4947,stroke:#56e1bd,color:#fff
    classDef os fill:#372c67,stroke:#bfabff,color:#fff
    classDef shared fill:#563716,stroke:#ffc36a,color:#fff
    class A source
    class B,D cn
    class C,E os
    class F shared
```

We collect URLs from public repositories, indexes and upstream lists. Active nodes check media segments independently and rank routes by latency and recent reliability. If the mainland node misses a run, previously published mainland and shared feeds stay available. Links appear after the first successful release.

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
