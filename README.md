<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>全球直播源与电子节目单 · 多节点检测 · 每日四次更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[七轮日志](#history)　·　[频道分类](#catalog)　·　[使用教程](#players)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-zh.svg"><img src="docs/dashboard/overview-zh.svg" alt="线路、频道、高码率线路与活跃上游"></picture>

**更新于**　2026-12-28 21:37 (UTC+8)　·　**24,598** 个频道　·　**46,384** 条线路

<a name="subscribe"></a>

## ![订阅与扫码](docs/dashboard/part-1-zh.svg)

**快速订阅 · M3U**　[客厅电视](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[手机与平板](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[海外网络](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[跨区使用](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[高清大屏](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

按使用地选内地、香港或海外。双区通用取内地与海外交集，香港与海外通用单独统计。带宽充足时再选对应的高清包。

长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg.xml.gz)

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内网络优选 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| 海外网络优选 | 38,391 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| 双区通用 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| 电视盒子精选 | 1,304 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| 全部频道 | 46,384 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| 国内高清 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| 海外高清 | 22,597 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.txt) |
| 海外稳定版 | 26,182 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*待发布 · 国内稳定版 🟡 / 双区稳定版 🟡 / 香港优选 / 香港高清 / 香港稳定版 / 香港与海外通用*

<details>
<summary>扫码导入 M3U · 点图放大</summary>

<table>
<tr><td align="center"><a href="docs/qr/raw/domestic.png"><img src="docs/qr/raw/domestic.png" width="144" alt="domestic M3U"></a><br>国内网络优选 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>海外网络优选 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/global.png"><img src="docs/qr/raw/global.png" width="144" alt="global M3U"></a><br>双区通用 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>电视盒子精选 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/live.png"><img src="docs/qr/raw/live.png" width="144" alt="live M3U"></a><br>全部频道 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/domestic_hq.png"><img src="docs/qr/raw/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>国内高清 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/overseas_hq.png"><img src="docs/qr/raw/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外高清 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外稳定版 · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>完整地址与备用镜像</summary>

**国内网络优选** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**海外网络优选** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**双区通用** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**电视盒子精选** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**全部频道** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**国内高清** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**海外高清** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**海外稳定版** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt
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
| 检测时间 (UTC+8) | 2026-12-21 09:09 | — | 2026-12-28 20:55 |
| 通过 / 实测 | 2,587 / 17,740 | — | 48,654 / 80,348 |
| 探测通过率 | 14.58% | — | 60.55% |
| 检测覆盖 | 17.65% | — | 100.00% |
| 解码抽测 | 36 / 100 | — | 70 / 100 |
| 优选频道 | 1172 | — | 24318 |
| 稳定线路 | 0 | — | 26182 |
| 另一区也通过 | — | — | — |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

![稳定频道、多主机备选与全量检测覆盖率](docs/dashboard/health-zh.svg)

前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。

### 近 7 天与 30 天 · 候选通过率（去重后） · 58.48%

![近 7 天与 30 天 · 候选通过率（去重后）](docs/dashboard/trends-zh.svg)

一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 最近七次正式发布

| 发布 (UTC+8) | 主表线路 | 新增 / 移除 | 候选通过率（去重后） |
|---|---:|---:|---:|
| 12-28 21:37 | 46,384 | +7,391 / −6,043 | 58.48% (-0.69 pp) |
| 12-28 15:37 | 45,036 | +12,669 / −3,577 | 59.16% (+9.51 pp) |
| 12-28 09:37 | 35,944 | +6,670 / −3,724 | 49.65% (-6.64 pp) |
| 12-28 03:37 | 32,998 | +4,178 / −4,113 | 56.29% (+1.35 pp) |
| 12-27 21:37 | 32,933 | +3,966 / −5,189 | 54.95% (-2.12 pp) |
| 12-27 15:37 | 34,156 | +3,638 / −4,301 | 57.07% (-2.42 pp) |
| 12-27 09:37 | 34,819 | +4,179 / −3,725 | 59.49% (-0.86 pp) |

按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。

### 订阅复测与稳定性

> ⚠️ 未观察到国内节点领取本轮候选，沿用可用历史订阅 · 上次检测 2026-12-21 09:09

主表海外复测 **95.0% (95/100)** · 原地址保留 **86.58%** · 发布延迟 **0 s**

候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。

#### 最近七轮准备耗时（秒）

| UTC+8 | 采集 | 排队筛选 | 检测 | 打包及区域复核 | 合计 |
|---|---:|---:|---:|---:|---:|
| 2026-12-28 21:37 | 152.5 | 13.1 | 856.5 | 247.2 | 1269.3 |
| 2026-12-28 15:37 | 136.1 | 13.3 | 783.8 | 268.1 | 1201.3 |

上游分级 · S 58 / A 206 / B 71 / C 7 / D 3

#### 本轮主表贡献

| 来源 | 入选线路 | 独立贡献 | 获取秒数 | 新增线路 | 新增频道 | 新增频道与主机组合 | 稳定线路 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 全表去重 | 46384 | — | — | 7391 | 3488 | 6668 | 22837 |
| cs3306/IPTV-Sources | 2949 | 2 | 0.29 | 123 | 22 | 93 | 2211 |
| ouomj/my-iptv | 309 | 27 | 0.24 | 43 | 22 | 41 | 16 |
| 10000ge10000/iptv-api | 16 | 0 | 0.26 | 0 | 0 | 0 | 8 |
| hujingguang/ChinaIPTV | 0 | 0 | 0.12 | 0 | 0 | 0 | 0 |
| alantang1977/IPTV_SuperA | 0 | 0 | 0.43 | 0 | 0 | 0 | 0 |

新增指标与上轮主表比较。多个来源可贡献同一线路，分项不可相加。

优质储备 **10** · 等待恢复 **2** · 高度重复 **50**

<details><summary>来源贡献排行 · 7d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 1623 | 8833 |
| CCSH/IPTV@abd09eab | 1483 | 15142 |
| aamm308/iptv-playlist@80f1381b | 699 | 835 |
| jygldj/dxdszb@2c099366 | 568 | 265 |
| luochen1975/2026myvt2@18833056 | 555 | 10019 |
| zhongyuan689/20260627iptv@fb8770fe | 521 | 482 |
| pan.vma.cc@7a59875c | 487 | 46 |
| CCSH/IPTV@98e5b433 | 354 | 289 |
| allvinhsw/iptv-live@ab4de58a | 281 | 7402 |
| zhongyuan689/0628iptv@71cd5bde | 273 | 1986 |

</details>

<details><summary>来源贡献排行 · 30d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 1623 | 8833 |
| CCSH/IPTV@abd09eab | 1483 | 15142 |
| aamm308/iptv-playlist@80f1381b | 699 | 835 |
| jygldj/dxdszb@2c099366 | 568 | 265 |
| luochen1975/2026myvt2@18833056 | 555 | 10019 |
| zhongyuan689/20260627iptv@fb8770fe | 521 | 482 |
| pan.vma.cc@7a59875c | 487 | 46 |
| CCSH/IPTV@98e5b433 | 354 | 289 |
| allvinhsw/iptv-live@ab4de58a | 281 | 7402 |
| zhongyuan689/0628iptv@71cd5bde | 273 | 1986 |

</details>

重点频道加测 **32/60** · 连续分片抽检 **72**

短样本疑似异常，供复查 · black 1 / corrupt 41 / decode_error 24 / no_video 9 / segment_error 2 / static 14 / timeout 23

近 30 天有记录的发布 · 国内有效回传 **6.1% (2/33)** · 准时发布（延迟 <60 秒） **66.7% (22/33)**

| 节点 | 7d | 30d | 隔离线路 |
|---|---:|---:|---:|
| 国内网络优选 | — | — | — |
| 香港优选 | — | — | — |
| 海外网络优选 | 59.6% (1,190,239/1,995,768) | 57.9% (1,265,126/2,186,687) | 109287 |

稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。

**Gcore CDN** · 16/113 可推荐 · 2026-12-28 21:38 UTC+8 · [JSON](docs/dashboard/delivery.json)

| 镜像 | 通过 | 首选 | 耗时中位数 | 最大缓存年龄 | 最长连续失败 | 最近恢复 |
|---|---|---|---|---|---|---|
| Gcore | 16/113 | 0 | 210 ms | 719 min | 41 | 2026-12-28 21:38 |
| GitHub Raw | 113/113 | 113 | 163 ms | — | 0 | — |
| Fastly | 17/113 | 0 | 207 ms | 719 min | 20 | — |
| jsDelivr | 105/113 | 0 | 591 ms | 719 min | 1 | — |
| Gcore SHA | 111/113 | 0 | 617 ms | — | 1 | — |
| Fastly SHA | 108/113 | 0 | 529 ms | 0 min | 1 | — |

连续两次校验通过后恢复推荐。SHA 为当轮快照，长期订阅请使用固定入口。 · [30d JSON](docs/dashboard/mirror-history.json)

| 镜像 | 内容匹配 | 可推荐 | 变更匹配 | 待确认 | 最大落后轮数 | 请求错误 | 30 天平均恢复 |
|---|---|---|---|---|---|---|---|
| Gcore | 14.16% | 14.16% | 4.9% | 0 | 3 | — | 12189.8 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 380 s |
| Fastly | 15.04% | 15.04% | 6.86% | 0 | 3 | http_403 × 1 | 1836.3 s |
| jsDelivr | 92.92% | 92.92% | 92.16% | 0 | 1 | http_403 × 6 | 386.5 s |
| Gcore SHA | 98.23% | 98.23% | 98.04% | 0 | — | http_403 × 2 | 384.2 s |
| Fastly SHA | 95.58% | 95.58% | 96.08% | 0 | — | http_403 × 5 | 382 s |

近七轮同步率 · GitHub Raw 100.0% / jsDelivr 98.74% / Fastly 43.87% / Gcore 35.52% / Gcore SHA 99.75% / Fastly SHA 98.53%

30 天恢复耗时排行（中位秒数，样本量） · GitHub Raw 380s (1) / Fastly SHA 382s (1) / jsDelivr 383.5s (8) / Gcore SHA 384.5s (4) / Fastly 1817s (101) / Gcore 15229s (98)

#### 最近七轮耗时（秒，寻源与采集重叠）

| 发布 | 寻源 | 采集 | 去重排队 | 检测 | 打包 | 准备合计 | 等待 | 推送 | 新增线路/分钟 |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 21:37 | 38.59 | 152.49 | 13.1 | 978.92 | 15.05 | 1159.56 | 2190.81 | 9.672 | 382.44 |
| 2026-12-28 15:37 | 51.98 | 136.05 | 13.29 | 908.81 | 16.21 | 1074.37 | 3772.263 | 9.101 | 707.52 |

**Gcore SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 11.33 / 15.06 / —

**Fastly SHA** · 首次匹配 / 核心就绪 / 全量就绪（秒） · 11.36 / — / —

<details><summary>缓存滞留前十（落后轮数）</summary>

- Gcore · playlists/provinces/guizhou.txt · 3
- Fastly · playlists/cn_local.txt · 3
- Gcore · epg.xml.gz · 3
- Gcore · playlists/cn_ipv4.m3u · 3
- Gcore · playlists/cn_ipv4.txt · 3
- Gcore · playlists/cn_local.m3u · 3
- Gcore · playlists/overseas.m3u · 3
- Gcore · playlists/overseas.txt · 3
- Gcore · playlists/overseas_hq.m3u · 3
- Gcore · playlists/overseas_stable.m3u · 3

</details>

> ⚠️ 以下文件使用已验证备用线路，恢复后重新参与排序。

<details><summary>CDN · 95</summary>

- status.json · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/status.json) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/status.json) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/status.json) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/status.json)
- live.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/live.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/live.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)
- live.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/live.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)
- epg.xml.gz · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- epg_upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/cn.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt)
- playlists/cn_cctv.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_cctv.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u)
- playlists/cn_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_ipv6.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv6.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_ipv6.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt)
- playlists/cn_lite.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/en.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/ja.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ja.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ja.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u)
- playlists/ja.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ja.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ja.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt)
- playlists/ko.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ko.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ko.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u)
- playlists/ko.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/multi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/overseas.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)
- playlists/overseas_stable.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/provinces/anhui.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/anhui.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/anhui.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/anhui.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.txt)
- playlists/provinces/beijing.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/beijing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/beijing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/beijing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.txt)
- playlists/provinces/chongqing.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/chongqing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/chongqing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)
- playlists/provinces/fujian.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/fujian.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/fujian.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)
- playlists/provinces/fujian.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/fujian.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/fujian.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.txt)
- playlists/provinces/gansu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/gansu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/gansu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)
- playlists/provinces/gansu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/gansu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/gansu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.txt)
- playlists/provinces/guangdong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangdong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)
- playlists/provinces/guangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guizhou.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guizhou.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)
- playlists/provinces/guizhou.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hainan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hainan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hainan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.txt)
- playlists/provinces/hebei.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hebei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hebei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)
- playlists/provinces/heilongjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/heilongjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/heilongjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)
- playlists/provinces/heilongjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/henan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/henan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/henan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)
- playlists/provinces/henan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/henan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/henan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.txt)
- playlists/provinces/hubei.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hubei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hubei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)
- playlists/provinces/hubei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/hunan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hunan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hunan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)
- playlists/provinces/hunan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/jiangsu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangsu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangsu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)
- playlists/provinces/jiangsu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jiangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jiangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.txt)
- playlists/provinces/jilin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jilin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jilin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)
- playlists/provinces/jilin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/liaoning.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/liaoning.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/liaoning.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)
- playlists/provinces/liaoning.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/liaoning.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)
- playlists/provinces/neimenggu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/neimenggu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/neimenggu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)
- playlists/provinces/neimenggu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.txt)
- playlists/provinces/ningxia.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/ningxia.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/ningxia.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)
- playlists/provinces/ningxia.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/ningxia.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/ningxia.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.txt)
- playlists/provinces/qinghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shaanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shaanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)
- playlists/provinces/shaanxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shaanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shaanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.txt)
- playlists/provinces/shandong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shandong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shandong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)
- playlists/provinces/shandong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)
- playlists/provinces/shanghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.txt)
- playlists/provinces/shanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/shanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)
- playlists/provinces/sichuan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/sichuan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/sichuan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)
- playlists/provinces/sichuan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/sichuan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/sichuan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.txt)
- playlists/provinces/tianjin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/tianjin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/tianjin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/tianjin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.txt)
- playlists/provinces/xinjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xizang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xizang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)
- playlists/provinces/xizang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xizang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/xizang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.txt)
- playlists/provinces/yunnan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/yunnan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/yunnan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)
- playlists/provinces/yunnan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/yunnan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/yunnan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.txt)
- playlists/provinces/zhejiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/zhejiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/zhejiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)
- playlists/provinces/zhejiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/zhejiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/provinces/zhejiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.txt)
- playlists/zh.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/zh.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/zh.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u)
- playlists/zh.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/zh.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/zh.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt)
- upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/upstream.txt)

