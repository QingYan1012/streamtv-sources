<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>全球直播源与电子节目单 · 多节点检测 · 每日四次更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[七轮日志](#history)　·　[频道分类](#catalog)　·　[质量与容灾](docs/channel-quality.md)　·　[使用教程](#players)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-zh.svg"><img src="docs/dashboard/overview-zh.svg" alt="线路、频道、高码率线路与活跃上游"></picture>

已收录且活跃 381 · 已收录 395 / 530 · 容量利用率 74.53% · 本轮新增 +4

**更新于**　2027-01-02 09:37 (UTC+8)　·　**26,891** 个频道　·　**47,273** 条线路

<a name="subscribe"></a>

## ![订阅与扫码](docs/dashboard/part-1-zh.svg)

**快速订阅 · M3U**　[客厅电视](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.m3u)　/　[手机与平板](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.m3u)　/　[海外网络](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.m3u)　/　[跨区使用](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.m3u)　/　[高清大屏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_hq.m3u)

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

按使用地选内地、香港或海外。双区通用取内地与海外交集，香港与海外通用单独统计。带宽充足时再选对应的高清包。

长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内网络优选 🟡 | 12,040 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| 海外网络优选 | 39,360 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| 双区通用 🟡 | 11,103 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| 电视盒子精选 | 1,305 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 全部频道 | 47,273 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| 国内高清 🟡 | 4,890 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| 海外高清 | 20,683 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| 国内稳定版 🟡 | 3,026 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt) |
| 海外稳定版 | 30,328 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |
| 双区稳定版 🟡 | 2,817 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt) |

*待发布 · 香港优选 / 香港高清 / 香港稳定版 / 香港与海外通用*

<details>
<summary>扫码导入 M3U · 点图放大</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>国内网络优选 · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>海外网络优选 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>双区通用 · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>电视盒子精选 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>全部频道 · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>国内高清 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外高清 · Pages</td><td align="center"><a href="docs/qr/smart/domestic_stable.png"><img src="docs/qr/smart/domestic_stable.png" width="144" alt="domestic_stable M3U"></a><br>国内稳定版 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外稳定版 · Pages</td><td align="center"><a href="docs/qr/smart/global_stable.png"><img src="docs/qr/smart/global_stable.png" width="144" alt="global_stable M3U"></a><br>双区稳定版 · Pages</td></tr>
</table>

</details>

<details>
<summary>完整地址与备用镜像</summary>

**国内网络优选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.txt
```

**海外网络优选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.txt
```

**双区通用** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.txt
```

**电视盒子精选** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.txt
```

**全部频道** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.txt
```

**国内高清** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_hq.txt
```

**海外高清** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.txt
```

**国内稳定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic_stable.txt
```

**海外稳定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.txt
```

**双区稳定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global_stable.txt
```

</details>

