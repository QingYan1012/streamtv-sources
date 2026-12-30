<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>Live TV and programme guides · Regional checks · Four releases a day</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[Monitor & QR codes](https://qingyan1012.github.io/streamtv-sources/)　·　[Subscribe](#subscribe)　·　[Health](#health)　·　[Release log](#history)　·　[Directory](#catalog)　·　[Player guide](#players)　·　[Setup](#setup)　·　[History](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-en.svg"><img src="docs/dashboard/overview-en.svg" alt="Streams, channels, high bitrate and active sources"></picture>

**Updated**　2026-12-30 09:37 (UTC+8)　·　**26,145** channels　·　**49,084** streams

<a name="subscribe"></a>

## ![Subscriptions & QR codes](docs/dashboard/part-1-en.svg)

**Quick subscriptions · M3U**　[TV box](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[Mobile](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[Overseas](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[Travel](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[HD](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

Copy an M3U link into your player. Choose TXT for compatible TV boxes. Try GitHub Raw if the CDN is out of date.

On mobile, choose your current region. For travel, use the shared feed verified on both networks in one run. HD requires more bandwidth.

Use a fixed URL for automatic playlist updates. Shortcuts and QR codes follow per-file checks.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz)

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Mainland China 🟡 | 2,249 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) |
| Outside mainland China | 41,822 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) |
| Both regions 🟡 | 2,123 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) |
| TV box essentials | 1,306 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) |
| All channels | 49,084 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) |
| Mainland China · HD 🟡 | 1,075 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) |
| Overseas · HD | 22,708 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) |
| Overseas stable | 29,943 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) |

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

**Mainland China** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**Outside mainland China** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**Both regions** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**TV box essentials** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**All channels** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**Mainland China · HD** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**Overseas · HD** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**Overseas stable** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)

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
| Checked (UTC+8) | 2026-12-21 09:09 | — | 2026-12-30 08:07 |
| Passed / tested | 2,587 / 17,740 | — | 53,512 / 75,793 |
| Pass rate | 14.58% | — | 70.60% |
| Coverage | 17.65% | — | 100.00% |
| Decoded / sampled | 36 / 100 | — | 83 / 100 |
| Channels | 1169 | — | 25777 |
| Stable streams | 0 | — | 29943 |
| Also passed elsewhere | — | — | — |

Probes check media data. A decode sample passes when FFmpeg produces three frames. A dash means no data. Yellow marks retained results.

![Channel reliability and coverage](docs/dashboard/health-en.svg)

The first two gauges count channels with a stable route or alternate hosts. Overall coverage uses all unique URLs. Each node uses its assigned candidates.

### 7 and 30 days · Unique healthy streams per URL tested · 58.66%

![7 and 30 days · Unique healthy streams per URL tested](docs/dashboard/trends-en.svg)

Each point is one release. Unique healthy streams across all sections are divided by URLs tested. Blank periods have no records. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### Last seven releases

| Release (UTC+8) | Streams | Added / removed | Candidate yield |
|---|---:|---:|---:|
| 12-30 09:37 | 49,084 | +7,069 / −4,322 | 58.66% (+1.94 pp) |
| 12-30 03:37 | 46,337 | +7,175 / −4,817 | 56.72% (+3.48 pp) |
| 12-29 21:37 | 43,979 | +5,992 / −6,409 | 53.24% (-1.29 pp) |
| 12-29 15:37 | 44,396 | +5,592 / −9,351 | 54.53% (-9.10 pp) |
| 12-29 09:37 | 48,155 | +7,200 / −5,976 | 63.62% (+0.99 pp) |
| 12-29 03:37 | 46,931 | +6,310 / −5,763 | 62.64% (+4.16 pp) |
| 12-28 21:37 | 46,384 | +7,391 / −6,043 | 58.48% (-0.69 pp) |

URLs are compared exactly, including temporary parameters. pp means percentage points.

### Playback and reliability

> ⚠️ No domestic pickup observed. Previous feeds retained where available. · Last check 2026-12-21 09:09

Main feed overseas retest **96.0% (96/100)** · URL retention **90.67%** · Release delay **0 s**

Candidate yield includes separate feeds. It does not measure playback. Rolling rates use regular URL checks from current nodes.

#### Last seven preparations (seconds)

| UTC+8 | Collect | Filter | Probe | Package + regional checks | Total |
|---|---:|---:|---:|---:|---:|
| 2026-12-30 09:37 | 152.2 | 16.2 | 704.2 | 237.7 | 1110.4 |
| 2026-12-30 03:37 | 164.8 | 25.6 | 691.8 | 250.1 | 1132.3 |
| 2026-12-29 21:37 | 196.4 | 24.9 | 747.9 | 272.8 | 1241.9 |
| 2026-12-29 15:37 | 189.1 | 24.0 | 802.9 | 281.3 | 1297.3 |
| 2026-12-29 09:37 | 146.9 | 19.7 | 731.8 | 223.5 | 1121.9 |
| 2026-12-29 03:37 | 167.5 | 13.6 | 856.4 | 222.3 | 1259.8 |
| 2026-12-28 21:37 | 152.5 | 13.1 | 856.5 | 247.2 | 1269.3 |

Source tiers · S 119 / A 185 / B 24 / C 6 / D 3

#### Main playlist contributions

Feed checks (blocked / adult flags / new fingerprints / temporary holds) · 7162 / 33413 / 303 / 1551

New channels (first / second / three consecutive releases / interrupted) · 3061 / 2221 / 1492 / 635