</details>

<details>
<summary>采集统计与备用线路</summary>

URL去重：`301,703` 条 · 去重已测：`96,348` 条 · 未入测队列：`205,355` 条

活跃上游 334/330 · 采集 867,379 · 测活后去重 56,340 · 高码率 27,998 · 节目数 110,000

[M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 返回顶部](#top)

<a name="catalog"></a>

## ![频道与地区](docs/dashboard/part-3-zh.svg)

![主表线路分组与语言占比](docs/dashboard/distribution-zh.svg)

左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内频道汇总 | 35,417 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| 央视与 CGTN | 3,310 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| 卫视与地方台 | 6,095 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| 其他中文频道 | 26,012 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| 中文高清与高码率 | 17,746 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| 中文 IPv4 | 35,417 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| 中文 IPv6 | 1,730 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| 中文 | 35,419 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| 英语 | 1,703 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/en.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| 日语 | 387 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| 韩语 | 379 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| 其他语言 | 8,496 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@edb131597fa2ca457fd23f9236dc9f934fb0514c/playlists/multi.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

<details>
<summary>🗺️ 按省份订阅 · 31 (M3U / TXT)</summary>

**华北**　[北京](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**东北**　[辽宁](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**华东**　[上海](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**华中**　[河南](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**华南**　[广东](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人频道（18+）</summary>

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 成人频道（18+） | 6,533 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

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
