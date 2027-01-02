<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>Live TV and programme guides · Regional checks · Four releases a day</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[Monitor & QR codes](https://qingyan1012.github.io/streamtv-sources/)　·　[Subscribe](#subscribe)　·　[Health](#health)　·　[Release log](#history)　·　[Directory](#catalog)　·　[Player guide](#players)　·　[Setup](#setup)　·　[History](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-en.svg"><img src="docs/dashboard/overview-en.svg" alt="Streams, channels, high bitrate and active sources"></picture>

Active retained 382 · Retained 398 / 530 · Capacity used 75.09% · Added +3

**Updated**　2027-01-02 17:01 (UTC+8)　·　**27,049** channels　·　**46,413** streams

<a name="subscribe"></a>

## ![Subscriptions & QR codes](docs/dashboard/part-1-en.svg)

**Quick subscriptions · M3U**　[TV box](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u)　/　[Mobile](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u)　/　[Overseas](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u)　/　[Travel](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u)　/　[HD](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u)

Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.

On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.

Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Mainland China | 7,215 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| Outside mainland China | 39,089 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| Both regions | 6,644 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| TV box essentials | 1,304 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| All channels | 46,413 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| Mainland China · HD | 2,787 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| Overseas · HD | 21,659 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| Mainland stable | 2,204 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt) |
| Overseas stable | 30,826 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |
| Both regions stable | 1,972 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt) |

*Not yet available · Hong Kong / Hong Kong HD / Hong Kong stable / Hong Kong + overseas*

<details>
<summary>Scan an M3U code · Click to enlarge</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>Mainland China · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>Outside mainland China · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>Both regions · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>TV box essentials · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>All channels · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>Mainland China · HD · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>Overseas · HD · Pages</td><td align="center"><a href="docs/qr/smart/domestic_stable.png"><img src="docs/qr/smart/domestic_stable.png" width="144" alt="domestic_stable M3U"></a><br>Mainland stable · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>Overseas stable · Pages</td><td align="center"><a href="docs/qr/smart/global_stable.png"><img src="docs/qr/smart/global_stable.png" width="144" alt="global_stable M3U"></a><br>Both regions stable · Pages</td></tr>
</table>

</details>

<details>
<summary>Copyable URLs and mirrors</summary>

**Mainland China** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt
```

**Outside mainland China** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.txt
```

**Both regions** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.txt
```

**TV box essentials** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt
```

**All channels** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.txt
```

**Mainland China · HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt
```

**Overseas · HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.txt
```

**Mainland stable** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt
```