| Source | Published | Exclusive | Fetch seconds | New routes | New channels | New channel-host pairs | Stable routes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 49084 | — | — | 7069 | 3061 | 7198 | 25986 |
| cs3306/IPTV-Sources | 2899 | 308 | 0.83 | 495 | 144 | 505 | 1877 |
| ouomj/my-iptv | 318 | 45 | 0.28 | 49 | 17 | 44 | 14 |
| 10000ge10000/iptv-api | 21 | 0 | 0.25 | 1 | 0 | 1 | 20 |
| hujingguang/ChinaIPTV | 0 | 0 | 0.15 | 0 | 0 | 0 | 0 |
| alantang1977/IPTV_SuperA | 0 | 0 | 0.3 | 0 | 0 | 0 | 0 |

New items are relative to the previous release. Sources may overlap.

Reserve **21** · Recovery **26** · Near duplicates **35**

<details><summary>Source contributions · 7d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 5925 | 37672 |
| CCSH/IPTV@abd09eab | 4832 | 58876 |
| jygldj/dxdszb@2c099366 | 2212 | 1664 |
| luochen1975/2026myvt2@18833056 | 2021 | 40137 |
| aamm308/iptv-playlist@80f1381b | 1600 | 5380 |
| hebijunge/tvbox-config@dd362d35 | 1349 | 6231 |
| allvinhsw/iptv-live@ab4de58a | 1336 | 28019 |
| CCSH/IPTV@98e5b433 | 1271 | 1102 |
| zhongyuan689/20260627iptv@fb8770fe | 1269 | 2333 |
| dong20210702/tv-live-aggregator@f5c9a578 | 1134 | 24312 |

</details>

<details><summary>Source contributions · 30d</summary>

| Source | Channel additions | Stable route appearances |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 5925 | 37672 |
| CCSH/IPTV@abd09eab | 4832 | 58876 |
| jygldj/dxdszb@2c099366 | 2212 | 1664 |
| luochen1975/2026myvt2@18833056 | 2021 | 40137 |
| aamm308/iptv-playlist@80f1381b | 1600 | 5380 |
| hebijunge/tvbox-config@dd362d35 | 1349 | 6231 |
| allvinhsw/iptv-live@ab4de58a | 1336 | 28019 |
| CCSH/IPTV@98e5b433 | 1271 | 1102 |
| zhongyuan689/20260627iptv@fb8770fe | 1269 | 2333 |
| dong20210702/tv-live-aggregator@f5c9a578 | 1134 | 24312 |

</details>

Additional priority sample **36/60** · Segment pairs checked **80**

Short sample flags for review · audio_error 2 / corrupt 50 / decode_error 19 / no_video 6 / segment_error 1 / static 21 / timeout 15

Recorded releases in 30 days · Domestic delivery **5.1% (2/39)** · On time (<60 s late) **71.8% (28/39)**

| Node | 7d | 30d | Quarantine |
|---|---:|---:|---:|
| Mainland China | — | — | — |
| Hong Kong | — | — | — |
| Outside mainland China | 62.6% (1,259,735/2,012,409) | 59.5% (1,568,718/2,636,917) | 112843 |

Stable feeds require a current pass, ≥3 tests in 7 days with ≥80% passes, and ≥70% in 30 days. Tracking starts at rollout.

Gcore CDN check pending. Use GitHub Raw.

<details>
<summary>Collection details and mirrors</summary>

URL-unique: `255,203` · Scanned: `91,793` · Unqueued: `163,410`

Active sources 326/330 · Collected 814,698 · Unique passing streams 53,842 · High bitrate 27,537 · Programmes 110,000

[M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) · [EPG](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [status.json](status.json)

</details>

[↑ Back to top](#top)

<a name="catalog"></a>

## ![Channels & regions](docs/dashboard/part-3-en.svg)

![Stream counts and language distribution](docs/dashboard/distribution-en.svg)

Left: streams by playlist group. Right: language breakdown. A channel can have multiple streams. International is a content group, not a probe location.

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| China collection | 37,644 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) |
| CCTV and CGTN | 3,555 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) |
| Satellite and local TV | 6,525 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) |
| Other Chinese TV | 27,564 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) |
| Chinese HD and high bitrate | 16,897 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) |
| Chinese IPv4 | 37,644 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) |
| Chinese IPv6 candidates | 1,759 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) |
| Chinese | 37,646 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) |
| English | 1,855 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) |
| Japanese | 316 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) |
| Korean | 308 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) |
| Other languages | 8,959 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) |

### IPv6 and dual-stack

Six IPv6 feeds publish together each cycle. Zero means an empty feed. The full list includes untested candidates. New picks must pass this release’s per-family media check. Dual-stack combines both sets. No IPv6 connectivity means untested.

⚠️ IPv6 untested for two or more releases

During outages verified feeds expire after 24 hours.

Chinese candidate channels / sources · 504 / 50 · Verified channels, all languages · —

**IPv4** · 196/253 (77.47%) · Last seven · 80.56% → 80.8% → 87.3% → 77.87% → 80.56% → 77.47%

**IPv6** · Untested · Last seven · — → — → — → — → — → —

| Playlist | Streams | Fixed URL | Recommended | Backup |
|---|---:|---|---|---|
| Chinese IPv6 picks · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) |
| IPv6 HD · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) |
| IPv6 satellite · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) |
| IPv6 local TV · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) |
| IPv6 non-Chinese · Untested | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) |
| Dual-stack picks | 188 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) |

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
| Adult channels (18+) | 998 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) |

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
