<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>Live TV and programme guides · Regional checks · Four releases a day</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[Monitor & QR codes](https://qingyan1012.github.io/streamtv-sources/)　·　[Subscribe](#subscribe)　·　[Health](#health)　·　[Release log](#history)　·　[Directory](#catalog)　·　[Player guide](#players)　·　[Setup](#setup)　·　[History](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-en.svg"><img src="docs/dashboard/overview-en.svg" alt="Streams, channels, high bitrate and active sources"></picture>

Active retained 346 · Retained 359 / 530 · Capacity used 67.74% · Added +17

**Updated**　2026-12-31 21:37 (UTC+8)　·　**24,766** channels　·　**43,848** streams

<a name="subscribe"></a>

## ![Subscriptions & QR codes](docs/dashboard/part-1-en.svg)

**Quick subscriptions · M3U**　[TV box](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u)　/　[Mobile](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u)　/　[Overseas](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u)　/　[Travel](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u)　/　[HD](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u)

Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.

On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.

Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Mainland China | 8,316 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| Outside mainland China | 37,087 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| Both regions | 7,696 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| TV box essentials | 1,297 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| All channels | 43,848 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| Mainland China · HD | 3,933 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| Overseas · HD | 20,139 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| Overseas stable | 28,621 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |

*Not yet available · Mainland stable / Both regions stable / Hong Kong / Hong Kong HD / Hong Kong stable / Hong Kong + overseas*

<details>
<summary>Scan an M3U code · Click to enlarge</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>Mainland China · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>Outside mainland China · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>Both regions · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>TV box essentials · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>All channels · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>Mainland China · HD · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>Overseas · HD · Pages</td><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>Overseas stable · Pages</td></tr>
</table>

</details>

<details>
<summary>Copyable URLs and mirrors</summary>

**Mainland China** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt
```

**Outside mainland China** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.txt
```

**Both regions** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.txt
```

**TV box essentials** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt
```

**All channels** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.txt
```

**Mainland China · HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt
```

**Overseas · HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.txt
```

**Overseas stable** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt
```

</details>

[↑ Back to top](#top)

<a name="health"></a>

## ![Nodes & health](docs/dashboard/part-2-en.svg)

![Regional pass rates](docs/dashboard/nodes-en.svg)

[Hong Kong node setup](docs/hongkong-node.md)

| Metric | Mainland China | Hong Kong | Overseas |
|---|---:|---:|---:|
| Status | 🟢 Updated | Disabled | 🟢 Updated |
| Checked (UTC+8) | 2026-12-31 20:38 | — | 2026-12-31 20:26 |
| Passed / tested | 9,284 / 18,020 | — | 47,126 / 73,616 |
| Pass rate | 51.52% | — | 64.02% |
| Coverage | 24.48% | — | 100.00% |
| Decoded / sampled | 44 / 100 | — | 67 / 100 |
| Channels | 5925 | — | 24058 |
| Stable streams | 0 | — | 28621 |
| Also passed elsewhere | 8534 | — | 8534 |

Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.

![Channel reliability and coverage](docs/dashboard/health-en.svg)

The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.

### 7 and 30 days · Unique healthy streams per URL tested · 53.73%

![7 and 30 days · Unique healthy streams per URL tested](docs/dashboard/trends-en.svg)

Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### Last seven releases

| Release (UTC+8) | Streams | Added / removed | Candidate yield |
|---|---:|---:|---:|
| 12-31 21:37 | 43,848 | +5,809 / −7,939 | 53.73% (-3.83 pp) |
| 12-31 15:37 | 45,978 | +5,054 / −6,239 | 57.56% (-1.01 pp) |
| 12-31 09:37 | 47,163 | +6,062 / −4,948 | 58.57% (+1.40 pp) |
| 12-31 03:37 | 46,049 | +6,454 / −4,934 | 57.18% (+2.96 pp) |
| 12-30 21:37 | 44,529 | +5,888 / −7,229 | 54.22% (-1.06 pp) |
| 12-30 15:37 | 45,870 | +4,558 / −7,772 | 55.28% (-3.38 pp) |
| 12-30 09:37 | 49,084 | +7,069 / −4,322 | 58.66% (+1.94 pp) |

URLs are compared exactly, including temporary parameters. pp means percentage points.

### Playback and reliability

Main feed overseas retest **97.0% (97/100)** · URL retention **82.73%** · Release delay **0 s**

Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.

#### Last seven preparations (seconds)

| UTC+8 | Collect | Filter | Probe | Package + regional checks | Total |
|---|---:|---:|---:|---:|---:|
| 2026-12-31 21:37 | 170.6 | 17.1 | 782.6 | 789.0 | 1759.3 |
| 2026-12-31 15:37 | 195.9 | 16.9 | 801.8 | 254.9 | 1269.5 |
| 2026-12-31 09:37 | 137.3 | 13.4 | 704.3 | 210.6 | 1065.6 |
| 2026-12-31 03:37 | 146.5 | 13.8 | 615.9 | 243.1 | 1019.3 |
| 2026-12-30 21:37 | 159.0 | 18.9 | 770.1 | 244.1 | 1192.0 |
| 2026-12-30 15:37 | 189.5 | 15.7 | 706.9 | 231.2 | 1143.3 |
| 2026-12-30 09:37 | 152.2 | 16.2 | 704.2 | 237.7 | 1110.4 |

Source tiers · S 124 / A 191 / B 35 / C 1 / D 9

#### Main playlist contributions

Feed checks (blocked / adult flags / new fingerprints / temporary holds) · 7862 / 33673 / 268 / 1443

New channels (first / second / three consecutive releases / interrupted) · 2413 / 1304 / 994 / 493

| Source | Published | Exclusive | New routes | New channels | New channel-host pairs | Stable routes |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 43848 | — | 5809 | 2413 | 5534 | 25474 |
| QingYan1012/streamtv-sources | 27581 | 2798 | 0 | 145 | 493 | 18724 |
| CCSH/IPTV | 11604 | 1053 | 1269 | 879 | 1217 | 7504 |
| luochen1975/2026myvt2 | 8707 | 1841 | 922 | 257 | 835 | 4771 |
| Tarke4618/iptv | 8179 | 253 | 672 | 537 | 1026 | 5873 |
| allvinhsw/iptv-live | 7368 | 397 | 802 | 476 | 771 | 5092 |
| gjx0753/live | 5951 | 79 | 524 | 63 | 480 | 3921 |
| pq0000/iptv-auto | 5212 | 4 | 563 | 353 | 511 | 3600 |
| alvendarthy/tv-live | 5185 | 69 | 536 | 305 | 494 | 3648 |
| cheney-hub/tvbox-feed | 4862 | 15 | 534 | 304 | 522 | 3383 |
| duckkota.github.io@1140f4a7 | 4332 | 0 | 511 | 318 | 528 | 2905 |
| aamm308/iptv-playlist | 4317 | 832 | 759 | 145 | 752 | 1476 |
| Zaman-Topu/Ip-tv-Collection | 4253 | 8 | 425 | 287 | 425 | 3020 |
| dong20210702/tv-live-aggregator | 4145 | 68 | 751 | 638 | 712 | 2592 |
| qingtingjjjjjjj/iptv-API | 3906 | 17 | 357 | 4 | 342 | 2363 |
| LiuQ780/m3utv | 3402 | 4 | 349 | 288 | 341 | 2276 |
| iptv-org/iptv | 3300 | 0 | 337 | 282 | 333 | 2212 |
| iptv-org.github.io@64b7976c | 3230 | 0 | 329 | 280 | 328 | 2169 |
| iptv-org.github.io@8b4da8b5 | 3230 | 0 | 329 | 280 | 328 | 2169 |
| iptv-org.github.io@97a81732 | 3230 | 0 | 329 | 280 | 328 | 2169 |
| iptv-org.github.io@bfa2cbff | 3230 | 0 | 329 | 280 | 328 | 2169 |

<details><summary>Exclusive · Top 20</summary>

1. QingYan1012/streamtv-sources · 2798
2. luochen1975/2026myvt2 · 1841
3. CCSH/IPTV · 1053
4. aamm308/iptv-playlist · 832
5. freetv.us.ci@0c2686a9 · 722
6. zhongyuan689/20260627iptv · 574
7. allvinhsw/iptv-live · 397
8. Tarke4618/iptv · 253
9. gclgg/iptv-api · 228
10. JE668/m3u-checker-max · 210
11. niefeng712/iptv-lunbo-auto · 131
12. zeee-u/lzh06 · 128
13. hebijunge/tvbox-config · 119
14. jisoypub/iptv · 102
15. xiaolong-nihao/IPTV-api · 82
16. gjx0753/live · 79
17. LIUJEI/ZBTV · 78
18. qaz1371041/iptv-api-1 · 71
19. alvendarthy/tv-live · 69
20. dong20210702/tv-live-aggregator · 68

</details>

<details><summary>New channels · Top 20</summary>

1. CCSH/IPTV · 879
2. dong20210702/tv-live-aggregator · 638
3. zhongyuan689/20260627iptv · 600
4. Tarke4618/iptv · 537
5. allvinhsw/iptv-live · 476
6. zhongyuan689/0628iptv · 392
7. pq0000/iptv-auto · 353
8. duckkota.github.io@1140f4a7 · 318
9. alvendarthy/tv-live · 305
10. cheney-hub/tvbox-feed · 304
11. LiuQ780/m3utv · 288
12. Zaman-Topu/Ip-tv-Collection · 287
13. duckkota.github.io@07730ba2 · 286
14. iptv-org/iptv · 282
15. iptv-org.github.io@64b7976c · 280
16. iptv-org.github.io@8b4da8b5 · 280
17. iptv-org.github.io@97a81732 · 280
18. iptv-org.github.io@bfa2cbff · 280
19. duckkota.github.io@087c1578 · 279
20. dearbulut.github.io@da02b664 · 271

</details>

<details><summary>Tracked files and watchlist</summary>

**10000ge10000/iptv-api** · 1 files · HTTP(S) — · Passed — · Published 16

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 16 | 0.36 | Published | — |

**alantang1977/IPTV_SuperA** · 1 files · HTTP(S) 791 · Passed 1/12 · Published 0

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.29 | Sample passes | — |

**cs3306/IPTV-Sources** · 1 files · HTTP(S) — · Passed — · Published 2550

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2550 | 0.44 | Published | — |

**hujingguang/ChinaIPTV** · 1 files · HTTP(S) 57 · Passed 4/12 · Published 0

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 57 / 31 / 0 | 4/12 | 0 | 0.17 | Sample passes | — |

**ouomj/my-iptv** · 1 files · HTTP(S) — · Passed — · Published 276

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 276 | 0.37 | Published | — |

**xisohi/CHINA-IPTV** · 38 files · HTTP(S) 745 · Passed 8/60 · Published 0

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | 0/12 | 0 | 0.23 | No local passes | 01-01 03:37 |
| anhui/unicom.txt | 17 / 13 / 0 | 8/12 | 0 | 0.29 | Sample passes | — |
| beijing/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | 0/12 | 0 | 0.22 | No local passes | 01-01 03:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | 0.18 | Empty template | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | 0.21 | Empty template | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | 0/12 | 0 | 0.21 | No local passes | 01-01 03:37 |
| henan/telecom.txt | 253 / 0 / 0 | 0/12 | 0 | 0.25 | No local passes | 01-01 03:37 |
| henan/unicom.txt | 0 / — / 0 | — | 0 | 0.16 | Empty template | 01-07 21:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| neimenggu/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| ningxia/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| qinghai/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| shaanxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| shandong/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| shanghai/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| shanxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| shenzhen/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| tianjin/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| xinjiang/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| xizang/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| yunnan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| zhejiang/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |

</details>

New items are relative to the previous release. Sources may overlap.

Reserve **25** · Recovery **33** · Near duplicates **32**

<details><summary>Source contributions (legacy slots use per-repo maxima) · 7d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| Tarke4618/iptv | 9152 | 73248 |
| CCSH/IPTV | 8213 | 100975 |
| luochen1975/2026myvt2 | 3439 | 70357 |
| allvinhsw/iptv-live | 3265 | 54121 |
| dong20210702/tv-live-aggregator | 2904 | 40644 |
| jygldj/dxdszb | 2852 | 5305 |
| alvendarthy/tv-live | 2450 | 54647 |
| pq0000/iptv-auto | 2425 | 54354 |
| zhongyuan689/20260627iptv | 2377 | 4769 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| cheney-hub/tvbox-feed | 2333 | 53952 |
| aamm308/iptv-playlist | 2264 | 13875 |
| duckkota.github.io@07730ba2 | 1987 | 32179 |
| LiuQ780/m3utv | 1985 | 35295 |
| Zaman-Topu/Ip-tv-Collection | 1984 | 46072 |
| duckkota.github.io@087c1578 | 1954 | 32019 |
| iptv-org/iptv | 1936 | 33372 |
| iptv-org.github.io@64b7976c | 1934 | 33329 |
| iptv-org.github.io@8b4da8b5 | 1934 | 33329 |
| iptv-org.github.io@97a81732 | 1934 | 33329 |

</details>

<details><summary>Source contributions (legacy slots use per-repo maxima) · 30d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| Tarke4618/iptv | 9152 | 73248 |
| CCSH/IPTV | 8213 | 100975 |
| luochen1975/2026myvt2 | 3439 | 70357 |
| allvinhsw/iptv-live | 3265 | 54121 |
| dong20210702/tv-live-aggregator | 2904 | 40644 |
| jygldj/dxdszb | 2852 | 5305 |
| alvendarthy/tv-live | 2450 | 54647 |
| pq0000/iptv-auto | 2425 | 54354 |
| zhongyuan689/20260627iptv | 2377 | 4769 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| cheney-hub/tvbox-feed | 2333 | 53952 |
| aamm308/iptv-playlist | 2264 | 13875 |
| duckkota.github.io@07730ba2 | 1987 | 32179 |
| LiuQ780/m3utv | 1985 | 35295 |
| Zaman-Topu/Ip-tv-Collection | 1984 | 46072 |
| duckkota.github.io@087c1578 | 1954 | 32019 |
| iptv-org/iptv | 1936 | 33372 |
| iptv-org.github.io@64b7976c | 1934 | 33329 |
| iptv-org.github.io@8b4da8b5 | 1934 | 33329 |
| iptv-org.github.io@97a81732 | 1934 | 33329 |

</details>

Additional priority sample **45/60** · Segment pairs checked **88**

Short sample flags for review · audio_error 2 / audio_unseen 1 / corrupt 44 / decode_error 20 / no_video 14 / quiet 1 / segment_error 1 / static 12 / timeout 13

Recorded releases in 30 days · Domestic delivery **6.7% (3/45)** · On time (<60 s late) **75.6% (34/45)**

| Node | 7d | 30d | Quarantine |
|---|---:|---:|---:|
| Mainland China | 51.5% (9,284/18,020) | 33.2% (11,871/35,760) | 0 |
| Hong Kong | — | — | — |
| Outside mainland China | 64.1% (1,315,616/2,053,814) | 60.6% (1,866,715/3,078,221) | 122642 |

Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.

**Gcore CDN** · 102/151 eligible · 2026-12-31 23:53 UTC+8 · [JSON](docs/dashboard/delivery.json)

| Mirror | Passed | Preferred | Median | Max age | Max failure streak | Recovered |
|---|---|---|---|---|---|---|
| Gcore | 102/151 | 0 | 40 ms | 715 min | 59 | 2026-12-31 23:53 |
| GitHub Raw | 151/151 | 0 | 136 ms | — | 0 | — |
| Fastly | 82/151 | 0 | 31 ms | 715 min | 24 | 2026-12-31 23:53 |
| jsDelivr | 151/151 | 0 | 498 ms | 1 min | 0 | 2026-12-31 21:43 |
| Gcore SHA | 151/151 | 151 | 98 ms | 134 min | 0 | 2026-12-31 21:43 |
| Fastly SHA | 151/151 | 0 | 100 ms | 134 min | 0 | 2026-12-31 21:43 |

Mirrors return after two successful checks. SHA links are snapshots. Subscribe via Pages. · [30d JSON](docs/dashboard/mirror-history.json)

| Mirror | Matched | Eligible | Changed match | Confirming | Max releases behind | Request errors | 30d mean recovery |
|---|---|---|---|---|---|---|---|
| Gcore | 67.55% | 67.55% | 62.88% | 0 | 2 | http_403 × 2 | 4172.5 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 6716.7 s |
| Fastly | 54.3% | 54.3% | 47.73% | 0 | 2 | — | 2919.6 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | 497.0 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 443.0 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 365.7 s |

Minute / start (UTC+8) / merged / switches

- 0 / 2026-12-31 21:37 / — / 0
- 5 / 2026-12-31 21:42 / — / 2
- 15 / 2026-12-31 21:52 / — / 0
- 30 / 2026-12-31 22:07 / — / 0
- 60 / 2026-12-31 22:37 / — / 0
- — / 2026-12-31 23:52 / — / 0

Last seven releases · GitHub Raw 100.0% / jsDelivr 99.89% / Fastly 54.01% / Gcore 56.76% / Gcore SHA 100.0% / Fastly SHA 100.0%

30d recovery ranking (median seconds, samples) · Fastly SHA 355.5s (46) / Gcore SHA 364s (43) / jsDelivr 377.5s (42) / Fastly 1865s (761) / Gcore 1909s (712) / GitHub Raw 7543s (21)

#### Last seven releases (seconds, discovery overlaps collection)

| Release | Discovery | Collection | Dedup & queue | Probe | Package | Active | Wait | Push | New/min |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 21:37 | 29.32 | 170.63 | 17.13 | 902.09 | 20.36 | 1110.21 | 3412.25 | 18.055 | 313.94 |
| 2026-12-31 15:37 | 45.17 | 195.88 | 16.93 | 915.48 | 19.3 | 1147.59 | 4111.638 | 14.142 | 264.24 |
| 2026-12-31 09:37 | 52.56 | 137.3 | 13.42 | 783.02 | 12.72 | 946.45 | 4580.125 | 9.999 | 384.3 |
| 2026-12-31 03:37 | 53.61 | 146.48 | 13.79 | 723.6 | 13.71 | 897.58 | 4062.096 | 11.099 | 431.43 |
| 2026-12-30 21:37 | 50.19 | 159.04 | 18.86 | 870.81 | 16.4 | 1065.11 | 5038.948 | 9.685 | 331.69 |
| 2026-12-30 15:37 | 57.29 | 189.46 | 15.72 | 802.36 | 15.51 | 1023.05 | 4003.239 | 8.902 | 267.32 |
| 2026-12-30 09:37 | 48.61 | 152.24 | 16.22 | 808.36 | 13.55 | 990.37 | 5115.275 | 11.711 | 428.26 |

**Gcore SHA** · First match / core / all (s) · 20.39 / 150.21 / 391.5

**Fastly SHA** · First match / core / all (s) · 20.42 / 90.79 / 392.02

<details><summary>Top ten stale files (releases behind)</summary>

- Gcore · playlists/domestic.m3u · 2
- Gcore · playlists/cn.m3u · 2
- Fastly · playlists/provinces/chongqing.txt · 2
- Gcore · playlists/cn_lite.txt · 2
- Gcore · playlists/domestic.txt · 2
- Gcore · playlists/provinces/hainan.m3u · 2
- Gcore · playlists/provinces/xinjiang.m3u · 2

</details>

> ⚠️ Recovered mirrors rejoin the ranking after verification.

<details><summary>CDN · 48</summary>

- playlists/cn_lite.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/dualstack_best.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u)
- playlists/domestic.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u)
- playlists/domestic.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)
- playlists/domestic_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)
- epg_upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg_upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/best_one.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u)
- playlists/best_one.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt)
- playlists/best_three.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u)
- playlists/best_three.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt)
- playlists/cn.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn_ipv6.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_lite.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/epg_verified.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u)
- playlists/epg_verified.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt)
- playlists/global.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u)
- playlists/ko.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/low_bandwidth.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u)
- playlists/low_bandwidth.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt)
- playlists/low_latency.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u)
- playlists/low_latency.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt)
- playlists/multi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/multi_host.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u)
- playlists/multi_host.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt)
- playlists/new_verified.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/new_verified.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u)
- playlists/new_verified.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/new_verified.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt)
- playlists/overseas_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/anhui.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/chongqing.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/guangdong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hubei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/jiangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/qinghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/xinjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)
- playlists/tv_compatible.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u)
- playlists/tv_compatible.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt)
- playlists/ultra_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u)
- playlists/ultra_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt)
- playlists/verified_4k.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_4k.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u)
- playlists/verified_4k.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_4k.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt)
- playlists/verified_hd.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u)
- playlists/verified_hd.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt)