[↑ 返回顶部](#top)

<a name="health"></a>

## ![节点与健康度](docs/dashboard/part-2-zh.svg)

![各区域探测通过率](docs/dashboard/nodes-zh.svg)

[香港节点部署与验收](docs/hongkong-node.md)

| 指标 | 国内 | 香港 | 海外 |
|---|---:|---:|---:|
| 状态 | 🟡 沿用上轮 | 未启用 | 🟢 本轮已更新 |
| 检测时间 (UTC+8) | 2027-01-01 21:18 | — | 2027-01-02 08:37 |
| 通过 / 实测 | 13,895 / 31,134 | — | 51,021 / 72,023 |
| 探测通过率 | 44.63% | — | 70.84% |
| 检测覆盖 | 42.83% | — | 100.00% |
| 解码抽测 | 30 / 100 | — | 79 / 100 |
| 优选频道 | 7920 | — | 24749 |
| 稳定线路 | 3026 | — | 30328 |
| 另一区也通过 | 12728 | — | — |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

![稳定频道、多主机备选与全量检测覆盖率](docs/dashboard/health-zh.svg)

前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。

### 近 7 天与 30 天 · 候选通过率（去重后） · 59.68%

![近 7 天与 30 天 · 候选通过率（去重后）](docs/dashboard/trends-zh.svg)

一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 最近七次正式发布

| 发布 (UTC+8) | 主表线路 | 新增 / 移除 | 候选通过率（去重后） |
|---|---:|---:|---:|
| 01-02 09:37 | 47,273 | +6,374 / −5,378 | 59.68% (+0.52 pp) |
| 01-02 03:37 | 46,277 | +8,108 / −4,918 | 59.16% (+5.22 pp) |
| 01-01 21:37 | 43,087 | +6,495 / −7,649 | 53.93% (-1.09 pp) |
| 01-01 15:37 | 44,241 | +5,018 / −9,563 | 55.03% (-4.02 pp) |
| 01-01 10:24 | 48,786 | +6,448 / −5,083 | 59.04% (+1.09 pp) |
| 01-01 04:37 | 47,421 | +7,995 / −4,422 | 57.95% (+4.22 pp) |
| 12-31 21:37 | 43,848 | +5,809 / −7,939 | 53.73% (-3.83 pp) |

按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。

### 订阅复测与稳定性

> ⚠️ 未观察到国内节点领取本轮候选，沿用可用历史订阅 · 上次检测 2027-01-01 21:18

主表海外复测 **98.0% (98/100)** · 原地址保留 **88.38%** · 发布延迟 **0 s**

候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。

#### 最近七轮准备耗时（秒）

| UTC+8 | 采集 | 排队筛选 | 检测 | 打包及区域复核 | 合计 |
|---|---:|---:|---:|---:|---:|
| 2027-01-02 09:37 | 155.6 | 21.0 | 708.4 | 256.6 | 1141.6 |
| 2027-01-02 03:37 | 206.5 | 28.2 | 652.4 | 251.4 | 1138.4 |
| 2027-01-01 21:37 | 229.4 | 27.5 | 840.9 | 1266.4 | 2364.2 |
| 2027-01-01 15:37 | 190.5 | 21.0 | 885.5 | 1255.3 | 2352.2 |
| 2027-01-01 10:24 | 191.0 | 29.0 | 687.6 | 931.4 | 1839.1 |
| 2027-01-01 04:37 | 201.3 | 27.2 | 773.9 | 700.8 | 1703.2 |
| 2026-12-31 21:37 | 170.6 | 17.1 | 782.6 | 789.0 | 1759.3 |

上游分级 · S 124 / A 220 / B 42 / C 0 / D 9

#### 本轮主表贡献

逐源过滤（异常 / 成人标记 / 新增指纹 / 暂时隔离） · 7780 / 33781 / 164 / 1462

新增频道三轮跟踪（首轮 / 次轮 / 连续三轮入选 / 中断） · 2190 / 3563 / 2144 / 741

| 来源 | 入选线路 | 独立贡献 | 新增线路 | 新增频道 | 新增频道与主机组合 | 稳定线路 |
|---|---:|---:|---:|---:|---:|---:|
| 全表去重 | 47273 | — | 6374 | 2191 | 6085 | 24523 |
| CCSH/IPTV | 11659 | 1293 | 1269 | 797 | 1195 | 7236 |
| Tarke4618/iptv | 9379 | 5013 | 959 | 590 | 1081 | 7254 |
| luochen1975/2026myvt2 | 9128 | 4348 | 1119 | 301 | 1039 | 4792 |
| allvinhsw/iptv-live | 7743 | 986 | 1228 | 769 | 1075 | 5099 |
| gjx0753/live | 6385 | 243 | 1209 | 274 | 1171 | 3650 |
| pq0000/iptv-auto | 5116 | 3 | 588 | 388 | 545 | 3764 |
| alvendarthy/tv-live | 5038 | 71 | 551 | 328 | 500 | 3756 |
| qingtingjjjjjjj/iptv-API | 4622 | 238 | 977 | 44 | 964 | 2422 |
| cheney-hub/tvbox-feed | 4416 | 34 | 479 | 328 | 482 | 3385 |
| dong20210702/tv-live-aggregator | 4227 | 103 | 401 | 266 | 366 | 2749 |
| Zaman-Topu/Ip-tv-Collection | 4186 | 15 | 440 | 337 | 436 | 3184 |
| aamm308/iptv-playlist | 4089 | 3626 | 911 | 151 | 909 | 1329 |
| duckkota/iptv | 3955 | 0 | 425 | 305 | 432 | 3000 |
| LiuQ780/m3utv | 3516 | 1 | 351 | 286 | 336 | 2698 |
| iptv-org/iptv | 3230 | 14 | 323 | 286 | 321 | 2501 |
| dearbulut/iptv | 2924 | 0 | 287 | 255 | 292 | 2275 |
| cs3306/IPTV-Sources | 2779 | 78 | 237 | 187 | 238 | 2060 |
| HQX8888/IPTV-cs | 2159 | 241 | 246 | 131 | 242 | 1157 |
| JE668/iptv-api | 1916 | 15 | 184 | 134 | 166 | 1460 |
| qaz1371041/iptv-api-1 | 1891 | 290 | 244 | 26 | 216 | 1434 |

历史回流线路（不参与外部排名） · 29455

复查来源 / 恢复入选 / 去重贡献线路 · 10 / 0 / 0

<details><summary>独立贡献 · Top 20</summary>

1. Tarke4618/iptv · 5013
2. luochen1975/2026myvt2 · 4348
3. aamm308/iptv-playlist · 3626
4. CCSH/IPTV · 1293
5. hebijunge/tvbox-config · 1251
6. allvinhsw/iptv-live · 986
7. zhongyuan689/20260627iptv · 875
8. freetv.us.ci@0c2686a9 · 815
9. wangjiayun110-art/iptv-web · 515
10. niefeng712/iptv-lunbo-auto · 398
11. gclgg/iptv-api · 293
12. qaz1371041/iptv-api-1 · 290
13. tzk426/iptv-api3 · 283
14. xiaolong-nihao/IPTV-api · 251
15. gjx0753/live · 243
16. HQX8888/IPTV-cs · 241
17. qingtingjjjjjjj/iptv-API · 238
18. JE668/m3u-checker-max · 225
19. vinkerq/iptv-api · 218
20. nexonic-technologies/nexonic-iptv · 206

</details>

<details><summary>新增频道 · Top 20</summary>

1. CCSH/IPTV · 797
2. allvinhsw/iptv-live · 769
3. Tarke4618/iptv · 590
4. pq0000/iptv-auto · 388
5. Zaman-Topu/Ip-tv-Collection · 337
6. alvendarthy/tv-live · 328
7. cheney-hub/tvbox-feed · 328
8. duckkota/iptv · 305
9. luochen1975/2026myvt2 · 301
10. LiuQ780/m3utv · 286
11. iptv-org/iptv · 286
12. gjx0753/live · 274
13. dong20210702/tv-live-aggregator · 266
14. dearbulut/iptv · 255
15. xiaolong-nihao/IPTV-api · 189
16. cs3306/IPTV-Sources · 187
17. aamm308/iptv-playlist · 151
18. JE668/iptv-api · 134
19. HQX8888/IPTV-cs · 131
20. jygldj/dxdszb · 122

</details>

<details><summary>重点来源与观察池 · 文件明细</summary>

**10000ge10000/iptv-api** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 15

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 15 | 0.25 | 已入选 | — |

**alantang1977/IPTV_SuperA** · 1 文件 · HTTP(S) 791 · 通过 1/12 · 入选线路 0

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.28 | 抽检有通过 | — |

**cs3306/IPTV-Sources** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 2779

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2779 | 0.59 | 已入选 | — |

**hujingguang/ChinaIPTV** · 1 文件 · HTTP(S) 57 · 通过 4/12 · 入选线路 0

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 57 / 30 / 0 | 4/12 | 0 | 0.07 | 抽检有通过 | — |

**ouomj/my-iptv** · 1 文件 · HTTP(S) — · 通过 — · 入选线路 327

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 327 | 0.19 | 已入选 | — |

**xisohi/CHINA-IPTV** · 61 文件 · HTTP(S) 1325 · 通过 0/48 · 入选线路 9

| 文件 | HTTP(S) / HTTPS / RTSP | 通过/抽检 | 入选线路 | 获取秒数 | 状态 | 最早复查 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | — | 0 | — | 本节点零通过 | 01-02 15:37 |
| anhui/telecom.txt | 108 / 6 / 0 | — | 0 | — | 本节点零通过 | 01-02 21:37 |
| beijing/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| beijing/mobile.txt | 180 / 0 / 0 | — | 0 | — | 本节点零通过 | 01-02 21:37 |
| beijing/telecom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-08 03:37 |
| beijing/unicom.txt | 0 / — / 178 | — | 0 | — | 仅 RTSP | 01-08 03:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| chongqing/mobile.txt | 244 / 0 / 0 | 0/12 | 0 | 0.15 | 本节点零通过 | 01-03 09:37 |
| chongqing/telecom.txt | 0 / 0 / 224 | — | 0 | — | 候选不足 10 | 01-03 03:37 |
| chongqing/unicom.txt | 0 / 0 / 280 | — | 0 | — | 候选不足 10 | 01-02 15:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | 0/12 | 0 | 0.37 | 本节点零通过 | 01-03 09:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | — | 0 | — | 本节点零通过 | 01-02 15:37 |
| henan/telecom.txt | 253 / 0 / 0 | — | 0 | — | 本节点零通过 | 01-02 15:37 |
| henan/unicom.txt | 0 / 0 / 150 | — | 0 | — | 候选不足 10 | 01-03 03:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hubei/mobile.txt | 173 / 0 / 121 | — | 0 | — | 本节点零通过 | 01-02 21:37 |
| hubei/telecom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-08 09:37 |
| hubei/unicom.txt | 0 / — / 62 | — | 0 | — | 仅 RTSP | 01-08 09:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| hunan/mobile.txt | 894 / 0 / 0 | 0/12 | 0 | 0.77 | 本节点零通过 | 01-03 09:37 |
| hunan/telecom.txt | 0 / 0 / 61 | — | 0 | — | 候选不足 10 | 01-02 15:37 |
| hunan/unicom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-08 09:37 |
| jiangsu/broadent.txt | 0 / 0 / 0 | — | 0 | — | 候选不足 10 | 01-02 21:37 |
| jiangsu/mobile.txt | 698 / 1 / 0 | — | 0 | — | 本节点零通过 | 01-02 09:37 |
| jiangsu/telecom.txt | 0 / — / 0 | — | 0 | — | 空模板 | 01-08 21:37 |
| jiangsu/unicom.txt | 95 / 0 / 151 | 0/12 | 0 | 0.43 | 本节点零通过 | 01-03 09:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| jiangxi/mobile.txt | 648 / 0 / 0 | — | 0 | — | 本节点零通过 | 01-02 09:37 |
| jiangxi/telecom.txt | 0 / 0 / 192 | — | 0 | — | 候选不足 10 | 01-03 03:37 |
| jiangxi/unicom.txt | 0 / 0 / 202 | — | 0 | — | 候选不足 10 | 01-03 03:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| jilin/mobile.txt | 0 / — / 0 | — | 0 | 0.17 | 空模板 | 01-09 09:37 |
| jilin/telecom.txt | 0 / — / 0 | — | 0 | 0.5 | 空模板 | 01-09 09:37 |
| jilin/unicom.txt | 0 / — / 0 | — | 0 | 0.43 | 空模板 | 01-09 09:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | 文件缺失 | 01-07 21:37 |
| liaoning/unicom.txt | 0 / — / 150 | — | 0 | 0.25 | 仅 RTSP | 01-09 09:37 |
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

优质储备 **11** · 等待恢复 **34** · 高度重复 **31**

<details><summary>来源贡献排行（旧轮次按同仓文件最大值保守估算） · 7d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv | 12618 | 112616 |
| CCSH/IPTV | 12549 | 145129 |
| allvinhsw/iptv-live | 5655 | 83329 |
| luochen1975/2026myvt2 | 5150 | 98927 |
| dong20210702/tv-live-aggregator | 4528 | 56995 |
| jygldj/dxdszb | 3708 | 9627 |
| pq0000/iptv-auto | 3670 | 76791 |
| zhongyuan689/20260627iptv | 3596 | 6102 |
| alvendarthy/tv-live | 3547 | 77117 |
| cheney-hub/tvbox-feed | 3479 | 74481 |
| HQX8888/IPTV-cs | 3416 | 15654 |
| Zaman-Topu/Ip-tv-Collection | 3142 | 64996 |
| cs3306/IPTV-Sources | 3111 | 40480 |
| aamm308/iptv-playlist | 3068 | 21994 |
| LiuQ780/m3utv | 2905 | 51010 |
| iptv-org/iptv | 2808 | 47889 |
| hebijunge/tvbox-config | 2788 | 14677 |
| guangzhongliou/iptv-list | 2534 | 7724 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2057 | 80717 |

</details>

<details><summary>来源贡献排行（旧轮次按同仓文件最大值保守估算） · 30d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv | 12618 | 112616 |
| CCSH/IPTV | 12549 | 145129 |
| allvinhsw/iptv-live | 5655 | 83329 |
| luochen1975/2026myvt2 | 5150 | 98927 |
| dong20210702/tv-live-aggregator | 4528 | 56995 |
| jygldj/dxdszb | 3708 | 9627 |
| pq0000/iptv-auto | 3670 | 76791 |
| zhongyuan689/20260627iptv | 3596 | 6102 |
| alvendarthy/tv-live | 3547 | 77117 |
| cheney-hub/tvbox-feed | 3479 | 74481 |
| HQX8888/IPTV-cs | 3416 | 15654 |
| Zaman-Topu/Ip-tv-Collection | 3142 | 64996 |
| cs3306/IPTV-Sources | 3111 | 40480 |
| aamm308/iptv-playlist | 3068 | 21994 |
| LiuQ780/m3utv | 2905 | 51010 |
| iptv-org/iptv | 2808 | 47889 |
| hebijunge/tvbox-config | 2788 | 14677 |
| guangzhongliou/iptv-list | 2534 | 7724 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2057 | 80717 |

</details>

重点频道加测 **37/60** · 连续分片抽检 **83**

短样本疑似异常，供复查 · audio_error 1 / audio_unseen 3 / corrupt 39 / decode_error 22 / no_video 7 / quiet 2 / segment_error 1 / static 11 / timeout 13 / unavailable 1

近 30 天有记录的发布 · 国内有效回传 **11.8% (6/51)** · 准时发布（延迟 <60 秒） **74.5% (38/51)**

| 节点 | 7d | 30d | 隔离线路 |
|---|---:|---:|---:|
| 国内网络优选 | — | — | — |
| 香港优选 | — | — | — |
| 海外网络优选 | 65.5% (1,375,475/2,098,377) | 61.7% (2,168,976/3,518,054) | 131653 |

稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。

**Gcore CDN** · 94/151 可推荐 · 2027-01-02 11:46 UTC+8 · [JSON](docs/dashboard/delivery.json)

| 镜像 | 通过 | 首选 | 耗时中位数 | 最大缓存年龄 | 最长连续失败 | 最近恢复 |
|---|---|---|---|---|---|---|
| Gcore | 94/151 | 0 | 53 ms | 487 min | 93 | 2027-01-02 10:38 |
| GitHub Raw | 151/151 | 0 | 118 ms | — | 0 | — |
| Fastly | 128/151 | 0 | 172 ms | 720 min | 17 | 2027-01-02 11:46 |
| jsDelivr | 150/151 | 0 | 525 ms | 689 min | 6 | 2027-01-02 10:08 |
| Gcore SHA | 151/151 | 151 | 44 ms | 127 min | 0 | 2027-01-02 09:43 |
| Fastly SHA | 151/151 | 0 | 121 ms | 127 min | 0 | 2027-01-02 09:43 |

连续两次校验通过后恢复推荐。SHA 为当轮快照，长期订阅请使用固定入口。 · [30d JSON](docs/dashboard/mirror-history.json)

| 镜像 | 内容匹配 | 可推荐 | 变更匹配 | 待确认 | 最大落后轮数 | 请求错误 | 30 天平均恢复 |
|---|---|---|---|---|---|---|---|
| Gcore | 62.25% | 62.25% | 55.47% | 0 | 2 | — | 3484.7 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 3626.1 s |
| Fastly | 84.77% | 84.77% | 82.03% | 0 | 1 | — | 2920.9 s |
| jsDelivr | 99.34% | 99.34% | 99.22% | 0 | 1 | — | 517.3 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 408.8 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 344.3 s |

复查分钟 / 实际开始（UTC+8） / 合并节点 / 切换文件数

- 0 / 2027-01-02 09:37 / — / 0
- 5 / 2027-01-02 09:42 / — / 1
- 15 / 2027-01-02 09:53 / — / 0
- 30 / 2027-01-02 10:07 / — / 0
- 60 / 2027-01-02 10:37 / — / 0
- — / 2027-01-02 11:45 / — / 0

近七轮同步率 · GitHub Raw 100.0% / jsDelivr 99.43% / Fastly 53.55% / Gcore 48.25% / Gcore SHA 100.0% / Fastly SHA 100.0%

30 天恢复耗时排行（中位秒数，样本量） · Fastly SHA 363s (65) / Gcore SHA 364.5s (56) / jsDelivr 375s (73) / GitHub Raw 383s (41) / Gcore 989s (1011) / Fastly 1817s (1136)

#### 最近七轮耗时（秒，寻源与采集重叠）

| 发布 | 寻源 | 采集 | 去重排队 | 检测 | 打包 | 准备合计 | 等待 | 推送 | 新增线路/分钟 |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 09:37 | 61.94 | 155.63 | 20.98 | 810.18 | 26.78 | 1013.57 | 3303.479 | 14.989 | 377.32 |
| 2027-01-02 03:37 | 62.62 | 206.5 | 28.2 | 756.27 | 35.29 | 1026.27 | 5014.717 | 15.179 | 474.03 |
| 2027-01-01 21:37 | 71.83 | 229.4 | 27.51 | 980.9 | 33.66 | 1271.47 | 1017.686 | 15.897 | 306.5 |
| 2027-01-01 15:37 | 51.8 | 190.46 | 20.98 | 992.59 | 25.78 | 1229.81 | 789.73 | 16.047 | 244.82 |
| 2027-01-01 10:24 | 63.96 | 191.02 | 29.02 | 790.09 | 36.6 | 1046.73 | 0.021 | 15.796 | 369.61 |
| 2027-01-01 04:37 | 51.99 | 201.26 | 27.22 | 884.32 | 33.92 | 1146.72 | 0.024 | 16.688 | 418.32 |
| 2026-12-31 21:37 | 29.32 | 170.63 | 17.13 | 902.09 | 20.36 | 1110.21 | 3412.25 | 18.055 | 313.94 |

**Gcore SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 16.79 / 90.53 / 401.03

**Fastly SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 16.84 / 91.11 / 401.18

<details><summary>缓存滞留前十（落后轮数）</summary>

- Gcore · playlists/domestic.m3u · 2
- Gcore · playlists/cn_local.m3u · 2

</details>

> ⚠️ 以下文件使用已验证备用线路，恢复后重新参与排序。

<details><summary>CDN · 55</summary>

- live.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/live.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)
- epg.xml.gz · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/epg.xml.gz) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- playlists/domestic.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/domestic.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u)
- playlists/cn_cctv.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_cctv.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_ipv4.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv4.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_local.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_local.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_third.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_third.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/en.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/en.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/global.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/global.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt)
- playlists/ja.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u)
- playlists/ja.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt)
- playlists/ko.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ko.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ko.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u)
- playlists/multi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/overseas.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)
- playlists/overseas_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/provinces/anhui.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/anhui.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/anhui.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.txt)
- playlists/provinces/beijing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/beijing.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.txt)
- playlists/provinces/chongqing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/chongqing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/chongqing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)
- playlists/provinces/fujian.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)
- playlists/provinces/fujian.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.txt)
- playlists/provinces/guangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)
- playlists/provinces/hainan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hainan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hainan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.txt)
- playlists/provinces/hebei.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hebei.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hebei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)
- playlists/provinces/heilongjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)
- playlists/provinces/heilongjiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/henan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/henan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/henan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)
- playlists/provinces/hunan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hunan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hunan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/jiangsu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangsu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangsu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)
- playlists/provinces/jiangxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.txt)
- playlists/provinces/jilin.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jilin.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jilin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)
- playlists/provinces/liaoning.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)
- playlists/provinces/liaoning.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)
- playlists/provinces/neimenggu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)
- playlists/provinces/neimenggu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.txt)
- playlists/provinces/ningxia.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/ningxia.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/ningxia.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.txt)
- playlists/provinces/shaanxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shaanxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shaanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)
- playlists/provinces/shanghai.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)
- playlists/provinces/shanghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.txt)
- playlists/provinces/shanxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)
- playlists/provinces/sichuan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)
- playlists/provinces/sichuan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.txt)
- playlists/provinces/tianjin.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/tianjin.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/tianjin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.txt)
- playlists/provinces/xizang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xizang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xizang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.txt)
- playlists/provinces/yunnan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)
- playlists/provinces/yunnan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.txt)
- playlists/provinces/zhejiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)
- playlists/provinces/zhejiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.txt)
- playlists/zh.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u)
- playlists/zh.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt)
- upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/upstream.txt)

