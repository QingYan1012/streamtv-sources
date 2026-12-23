<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>全球直播源与电子节目单 · 双节点检测 · 每日四次更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[七轮日志](#history)　·　[频道分类](#catalog)　·　[使用教程](#players)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-zh.svg"><img src="docs/dashboard/overview-zh.svg" alt="线路、频道、高码率线路与活跃上游"></picture>

**更新于**　2026-12-23 10:23 (UTC+8)　·　**19,203** 个频道　·　**33,270** 条线路

<a name="subscribe"></a>

## ![订阅与扫码](docs/dashboard/part-1-zh.svg)

**快速订阅 · M3U**　[客厅电视](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[手机与平板](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u)　/　[海外网络](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[跨区使用](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u)　/　[高清大屏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u)

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

手机按当前网络选国内或海外。出行时可先试双区通用，它只收录同轮两端都通过的地址。带宽充足时再选对应的高清包。

长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz)

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内网络优选 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| 海外网络优选 | 31,081 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| 双区通用 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| 电视盒子精选 | 1,300 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| 全部频道 | 33,270 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| 国内高清 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| 海外高清 | 19,651 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) |
| 海外稳定版 | 25,116 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*待发布 · 国内稳定版 🟡 / 双区稳定版 🟡*

<details>
<summary>扫码导入 M3U · 点图放大</summary>

<table>
<tr><td align="center"><a href="docs/qr/domestic.png"><img src="docs/qr/domestic.png" width="144" alt="domestic M3U"></a><br>国内网络优选 · Gcore</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>海外网络优选 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/global.png"><img src="docs/qr/global.png" width="144" alt="global M3U"></a><br>双区通用 · Gcore</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>电视盒子精选 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/live.png"><img src="docs/qr/live.png" width="144" alt="live M3U"></a><br>全部频道 · Gcore</td><td align="center"><a href="docs/qr/domestic_hq.png"><img src="docs/qr/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>国内高清 · Gcore</td></tr>
<tr><td align="center"><a href="docs/qr/overseas_hq.png"><img src="docs/qr/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外高清 · Gcore</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外稳定版 · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>完整地址与备用镜像</summary>

**国内网络优选** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt
```

**海外网络优选** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**双区通用** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt
```

**电视盒子精选** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt
```

**全部频道** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt
```

**国内高清** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt
```

**海外高清** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt
```

**海外稳定版** · [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt
```

</details>

[↑ 返回顶部](#top)

<a name="health"></a>

## ![节点与健康度](docs/dashboard/part-2-zh.svg)

![两地探测通过率](docs/dashboard/nodes-zh.svg)

| 指标 | 国内 | 海外 |
|---|---:|---:|
| 状态 | 🟡 沿用上轮 | 🟢 本轮已更新 |
| 检测时间 (UTC+8) | 2026-12-21 09:09 | 2026-12-23 10:20 |
| 通过 / 实测 | 2,587 / 17,740 | 39,779 / 68,098 |
| 探测通过率 | 14.58% | 58.41% |
| 检测覆盖 | 17.65% | 100.00% |
| 解码抽测 | 36 / 100 | 69 / 100 |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

![稳定频道、多主机备选与全量检测覆盖率](docs/dashboard/health-zh.svg)

前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。

### 近 7 天与 30 天 · 候选通过率（去重后） · 55.26%

![近 7 天与 30 天 · 候选通过率（去重后）](docs/dashboard/trends-zh.svg)

一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 最近七次正式发布

| 发布 (UTC+8) | 主表线路 | 新增 / 移除 | 候选通过率（去重后） |
|---|---:|---:|---:|
| 12-23 10:23 | 33,270 | +4,236 / −3,624 | 55.26% (-1.84 pp) |
| 12-23 04:11 | 32,658 | +3,572 / −3,917 | 57.10% (+0.54 pp) |
| 12-22 22:58 | 33,003 | +4,777 / −4,038 | 56.56% (+2.55 pp) |
| 12-22 16:25 | 32,264 | +3,656 / −4,751 | 54.01% (-2.98 pp) |
| 12-22 10:08 | 33,359 | +4,370 / −4,349 | 56.99% (+2.60 pp) |
| 12-22 03:41 | 33,338 | +4,286 / −3,802 | 54.39% (+16.91 pp) |
| 12-22 00:33 | 32,854 | +4,853 / −4,110 | 37.48% (-1.73 pp) |

按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。

### 订阅复测与稳定性

> ⚠️ 未观察到国内节点领取本轮候选，沿用可用历史订阅 · 上次检测 2026-12-21 09:09

主表海外复测 **97.0% (97/100)** · 原地址保留 **88.90%** · 发布延迟 **2773 s**

候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。

> ⚠️ 本轮发布晚于计划时间 · 46 min

近 30 天有记录的发布 · 国内有效回传 **18.2% (2/11)** · 准时发布（延迟 <60 秒） **18.2% (2/11)**

| 节点 | 7d | 30d | 隔离线路 |
|---|---:|---:|---:|
| 国内网络优选 | — | — | — |
| 海外网络优选 | 50.4% (348,762/692,606) | 50.4% (348,762/692,606) | 66057 |

稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。

**Gcore CDN** · 102/113 与发布文件一致 · 2026-12-23 10:45 UTC+8 · [JSON](docs/dashboard/delivery.json)

> ⚠️ 以下文件已切换到备用线路，恢复同步后自动切回。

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
<summary>采集统计与备用线路</summary>

URL去重：`222,762` 条 · 去重已测：`76,098` 条 · 未入测队列：`146,664` 条

活跃上游 319/327 · 采集 753,076 · 测活后去重 42,048 · 高码率 20,734 · 节目数 110,000

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 返回顶部](#top)

<a name="catalog"></a>

## ![频道与地区](docs/dashboard/part-3-zh.svg)

![主表线路分组与语言占比](docs/dashboard/distribution-zh.svg)

左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内频道汇总 | 26,054 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| 央视与 CGTN | 3,991 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| 卫视与地方台 | 3,830 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| 其他中文频道 | 18,233 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| 中文高清与高码率 | 13,701 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| 中文 IPv4 | 26,054 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| 中文 IPv6 | 1,741 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| 中文 | 26,056 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| 英语 | 1,250 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| 日语 | 209 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| 韩语 | 312 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| 其他语言 | 5,443 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

<details>
<summary>🗺️ 按省份订阅 · 31 (M3U / TXT)</summary>

**华北**　[北京](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**东北**　[辽宁](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**华东**　[上海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**华中**　[河南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**华南**　[广东](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人频道（18+）</summary>

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 成人频道（18+） | 5,013 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

</details>

[↑ 返回顶部](#top)
<!-- STATS_END -->

<a name="players"></a>

## ![播放器与节目单](docs/dashboard/part-4-zh.svg)

### 选播放器

**Windows / macOS**　用 [VLC](https://www.videolan.org/vlc/) 试播。打开网络串流，粘贴 M3U 地址。若只播放第一条，打开播放列表面板切换频道。

**Android TV**　安装 [Kodi](https://kodi.tv/download/android/)，启用 [IPTV Simple Client](https://kodi.wiki/view/Add-on:IPTV_Simple_Client)。用 M3U 网络地址配置频道，再把下方 XMLTV 地址填入节目单设置。

**iPhone / iPad**　用 [VLC](https://apps.apple.com/app/id650377962) 打开网络地址试播。日常看节目单时，选择支持 M3U 与 XMLTV 的客户端。

<details>
<summary>导入订阅与自动刷新</summary>

先在上方表格复制链接。想保留自动更新，请在播放器中添加网络订阅。下载到本地的文件只包含下载时的内容。

**电视和盒子**　在手机打开[在线门户](https://qingyan1012.github.io/streamtv-sources/)，选「电视盒子精选」。在电视端添加 M3U 网络列表，输入链接或用播放器支持的扫码功能导入。先试播一个频道，再开启定时刷新。

**手机和平板**　长按 M3U 复制链接，在 IPTV 播放器中新建列表，选择从 URL 导入。列表为空时，先换用同一行的 GitHub Raw 地址。

**电脑**　在支持 M3U 的播放器中打开网络串流，粘贴订阅地址。打开播放列表面板切换频道，同名频道通常代表不同线路。

</details>

### 🗓️ 电子节目单 · EPG

在播放器的节目单设置中粘贴下方 XMLTV 地址。使用 M3U 时，支持自动读取的播放器会从文件头加载节目单。

```text
https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [节目单来源](epg_upstream.txt)

[↑ 返回顶部](#top)

## ![同步与发布](docs/dashboard/part-5-zh.svg)

![UTC+8](docs/dashboard/timeline-zh.svg)

上图记录最近一轮的实际时间。下表为计划时间，缺失的记录显示为横线。

每天四轮，以下均为北京时间（UTC+8）。采集窗口提前 105 分钟开启。排队、网络异常或缓存可能推迟可见时间。

| 阶段 | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 开始采集 | 01:52 | 07:52 | 13:52 | 19:52 |
| 计划发布 | 03:37 | 09:37 | 15:37 | 21:37 |

### 双节点工作流程

```mermaid
flowchart TD
    A["采集并去重"] --> B["国内节点"]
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

从公开仓库、索引页和上游列表采集地址。两端独立检查媒体分片，按延迟和近期稳定性选择线路。国内节点缺席时，保留已有国内与双区订阅。首次没有结果时不显示对应链接。

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

**线路选择**　对同一频道，先比较延迟档位。最近两轮都通过、且近八轮至少四次通过的线路优先。优先保留不同主机的备选地址，降低单一主机中断的影响。

**高清条件**　非音频线路满足任一条件即可入选：码率至少 2.5 Mbps、垂直分辨率至少 1080 像素或帧率至少 50 fps。部分指标来自播放清单或估算，实际画质以播放为准。

<a name="setup"></a>

[↑ 返回顶部](#top)

## ![部署与支持](docs/dashboard/part-6-zh.svg)

[Windows 国内节点与 Linux 云服务器](docs/regional-node.md)　·　[Docker 自托管门户](docs/docker.md)

<details>
<summary>如何在本机查看门户？</summary>

```bash
git clone https://github.com/QingYan1012/streamtv-sources.git
cd streamtv-sources
docker compose up -d --build
```

打开 [本地门户](http://localhost:8080/)。容器提供构建时的文件快照。更新仓库后重新构建即可刷新。

</details>

<details>
<summary>黑屏、卡顿或订阅没有更新？</summary>

**黑屏或 403**　刷新订阅后试同频道的另一台主机。仅一条失败时请记录该线路所在分组和失败时间。

**持续缓冲**　先从高清包切换到普通列表。若同频道多条线路都卡顿，换用有线网络再测试。

**节目单为空**　检查 XMLTV 地址和播放器时区。若只缺部分频道，核对 M3U 的 tvg-id 是否能匹配节目单。

**IPv6 不通**　优先使用中文 IPv4 列表。确认设备、路由器及运营商均已提供 IPv6 后，再试 IPv6 专区。

**地区限制**　按实际网络选择国内或海外包。双区均通过也无法保证所有运营商可播，请使用所在地区获授权的来源。

**订阅过期或未更新**　核对发布时间及节点时间。确认添加的是网络订阅，清理播放器缓存，再试同一行 GitHub Raw 地址。

</details>

## 🤝 参与维护

[★ Star](https://github.com/QingYan1012/streamtv-sources)　·　[⑂ Fork](https://github.com/QingYan1012/streamtv-sources/fork)　·　[反馈问题](https://github.com/QingYan1012/streamtv-sources/issues/new)　·　[Pull requests](https://github.com/QingYan1012/streamtv-sources/pulls)

遇到失效或错台，请在 [Issues](https://github.com/QingYan1012/streamtv-sources/issues) 提供频道名、订阅分类、所在地区、运营商及测试时间。请勿公开含访问凭据的链接。提交规则或脚本改动前，请运行下方测试。

```bash
python -m unittest discover -s tests -v
```

---

> [!IMPORTANT]
> **免责声明与开源协议**：
> - 本仓库所有资料、订阅地址及频道内容均收集整理自互联网公开资源，仅供个人学习交流与测试研究使用，严禁用于任何商业用途。
> - 本项目不存储、不托管任何音视频流媒体文件；如有内容涉及侵权，请联系 **chuxinbengui@gmail.com**，核实后将第一时间删除。
> - 本仓库全部脚本与配置基于 **[MIT License](LICENSE)** 开源。

[↑ 返回顶部](#top)