**Overseas stable** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt
```

**Both regions stable** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.txt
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
| Checked (UTC+8) | 2027-01-02 16:59 | — | 2027-01-02 16:48 |
| Passed / tested | 7,303 / 32,049 | — | 49,920 / 72,841 |
| Pass rate | 22.79% | — | 68.53% |
| Coverage | 44.00% | — | 100.00% |
| Decoded / sampled | 47 / 100 | — | 73 / 100 |
| Channels | 6701 | — | 24807 |
| Stable streams | 2204 | — | 30826 |
| Also passed elsewhere | 6721 | — | 6721 |

Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.

![Channel reliability and coverage](docs/dashboard/health-en.svg)

The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.

### 7 and 30 days · Unique healthy streams per URL tested · 57.84%

![7 and 30 days · Unique healthy streams per URL tested](docs/dashboard/trends-en.svg)

Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### Last seven releases

| Release (UTC+8) | Streams | Added / removed | Candidate yield |
|---|---:|---:|---:|
| 01-02 17:01 | 46,413 | +4,653 / −5,513 | 57.84% (-1.84 pp) |
| 01-02 09:37 | 47,273 | +6,374 / −5,378 | 59.68% (+0.52 pp) |
| 01-02 03:37 | 46,277 | +8,108 / −4,918 | 59.16% (+5.22 pp) |
| 01-01 21:37 | 43,087 | +6,495 / −7,649 | 53.93% (-1.09 pp) |
| 01-01 15:37 | 44,241 | +5,018 / −9,563 | 55.03% (-4.02 pp) |
| 01-01 10:24 | 48,786 | +6,448 / −5,083 | 59.04% (+1.09 pp) |
| 01-01 04:37 | 47,421 | +7,995 / −4,422 | 57.95% (+4.22 pp) |

URLs are compared exactly, including temporary parameters. pp means percentage points.

### Playback and reliability

Domestic coverage / peak and mean concurrency / age / exit · 44.09% / 48 · 28.92 / 0 min / cn

Pickup / return / adoption · ✓ / ✓ / ✓

Domestic failures · access_denied 393 / empty 32 / host_skip 6901 / http 502 / media 991 / network 14372 / segment 3 / timeout 1515 / decode 53

Main feed overseas retest **92.0% (92/100)** · URL retention **88.34%** · Release delay **5053 s**

Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.

> ⚠️ Published after the target time · 84 min

#### Last seven preparations (seconds)

| UTC+8 | Collect | Filter | Probe | Package + regional checks | Total |
|---|---:|---:|---:|---:|---:|
| 2027-01-02 17:01 | 195.6 | 27.8 | 753.2 | 754.3 | 1730.9 |
| 2027-01-02 09:37 | 155.6 | 21.0 | 708.4 | 256.6 | 1141.6 |
| 2027-01-02 03:37 | 206.5 | 28.2 | 652.4 | 251.4 | 1138.4 |
| 2027-01-01 21:37 | 229.4 | 27.5 | 840.9 | 1266.4 | 2364.2 |
| 2027-01-01 15:37 | 190.5 | 21.0 | 885.5 | 1255.3 | 2352.2 |
| 2027-01-01 10:24 | 191.0 | 29.0 | 687.6 | 931.4 | 1839.1 |
| 2027-01-01 04:37 | 201.3 | 27.2 | 773.9 | 700.8 | 1703.2 |

Source tiers · S 137 / A 212 / B 39 / C 1 / D 9

#### Main playlist contributions

Feed checks (blocked / adult flags / new fingerprints / temporary holds) · 8110 / 33806 / 489 / 1442

New channels (first / second / three consecutive releases / interrupted) · 1815 / 1746 / 3332 / 675

| Source | Published | Exclusive | New routes | New channels | New channel-host pairs | Stable routes |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 46413 | — | 4653 | 1815 | 4539 | 25448 |
| CCSH/IPTV | 12581 | 1694 | 1568 | 805 | 1493 | 7556 |
| Tarke4618/iptv | 9341 | 4934 | 642 | 351 | 831 | 7203 |
| luochen1975/2026myvt2 | 8794 | 4163 | 670 | 187 | 594 | 5191 |
| allvinhsw/iptv-live | 7875 | 984 | 845 | 549 | 797 | 5047 |
| gjx0753/live | 6108 | 266 | 464 | 76 | 424 | 3784 |
| pq0000/iptv-auto | 5201 | 3 | 427 | 230 | 346 | 3739 |
| alvendarthy/tv-live | 5016 | 161 | 354 | 150 | 282 | 3706 |
| qingtingjjjjjjj/iptv-API | 4417 | 231 | 313 | 4 | 302 | 2579 |
| cheney-hub/tvbox-feed | 4396 | 27 | 277 | 170 | 289 | 3358 |
| dong20210702/tv-live-aggregator | 4239 | 109 | 307 | 136 | 238 | 2845 |
| Zaman-Topu/Ip-tv-Collection | 4226 | 17 | 269 | 205 | 270 | 3177 |
| duckkota/iptv | 3956 | 0 | 257 | 160 | 277 | 2968 |
| aamm308/iptv-playlist | 3776 | 3350 | 386 | 63 | 373 | 1347 |
| LiuQ780/m3utv | 3501 | 1 | 199 | 137 | 176 | 2624 |
| iptv-org/iptv | 3232 | 0 | 165 | 129 | 165 | 2470 |
| dearbulut/iptv | 2943 | 0 | 143 | 110 | 152 | 2275 |
| cs3306/IPTV-Sources | 2673 | 40 | 96 | 59 | 88 | 2037 |
| guangzhongliou/iptv-list | 2004 | 43 | 566 | 107 | 539 | 461 |
| JE668/iptv-api | 1985 | 37 | 176 | 106 | 150 | 1455 |
| HQX8888/IPTV-cs | 1871 | 197 | 174 | 99 | 171 | 1208 |

Carried routes outside external rankings · 28833

Rechecked / republished / distinct routes · 7 / 0 / 0

<details><summary>Exclusive · Top 20</summary>

1. Tarke4618/iptv · 4934
2. luochen1975/2026myvt2 · 4163
3. aamm308/iptv-playlist · 3350
4. CCSH/IPTV · 1694
5. hebijunge/tvbox-config · 1259
6. zhongyuan689/20260627iptv · 1086
7. allvinhsw/iptv-live · 984
8. freetv.us.ci@0c2686a9 · 780
9. gclgg/iptv-api · 290
10. wangjiayun110-art/iptv-web · 273
11. gjx0753/live · 266
12. tzk426/iptv-api3 · 262
13. qaz1371041/iptv-api-1 · 256
14. xiaolong-nihao/IPTV-api · 252
15. qingtingjjjjjjj/iptv-API · 231
16. JE668/m3u-checker-max · 206
17. nexonic-technologies/nexonic-iptv · 204
18. LIUJEI/ZBTV · 198
19. HQX8888/IPTV-cs · 197
20. vinkerq/iptv-api · 176

</details>

<details><summary>New channels · Top 20</summary>

1. CCSH/IPTV · 805
2. allvinhsw/iptv-live · 549
3. Tarke4618/iptv · 351
4. pq0000/iptv-auto · 230
5. zhongyuan689/20260627iptv · 227
6. Zaman-Topu/Ip-tv-Collection · 205
7. luochen1975/2026myvt2 · 187
8. cheney-hub/tvbox-feed · 170
9. duckkota/iptv · 160
10. alvendarthy/tv-live · 150
11. LiuQ780/m3utv · 137
12. dong20210702/tv-live-aggregator · 136
13. iptv-org/iptv · 129
14. dearbulut/iptv · 110
15. guangzhongliou/iptv-list · 107
16. JE668/iptv-api · 106
17. HQX8888/IPTV-cs · 99
18. jygldj/dxdszb · 96
19. peterhchina/iptv · 81
20. Free-TV/IPTV · 76

</details>

<details><summary>Tracked files and watchlist</summary>

**10000ge10000/iptv-api** · 1 files · HTTP(S) — · Passed — · Published 16

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 16 | 0.13 | Published | — |

**alantang1977/IPTV_SuperA** · 1 files · HTTP(S) 791 · Passed 1/12 · Published 0

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.4 | Sample passes | — |

**cs3306/IPTV-Sources** · 1 files · HTTP(S) — · Passed — · Published 2673

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2673 | 0.48 | Published | — |

**hujingguang/ChinaIPTV** · 1 files · HTTP(S) 57 · Passed 4/12 · Published 0

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 57 / 29 / 0 | 4/12 | 0 | 0.29 | Sample passes | — |

**ouomj/my-iptv** · 1 files · HTTP(S) — · Passed — · Published 316

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 316 | 0.21 | Published | — |

**xisohi/CHINA-IPTV** · 65 files · HTTP(S) 2517 · Passed 0/72 · Published 9

| File | HTTP(S) / HTTPS / RTSP | Pass/sample | Published | Fetch seconds | State | Eligible UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | 0/12 | 0 | 0.16 | No local passes | 01-03 15:37 |
| anhui/telecom.txt | 108 / 6 / 0 | — | 0 | — | No local passes | 01-02 21:37 |
| beijing/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| beijing/mobile.txt | 180 / 0 / 0 | — | 0 | — | No local passes | 01-02 21:37 |
| beijing/telecom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-08 03:37 |
| beijing/unicom.txt | 0 / — / 178 | — | 0 | — | RTSP only | 01-08 03:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| chongqing/mobile.txt | 244 / 0 / 0 | — | 0 | — | No local passes | 01-03 09:37 |
| chongqing/telecom.txt | 0 / 0 / 224 | — | 0 | — | Under 10 candidates | 01-03 03:37 |
| chongqing/unicom.txt | 0 / 0 / 280 | — | 0 | — | Under 10 candidates | 01-02 15:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| fujian/mobile.txt | 242 / 0 / 6 | 0/12 | 0 | 0.18 | No local passes | 01-02 21:37 |
| fujian/unicom.txt | 0 / — / 66 | — | 0 | 0.19 | RTSP only | 01-09 15:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | — | 0 | — | No local passes | 01-03 09:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | 0/12 | 0 | 0.13 | No local passes | 01-03 15:37 |
| henan/telecom.txt | 253 / 0 / 0 | — | 0 | — | No local passes | 01-02 15:37 |
| henan/unicom.txt | 0 / 0 / 150 | — | 0 | — | Under 10 candidates | 01-03 03:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hubei/mobile.txt | 173 / 0 / 121 | — | 0 | — | No local passes | 01-02 21:37 |
| hubei/telecom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-08 09:37 |
| hubei/unicom.txt | 0 / — / 62 | — | 0 | — | RTSP only | 01-08 09:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| hunan/mobile.txt | 894 / 0 / 0 | — | 0 | — | No local passes | 01-03 09:37 |
| hunan/telecom.txt | 0 / 0 / 61 | — | 0 | — | Under 10 candidates | 01-02 15:37 |
| hunan/unicom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-08 09:37 |
| jiangsu/broadent.txt | 0 / 0 / 0 | — | 0 | — | Under 10 candidates | 01-02 21:37 |
| jiangsu/mobile.txt | 698 / 1 / 0 | 0/12 | 0 | 0.19 | No local passes | 01-03 15:37 |
| jiangsu/telecom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-08 21:37 |
| jiangsu/unicom.txt | 95 / 0 / 151 | — | 0 | — | No local passes | 01-03 09:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| jiangxi/mobile.txt | 648 / 0 / 0 | 0/12 | 0 | 0.15 | No local passes | 01-02 21:37 |
| jiangxi/telecom.txt | 0 / 0 / 192 | — | 0 | — | Under 10 candidates | 01-03 03:37 |
| jiangxi/unicom.txt | 0 / 0 / 202 | — | 0 | — | Under 10 candidates | 01-03 03:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| jilin/mobile.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-09 09:37 |
| jilin/telecom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-09 09:37 |
| jilin/unicom.txt | 0 / — / 0 | — | 0 | — | Empty template | 01-09 09:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | Missing | 01-07 21:37 |
| liaoning/mobile.txt | 546 / 0 / 0 | 0/12 | 0 | 0.2 | No local passes | 01-02 21:37 |
| liaoning/telecom.txt | 0 / 0 / 0 | — | 0 | 0.28 | Under 10 candidates | 01-03 15:37 |
| liaoning/unicom.txt | 0 / — / 150 | — | 0 | — | RTSP only | 01-09 09:37 |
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

Reserve **11** · Recovery **34** · Near duplicates **31**

<details><summary>Source contributions (legacy slots use per-repo maxima) · 7d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| CCSH/IPTV | 13354 | 152685 |
| Tarke4618/iptv | 12969 | 119819 |
| allvinhsw/iptv-live | 6204 | 88376 |
| luochen1975/2026myvt2 | 5337 | 104118 |
| dong20210702/tv-live-aggregator | 4664 | 59840 |
| pq0000/iptv-auto | 3900 | 80530 |
| zhongyuan689/20260627iptv | 3823 | 6506 |
| jygldj/dxdszb | 3804 | 10300 |
| alvendarthy/tv-live | 3697 | 80823 |
| cheney-hub/tvbox-feed | 3649 | 77839 |
| HQX8888/IPTV-cs | 3515 | 16862 |
| Zaman-Topu/Ip-tv-Collection | 3347 | 68173 |
| cs3306/IPTV-Sources | 3170 | 42517 |
| aamm308/iptv-playlist | 3131 | 23341 |
| LiuQ780/m3utv | 3042 | 53634 |
| iptv-org/iptv | 2937 | 50359 |
| hebijunge/tvbox-config | 2813 | 14797 |
| guangzhongliou/iptv-list | 2641 | 8185 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2133 | 84501 |

</details>

<details><summary>Source contributions (legacy slots use per-repo maxima) · 30d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| CCSH/IPTV | 13354 | 152685 |
| Tarke4618/iptv | 12969 | 119819 |
| allvinhsw/iptv-live | 6204 | 88376 |
| luochen1975/2026myvt2 | 5337 | 104118 |
| dong20210702/tv-live-aggregator | 4664 | 59840 |
| pq0000/iptv-auto | 3900 | 80530 |
| zhongyuan689/20260627iptv | 3823 | 6506 |
| jygldj/dxdszb | 3804 | 10300 |
| alvendarthy/tv-live | 3697 | 80823 |
| cheney-hub/tvbox-feed | 3649 | 77839 |
| HQX8888/IPTV-cs | 3515 | 16862 |
| Zaman-Topu/Ip-tv-Collection | 3347 | 68173 |
| cs3306/IPTV-Sources | 3170 | 42517 |
| aamm308/iptv-playlist | 3131 | 23341 |
| LiuQ780/m3utv | 3042 | 53634 |
| iptv-org/iptv | 2937 | 50359 |
| hebijunge/tvbox-config | 2813 | 14797 |
| guangzhongliou/iptv-list | 2641 | 8185 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2133 | 84501 |

</details>

Additional priority sample **34/60** · Segment pairs checked **81**

Short sample flags for review · audio_unseen 2 / corrupt 44 / decode_error 23 / no_video 13 / static 12 / timeout 13 / unavailable 4

Recorded releases in 30 days · Domestic delivery **13.5% (7/52)** · On time (<60 s late) **73.1% (38/52)**

| Node | 7d | 30d | Quarantine |
|---|---:|---:|---:|
| Mainland China | 41.0% (58,164/141,782) | 38.1% (60,751/159,522) | 6181 |
| Hong Kong | — | — | — |
| Outside mainland China | 65.8% (1,341,557/2,039,478) | 61.8% (2,218,896/3,590,895) | 131767 |

Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.

**Gcore CDN** · 67/151 eligible · 2027-01-02 19:22 UTC+8 · [JSON](docs/dashboard/delivery.json)

| Mirror | Passed | Preferred | Median | Max age | Max failure streak | Recovered |
|---|---|---|---|---|---|---|
| Gcore | 67/151 | 0 | 78 ms | 704 min | 99 | 2027-01-02 17:07 |
| GitHub Raw | 151/151 | 0 | 145 ms | — | 0 | — |
| Fastly | 38/151 | 0 | 137 ms | 584 min | 23 | 2027-01-02 19:22 |
| jsDelivr | 151/151 | 0 | 494 ms | 1 min | 0 | 2027-01-02 17:07 |
| Gcore SHA | 151/151 | 151 | 75 ms | 139 min | 0 | 2027-01-02 17:07 |
| Fastly SHA | 151/151 | 0 | 259 ms | 139 min | 0 | 2027-01-02 17:07 |

Mirrors return after two successful checks. SHA links are snapshots. Subscribe via Pages. · [30d JSON](docs/dashboard/mirror-history.json)

| Mirror | Matched | Eligible | Changed match | Confirming | Max releases behind | Request errors | 30d mean recovery |
|---|---|---|---|---|---|---|---|
| Gcore | 44.37% | 44.37% | 36.36% | 0 | 3 | — | 3329.8 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 3626.1 s |
| Fastly | 25.17% | 25.17% | 14.39% | 0 | 2 | — | 2879.2 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | 501.1 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 396.7 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 341.7 s |

Minute / start (UTC+8) / merged / switches

- 0 / 2027-01-02 17:01 / — / 0
- 5 / 2027-01-02 17:06 / — / 3
- 15 / 2027-01-02 17:17 / — / 0
- 30 / 2027-01-02 17:32 / — / 0
- 60 / 2027-01-02 18:01 / — / 0
- — / 2027-01-02 19:21 / — / 0

Last seven releases · GitHub Raw 100.0% / jsDelivr 99.43% / Fastly 49.39% / Gcore 44.94% / Gcore SHA 100.0% / Fastly SHA 100.0%

30d recovery ranking (median seconds, samples) · Fastly SHA 354s (71) / Gcore SHA 361s (61) / jsDelivr 373s (79) / GitHub Raw 383s (41) / Gcore 985s (1059) / Fastly 1817s (1156)

#### Last seven releases (seconds, discovery overlaps collection)

| Release | Discovery | Collection | Dedup & queue | Probe | Package | Active | Wait | Push | New/min |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 17:01 | 57.35 | 195.59 | 27.84 | 858.88 | 35.74 | 1118.05 | 0.032 | 18.754 | 249.7 |
| 2027-01-02 09:37 | 61.94 | 155.63 | 20.98 | 810.18 | 26.78 | 1013.57 | 3303.479 | 14.989 | 377.32 |
| 2027-01-02 03:37 | 62.62 | 206.5 | 28.2 | 756.27 | 35.29 | 1026.27 | 5014.717 | 15.179 | 474.03 |
| 2027-01-01 21:37 | 71.83 | 229.4 | 27.51 | 980.9 | 33.66 | 1271.47 | 1017.686 | 15.897 | 306.5 |
| 2027-01-01 15:37 | 51.8 | 190.46 | 20.98 | 992.59 | 25.78 | 1229.81 | 789.73 | 16.047 | 244.82 |
| 2027-01-01 10:24 | 63.96 | 191.02 | 29.02 | 790.09 | 36.6 | 1046.73 | 0.021 | 15.796 | 369.61 |
| 2027-01-01 04:37 | 51.99 | 201.26 | 27.22 | 884.32 | 33.92 | 1146.72 | 0.024 | 16.688 | 418.32 |

**Gcore SHA** · First match / core / all (s) · 21.07 / 150.96 / 392.39

**Fastly SHA** · First match / core / all (s) · 21.12 / 91.27 / 392.37

<details><summary>Top ten stale files (releases behind)</summary>

- Gcore · playlists/domestic.m3u · 3
- Gcore · playlists/cn_lite.m3u · 2
- Gcore · playlists/cn_ipv4.m3u · 2
- Gcore · playlists/cn_third.m3u · 2
- Gcore · playlists/en.m3u · 2
- Gcore · playlists/multi.m3u · 2
- Gcore · playlists/provinces/beijing.m3u · 2
- Fastly · playlists/best_three.m3u · 2
- Fastly · playlists/cn_ipv4.txt · 2
- Fastly · playlists/cn_lite.m3u · 2

</details>

> ⚠️ Recovered mirrors rejoin the ranking after verification.

<details><summary>CDN · 83</summary>

- status.json · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/status.json) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/status.json) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/status.json) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/status.json)
- live.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)
- epg.xml.gz · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/dualstack_best.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u)
- playlists/domestic.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u)
- playlists/domestic.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)
- playlists/domestic_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u)
- playlists/domestic_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)
- playlists/domestic_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.m3u)
- playlists/domestic_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.txt)
- epg_upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg_upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/best_one.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u)
- playlists/best_one.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt)
- playlists/best_three.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u)
- playlists/best_three.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt)
- playlists/cn.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt)
- playlists/cn_cctv.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u)
- playlists/cn_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_ipv6.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt)
- playlists/cn_lite.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/dualstack_best.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt)
- playlists/en.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/epg_verified.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u)
- playlists/epg_verified.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt)
- playlists/global.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u)
- playlists/global_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.m3u)
- playlists/ko.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/low_bandwidth.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u)
- playlists/low_bandwidth.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt)
- playlists/low_latency.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u)
- playlists/low_latency.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt)
- playlists/multi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/multi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/multi_host.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u)
- playlists/multi_host.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt)
- playlists/overseas_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/anhui.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/beijing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/chongqing.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/gansu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)
- playlists/provinces/gansu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.txt)
- playlists/provinces/guangdong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangdong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)
- playlists/provinces/guizhou.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hebei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/henan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.txt)
- playlists/provinces/hubei.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)
- playlists/provinces/hubei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/hunan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)
- playlists/provinces/jiangsu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jilin.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/ningxia.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)
- playlists/provinces/qinghai.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.txt)
- playlists/provinces/shandong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)
- playlists/provinces/shandong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/tianjin.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/xinjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)
- playlists/tv_compatible.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u)
- playlists/tv_compatible.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt)
- playlists/ultra_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u)
- playlists/ultra_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt)
- playlists/verified_hd.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u)
- playlists/verified_hd.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt)

</details>

<details>
<summary>Collection details and mirrors</summary>

URL-unique: `253,090` · Scanned: `88,841` · Unqueued: `164,249`

Retained sources 398 · Collected 836,169 · Unique passing streams 51,384 · High bitrate 26,078 · Programmes 110,000 · Automatic / limit 368/500 · Contributed but not retained 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ Back to top](#top)

<a name="catalog"></a>

## ![Channels & regions](docs/dashboard/part-3-en.svg)

![Stream counts and language distribution](docs/dashboard/distribution-en.svg)

Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| China collection | 34,524 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| CCTV and CGTN | 2,587 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| Satellite and local TV | 6,058 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| Other Chinese TV | 25,879 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| Chinese HD and high bitrate | 15,638 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| Chinese IPv4 | 34,524 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| Chinese IPv6 candidates | 1,521 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| Chinese | 34,526 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| English | 1,666 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| Japanese | 258 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| Korean | 299 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| Other languages | 9,664 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 and dual-stack

Six IPv6 feeds publish together each cycle. Zero means an empty feed. The full list includes untested candidates. New picks must pass this release’s per-family media check. Dual-stack combines both sets. No IPv6 connectivity means untested.

⚠️ IPv6 untested for two or more releases

During outages verified feeds expire after 24 hours.

Chinese candidate channels / sources · 470 / 50 · Verified channels, all languages · —

**IPv4** · 208/247 (84.21%) · Last seven · 77.73% → 89.33% → 84.58% → 81.53% → 86.9% → 79.6% → 84.21%

**IPv6** · Untested · Last seven · — → — → — → — → — → — → —

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Chinese IPv6 picks · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 HD · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 satellite · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 local TV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| IPv6 non-Chinese · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| Dual-stack picks | 205 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### Quality and redundancy

Guide matches (before → after / main) · 5,254 → 6,214 / 46,413

Decoded / sampled · 35 / 48

Up to three distinct hosts per channel. Verified resolutions require decoding. Zero means no qualifying routes.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| One per channel | 26,280 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| Up to three hosts | 33,499 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| Long-term stable | 21,157 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| Low latency | 21,140 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| Verified HD | 4 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| Verified 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| TV compatibility | 17 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| Low bandwidth | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| EPG matched | 6,176 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| Multiple hosts | 12,089 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| Approved official hosts | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| New picks | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ Provincial playlists · 31 (M3U / TXT)</summary>

**North China**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**Northeast**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**East China**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**Central China**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**South China**　[广东 · Guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**Southwest**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**Northwest**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 Adult channels (18+)</summary>

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Adult channels (18+) | 1,027 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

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