</details>

<details>
<summary>Collection details and mirrors</summary>

URL-unique: `248,958` · Scanned: `89,616` · Unqueued: `159,342`

Retained sources 359 · Collected 828,604 · Unique passing streams 48,152 · High bitrate 24,473 · Programmes 110,000 · Automatic / limit 329/500 · Contributed but not retained 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ Back to top](#top)

<a name="catalog"></a>

## ![Channels & regions](docs/dashboard/part-3-en.svg)

![Stream counts and language distribution](docs/dashboard/distribution-en.svg)

Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| China collection | 32,768 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| CCTV and CGTN | 2,692 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| Satellite and local TV | 5,885 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| Other Chinese TV | 24,191 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| Chinese HD and high bitrate | 14,496 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| Chinese IPv4 | 32,768 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| Chinese IPv6 candidates | 1,522 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| Chinese | 32,770 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| English | 1,732 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| Japanese | 246 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| Korean | 287 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| Other languages | 8,813 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 and dual-stack

Six IPv6 feeds publish together each cycle. Zero means an empty feed. The full list includes untested candidates. New picks must pass this release’s per-family media check. Dual-stack combines both sets. No IPv6 connectivity means untested.

⚠️ IPv6 untested for two or more releases

During outages verified feeds expire after 24 hours.

Chinese candidate channels / sources · 469 / 49 · Verified channels, all languages · —

**IPv4** · 202/252 (80.16%) · Last seven · 77.47% → 90.36% → 88.71% → 82.47% → 80.24% → 80.31% → 80.16%

**IPv6** · Untested · Last seven · — → — → — → — → — → — → —

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Chinese IPv6 picks · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 HD · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 satellite · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 local TV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| IPv6 non-Chinese · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| Dual-stack picks | 198 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### Quality and redundancy

Guide matches (before → after / main) · 5,135 → 6,424 / 43,848

Decoded / sampled · 32 / 48

Up to three distinct hosts per channel. Verified resolutions require decoding. Zero means no qualifying routes.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| One per channel | 24,434 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| Up to three hosts | 31,555 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| Long-term stable | 21,705 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| Low latency | 20,291 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| Verified HD | 7 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| Verified 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| TV compatibility | 16 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| Low bandwidth | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| EPG matched | 6,398 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| Multiple hosts | 11,840 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| Approved official hosts | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| New picks | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ Provincial playlists · 31 (M3U / TXT)</summary>

**North China**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**Northeast**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**East China**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**Central China**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**South China**　[广东 · Guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**Southwest**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**Northwest**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 Adult channels (18+)</summary>

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Adult channels (18+) | 970 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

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