</details>

<details>
<summary>采集统计与备用线路</summary>

URL去重：`253,497` 条 · 去重已测：`88,023` 条 · 未入测队列：`165,474` 条

已收录上游 395 · 采集 835,932 · 测活后去重 52,532 · 高码率 25,396 · 节目数 110,000 · 自动收录 / 上限 365/500 · 有贡献但未留存 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 返回顶部](#top)

<a name="catalog"></a>

## ![频道与地区](docs/dashboard/part-3-zh.svg)

![主表线路分组与语言占比](docs/dashboard/distribution-zh.svg)

左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内频道汇总 | 35,431 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| 央视与 CGTN | 2,892 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 卫视与地方台 | 6,219 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| 其他中文频道 | 26,320 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 中文高清与高码率 | 14,989 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 中文 IPv4 | 35,431 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 中文 IPv6 全量候选 | 1,517 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 中文 | 35,433 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 英语 | 1,738 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 日语 | 248 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 韩语 | 280 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| 其他语言 | 9,574 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 专区与双栈优选

六类 IPv6 订阅每轮同步发布，0 条表示本轮为空。全量表含未验证候选。新入选线路须通过本轮对应协议的媒体检测，双栈表合并两组结果。无 IPv6 出口时显示未检测。

⚠️ IPv6 连续至少两轮未检测

出口不可用时可沿用上次验证结果，满 24 小时停用。

中文候选频道 / 来源 · 470 / 50 · 全语种实测通过频道 · —

**IPv4** · 199/250 (79.6%) · 近七轮 · 80.16% → 77.73% → 89.33% → 84.58% → 81.53% → 86.9% → 79.6%

**IPv6** · 未检测 · 近七轮 · — → — → — → — → — → — → —

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 中文 IPv6 优选 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 高清 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 央视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 卫视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方台 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| 海外 IPv6（非中文） · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| 双栈优选 | 194 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### 频道质量与多线路容灾

节目单匹配（修复前 → 修复后 / 主表） · 5,375 → 6,476 / 47,273

深度解码通过 / 抽样 · 36 / 48

一台三源最多保留三个不同主机。实测画质仅采用解码样本，0 条表示本轮没有符合条件的线路。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 一台一源 | 26,154 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| 一台三源 | 33,706 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| 极致稳定 | 21,250 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| 低延迟 | 21,565 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| 实测高清 | 2 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| 实测 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| 电视兼容 | 10 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| 低带宽 | 4 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| 节目单匹配 | 6,442 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| 多主机容灾 | 12,635 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| 官方域名直连 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| 新增优选 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ 按省份订阅 · 31 (M3U / TXT)</summary>

**华北**　[北京](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**东北**　[辽宁](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**华东**　[上海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**华中**　[河南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**华南**　[广东](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人频道（18+）</summary>

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 成人频道（18+） | 1,111 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@3595d3ad182afe35981af6320e5a7de095ce5e66/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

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
