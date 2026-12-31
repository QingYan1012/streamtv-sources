<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>全球直播源与电子节目单 · 多节点检测 · 每日四次更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[七轮日志](#history)　·　[频道分类](#catalog)　·　[质量与容灾](docs/channel-quality.md)　·　[使用教程](#players)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-zh.svg"><img src="docs/dashboard/overview-zh.svg" alt="线路、频道、高码率线路与活跃上游"></picture>

已收录且活跃 346 · 已收录 359 / 530 · 容量利用率 67.74% · 本轮新增 +17

**更新于**　2026-12-31 21:37 (UTC+8)　·　**24,766** 个频道　·　**43,848** 条线路

<a name="subscribe"></a>

## ![订阅与扫码](docs/dashboard/part-1-zh.svg)

**快速订阅 · M3U**　[客厅电视](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u)　/　[手机与平板](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u)　/　[海外网络](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u)　/　[跨区使用](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u)　/　[高清大屏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u)

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

按使用地选内地、香港或海外。双区通用取内地与海外交集，香港与海外通用单独统计。带宽充足时再选对应的高清包。

长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内网络优选 | 8,316 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| 海外网络优选 | 37,087 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| 双区通用 | 7,696 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| 电视盒子精选 | 1,297 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 全部频道 | 43,848 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| 国内高清 | 3,933 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| 海外高清 | 20,139 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| 海外稳定版 | 28,621 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |

*待发布 · 国内稳定版 / 双区稳定版 / 香港优选 / 香港高清 / 香港稳定版 / 香港与海外通用*

<details>
<summary>扫码导入 M3U · 点图放大</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>国内网络优选 · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>海外网络优选 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>双区通用 · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>电视盒子精选 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>全部频道 · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>国内高清 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外高清 · Pages</td><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外稳定版 · Pages</td></tr>
</table>

</details>

<details>
<summary>完整地址与备用镜像</summary>

**国内网络优选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic.txt
```

**海外网络优选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas.txt
```

**双区通用** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/global.txt
```

**电视盒子精选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_lite.txt
```

**全部频道** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/live.txt
```

**国内高清** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/domestic_hq.txt
```

**海外高清** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_hq.txt
```

**海外稳定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_stable.txt
```

</details>

[↑ 返回顶部](#top)

<a name="health"></a>

## ![节点与健康度](docs/dashboard/part-2-zh.svg)

![各区域探测通过率](docs/dashboard/nodes-zh.svg)

[香港节点部署与验收](docs/hongkong-node.md)

| 指标 | 国内 | 香港 | 海外 |
|---|---:|---:|---:|
| 状态 | 🟢 本轮已更新 | 未启用 | 🟢 本轮已更新 |
| 检测时间 (UTC+8) | 2026-12-31 20:38 | — | 2026-12-31 20:26 |
| 通过 / 实测 | 9,284 / 18,020 | — | 47,126 / 73,616 |
| 探测通过率 | 51.52% | — | 64.02% |
| 检测覆盖 | 24.48% | — | 100.00% |
| 解码抽测 | 44 / 100 | — | 67 / 100 |
| 优选频道 | 5925 | — | 24058 |
| 稳定线路 | 0 | — | 28621 |
| 另一区也通过 | 8534 | — | 8534 |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

![稳定频道、多主机备选与全量检测覆盖率](docs/dashboard/health-zh.svg)

前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。

### 近 7 天与 30 天 · 候选通过率（去重后） · 53.73%

![近 7 天与 30 天 · 候选通过率（去重后）](docs/dashboard/trends-zh.svg)

一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 最近七次正式发布

| 发布 (UTC+8) | 主表线路 | 新增 / 移除 | 候选通过率（去重后） |
|---|---:|---:|---:|
| 12-31 21:37 | 43,848 | +5,809 / −7,939 | 53.73% (-3.83 pp) |
| 12-31 15:37 | 45,978 | +5,054 / −6,239 | 57.56% (-1.01 pp) |
| 12-31 09:37 | 47,163 | +6,062 / −4,948 | 58.57% (+1.40 pp) |
| 12-31 03:37 | 46,049 | +6,454 / −4,934 | 57.18% (+2.96 pp) |
| 12-30 21:37 | 44,529 | +5,888 / −7,229 | 54.22% (-1.06 pp) |
| 12-30 15:37 | 45,870 | +4,558 / −7,772 | 55.28% (-3.38 pp) |
| 12-30 09:37 | 49,084 | +7,069 / −4,322 | 58.66% (+1.94 pp) |

按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。

### 订阅复测与稳定性

主表海外复测 **97.0% (97/100)** · 原地址保留 **82.73%** · 发布延迟 **0 s**

候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。

#### 最近七轮准备耗时（秒）

| UTC+8 | 采集 | 排队筛选 | 检测 | 打包及区域复核 | 合计 |
|---|---:|---:|---:|---:|---:|
| 2026-12-31 21:37 | 170.6 | 17.1 | 782.6 | 789.0 | 1759.3 |
| 2026-12-31 15:37 | 195.9 | 16.9 | 801.8 | 254.9 | 1269.5 |
| 2026-12-31 09:37 | 137.3 | 13.4 | 704.3 | 210.6 | 1065.6 |
| 2026-12-31 03:37 | 146.5 | 13.8 | 615.9 | 243.1 | 1019.3 |
| 2026-12-30 21:37 | 159.0 | 18.9 | 770.1 | 244.1 | 1192.0 |
| 2026-12-30 15:37 | 189.5 | 15.7 | 706.9 | 231.2 | 1143.3 |
| 2026-12-30 09:37 | 152.2 | 16.2 | 704.2 | 237.7 | 1110.4 |

上游分级 · S 124 / A 191 / B 35 / C 1 / D 9

#### 本轮主表贡献

逐源过滤（异常 / 成人标记 / 新增指纹 / 暂时隔离） · 7862 / 33673 / 268 / 1443

新增频道三轮跟踪（首轮 / 次轮 / 连续三轮入选 / 中断） · 2413 / 1304 / 994 / 493

| 来源 | 入选线路 | 独立贡献 | 新增线路 | 新增频道 | 新增频道与主机组合 | 稳定线路 |
|---|---:|---:|---:|---:|---:|---:|
| 全表去重 | 43848 | — | 5809 | 2413 | 5534 | 25474 |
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

<details><summary>独立贡献 · Top 20</summary>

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

<details><summary>新增频道 · Top 20</summary>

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

<details><summary>重点来源与观察池 · 文件明细</summary>

**10000ge10000/iptv-api** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 16

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 16 | 0.36 | 已入选 | — |

**alantang1977/IPTV_SuperA** · 1 文件 · HTTP(S) 791 · 通过 1/12 · 入选线路 0

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.29 | 抽检有通过 | — |

**cs3306/IPTV-Sources** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 2550

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2550 | 0.44 | 已入选 | — |

**hujingguang/ChinaIPTV** · 1 文件 · HTTP(S) 57 · 通过 4/12 · 入选线路 0

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 57 / 31 / 0 | 4/12 | 0 | 0.17 | 抽检有通过 | — |

**ouomj/my-iptv** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 276

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 276 | 0.37 | 已入选 | — |

**xisohi/CHINA-IPTV** · 38 文件 · HTTP(S) 745 · 通过 8/60 · 入选线路 0

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | 0/12 | 0 | 0.23 | 本节点零通过 | 01-01 03:37 |
| anhui/unicom.txt | 17 / 13 / 0 | 8/12 | 0 | 0.29 | 抽检有通过 | — |
| beijing/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | 0/12 | 0 | 0.22 | 本节点零通过 | 01-01 03:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | 0.18 | 空模板 | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | 0.21 | 空模板 | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | 0/12 | 0 | 0.21 | 本节点零通过 | 01-01 03:37 |
| henan/telecom.txt | 253 / 0 / 0 | 0/12 | 0 | 0.25 | 本节点零通过 | 01-01 03:37 |
| henan/unicom.txt | 0 / — / 0 | — | 0 | 0.16 | 空模板 | 01-07 21:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| neimenggu/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| ningxia/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| qinghai/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| shaanxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| shandong/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| shanghai/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| shanxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| shenzhen/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| tianjin/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| xinjiang/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| xizang/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| yunnan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| zhejiang/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |

</details>

新增指标与上轮主表比较。多个来源可贡献同一线路，分项不可相加。

优质储备 **25** · 等待恢复 **33** · 高度重复 **32**

<details><summary>来源贡献排行（旧轮次按同仓文件最大值保守估算） · 7d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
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

<details><summary>来源贡献排行（旧轮次按同仓文件最大值保守估算） · 30d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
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

重点频道加测 **45/60** · 连续分片抽检 **88**

短样本疑似异常，供复查 · audio_error 2 / audio_unseen 1 / corrupt 44 / decode_error 20 / no_video 14 / quiet 1 / segment_error 1 / static 12 / timeout 13

近 30 天有记录的发布 · 国内有效回传 **6.7% (3/45)** · 准时发布（延迟 <60 秒） **75.6% (34/45)**

| 节点 | 7d | 30d | 隔离线路 |
|---|---:|---:|---:|
| 国内网络优选 | 51.5% (9,284/18,020) | 33.2% (11,871/35,760) | 0 |
| 香港优选 | — | — | — |
| 海外网络优选 | 64.1% (1,315,616/2,053,814) | 60.6% (1,866,715/3,078,221) | 122642 |

稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。

**Gcore CDN** · 102/151 可推荐 · 2026-12-31 23:53 UTC+8 · [JSON](docs/dashboard/delivery.json)

| 镜像 | 通过 | 首选 | 耗时中位数 | 最大缓存年龄 | 最长连续失败 | 最近恢复 |
|---|---|---|---|---|---|---|
| Gcore | 102/151 | 0 | 40 ms | 715 min | 59 | 2026-12-31 23:53 |
| GitHub Raw | 151/151 | 0 | 136 ms | — | 0 | — |
| Fastly | 82/151 | 0 | 31 ms | 715 min | 24 | 2026-12-31 23:53 |
| jsDelivr | 151/151 | 0 | 498 ms | 1 min | 0 | 2026-12-31 21:43 |
| Gcore SHA | 151/151 | 151 | 98 ms | 134 min | 0 | 2026-12-31 21:43 |
| Fastly SHA | 151/151 | 0 | 100 ms | 134 min | 0 | 2026-12-31 21:43 |

连续两次校验通过后恢复推荐。SHA 为当轮快照，长期订阅请使用固定入口。 · [30d JSON](docs/dashboard/mirror-history.json)

| 镜像 | 内容匹配 | 可推荐 | 变更匹配 | 待确认 | 最大落后轮数 | 请求错误 | 30 天平均恢复 |
|---|---|---|---|---|---|---|---|
| Gcore | 67.55% | 67.55% | 62.88% | 0 | 2 | http_403 × 2 | 4172.5 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 6716.7 s |
| Fastly | 54.3% | 54.3% | 47.73% | 0 | 2 | — | 2919.6 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | 497.0 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 443.0 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 365.7 s |

复查分钟 / 实际开始（UTC+8） / 合并节点 / 切换文件数

- 0 / 2026-12-31 21:37 / — / 0
- 5 / 2026-12-31 21:42 / — / 2
- 15 / 2026-12-31 21:52 / — / 0
- 30 / 2026-12-31 22:07 / — / 0
- 60 / 2026-12-31 22:37 / — / 0
- — / 2026-12-31 23:52 / — / 0

近七轮同步率 · GitHub Raw 100.0% / jsDelivr 99.89% / Fastly 54.01% / Gcore 56.76% / Gcore SHA 100.0% / Fastly SHA 100.0%

30 天恢复耗时排行（中位秒数，样本量） · Fastly SHA 355.5s (46) / Gcore SHA 364s (43) / jsDelivr 377.5s (42) / Fastly 1865s (761) / Gcore 1909s (712) / GitHub Raw 7543s (21)

#### 最近七轮耗时（秒，寻源与采集重叠）

| 发布 | 寻源 | 采集 | 去重排队 | 检测 | 打包 | 准备合计 | 等待 | 推送 | 新增线路/分钟 |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 21:37 | 29.32 | 170.63 | 17.13 | 902.09 | 20.36 | 1110.21 | 3412.25 | 18.055 | 313.94 |
| 2026-12-31 15:37 | 45.17 | 195.88 | 16.93 | 915.48 | 19.3 | 1147.59 | 4111.638 | 14.142 | 264.24 |
| 2026-12-31 09:37 | 52.56 | 137.3 | 13.42 | 783.02 | 12.72 | 946.45 | 4580.125 | 9.999 | 384.3 |
| 2026-12-31 03:37 | 53.61 | 146.48 | 13.79 | 723.6 | 13.71 | 897.58 | 4062.096 | 11.099 | 431.43 |
| 2026-12-30 21:37 | 50.19 | 159.04 | 18.86 | 870.81 | 16.4 | 1065.11 | 5038.948 | 9.685 | 331.69 |
| 2026-12-30 15:37 | 57.29 | 189.46 | 15.72 | 802.36 | 15.51 | 1023.05 | 4003.239 | 8.902 | 267.32 |
| 2026-12-30 09:37 | 48.61 | 152.24 | 16.22 | 808.36 | 13.55 | 990.37 | 5115.275 | 11.711 | 428.26 |

**Gcore SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 20.39 / 150.21 / 391.5

**Fastly SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 20.42 / 90.79 / 392.02

<details><summary>缓存滞留前十（落后轮数）</summary>

- Gcore · playlists/domestic.m3u · 2
- Gcore · playlists/cn.m3u · 2
- Fastly · playlists/provinces/chongqing.txt · 2
- Gcore · playlists/cn_lite.txt · 2
- Gcore · playlists/domestic.txt · 2
- Gcore · playlists/provinces/hainan.m3u · 2
- Gcore · playlists/provinces/xinjiang.m3u · 2

</details>

> ⚠️ 以下文件使用已验证备用线路，恢复后重新参与排序。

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
<summary>采集统计与备用线路</summary>

URL去重：`248,958` 条 · 去重已测：`89,616` 条 · 未入测队列：`159,342` 条

已收录上游 359 · 采集 828,604 · 测活后去重 48,152 · 高码率 24,473 · 节目数 110,000 · 自动收录 / 上限 329/500 · 有贡献但未留存 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 返回顶部](#top)

<a name="catalog"></a>

## ![频道与地区](docs/dashboard/part-3-zh.svg)

![主表线路分组与语言占比](docs/dashboard/distribution-zh.svg)

左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内频道汇总 | 32,768 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| 央视与 CGTN | 2,692 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 卫视与地方台 | 5,885 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| 其他中文频道 | 24,191 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 中文高清与高码率 | 14,496 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 中文 IPv4 | 32,768 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 中文 IPv6 全量候选 | 1,522 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 中文 | 32,770 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 英语 | 1,732 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 日语 | 246 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 韩语 | 287 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| 其他语言 | 8,813 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 专区与双栈优选

六类 IPv6 订阅每轮同步发布，0 条表示本轮为空。全量表含未验证候选。新入选线路须通过本轮对应协议的媒体检测，双栈表合并两组结果。无 IPv6 出口时显示未检测。

⚠️ IPv6 连续至少两轮未检测

出口不可用时可沿用上次验证结果，满 24 小时停用。

中文候选频道 / 来源 · 469 / 49 · 全语种实测通过频道 · —

**IPv4** · 202/252 (80.16%) · 近七轮 · 77.47% → 90.36% → 88.71% → 82.47% → 80.24% → 80.31% → 80.16%

**IPv6** · 未检测 · 近七轮 · — → — → — → — → — → — → —

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 中文 IPv6 优选 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 高清 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 央视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 卫视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方台 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| 海外 IPv6（非中文） · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| 双栈优选 | 198 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### 频道质量与多线路容灾

节目单匹配（修复前 → 修复后 / 主表） · 5,135 → 6,424 / 43,848

深度解码通过 / 抽样 · 32 / 48

一台三源最多保留三个不同主机。实测画质仅采用解码样本，0 条表示本轮没有符合条件的线路。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 一台一源 | 24,434 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| 一台三源 | 31,555 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| 极致稳定 | 21,705 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| 低延迟 | 20,291 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| 实测高清 | 7 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| 实测 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| 电视兼容 | 16 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| 低带宽 | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| 节目单匹配 | 6,398 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| 多主机容灾 | 11,840 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| 官方域名直连 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| 新增优选 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ 按省份订阅 · 31 (M3U / TXT)</summary>

**华北**　[北京](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**东北**　[辽宁](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**华东**　[上海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**华中**　[河南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**华南**　[广东](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人频道（18+）</summary>

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 成人频道（18+） | 970 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@f59118d79b2aa76e2c62e264e5abc842ab00534c/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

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

### 多节点工作流程

```mermaid
flowchart TD
    A["采集并去重"] --> B["国内节点"]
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

从公开仓库、索引页和上游列表采集地址。启用的节点独立检查媒体分片，按延迟和近期稳定性选择线路。国内节点缺席时，保留已有国内与双区订阅。首次没有结果时不显示对应链接。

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
