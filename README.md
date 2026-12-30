<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>全球直播源与电子节目单 · 多节点检测 · 每日四次更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[七轮日志](#history)　·　[频道分类](#catalog)　·　[使用教程](#players)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-zh.svg"><img src="docs/dashboard/overview-zh.svg" alt="线路、频道、高码率线路与活跃上游"></picture>

**更新于**　2026-12-30 15:37 (UTC+8)　·　**24,491** 个频道　·　**45,870** 条线路

<a name="subscribe"></a>

## ![订阅与扫码](docs/dashboard/part-1-zh.svg)

**快速订阅 · M3U**　[客厅电视](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[手机与平板](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[海外网络](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[跨区使用](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[高清大屏](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

按使用地选内地、香港或海外。双区通用取内地与海外交集，香港与海外通用单独统计。带宽充足时再选对应的高清包。

长期订阅请复制固定入口。它随正式发布更新，可直接导入播放器。快捷链接和二维码跟随逐文件校验结果。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz)

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内网络优选 🟡 | 2,244 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) |
| 海外网络优选 | 39,860 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) |
| 双区通用 🟡 | 2,117 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) |
| 电视盒子精选 | 1,301 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) |
| 全部频道 | 45,870 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) |
| 国内高清 🟡 | 1,072 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) |
| 海外高清 | 22,388 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) |
| 海外稳定版 | 30,102 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) |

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

**国内网络优选** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**海外网络优选** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**双区通用** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**电视盒子精选** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**全部频道** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**国内高清** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**海外高清** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**海外稳定版** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)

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
| 检测时间 (UTC+8) | 2026-12-21 09:09 | — | 2026-12-30 14:25 |
| 通过 / 实测 | 2,587 / 17,740 | — | 49,929 / 75,407 |
| 探测通过率 | 14.58% | — | 66.21% |
| 检测覆盖 | 17.65% | — | 100.00% |
| 解码抽测 | 36 / 100 | — | 69 / 100 |
| 优选频道 | 1167 | — | 24570 |
| 稳定线路 | 0 | — | 30102 |
| 另一区也通过 | — | — | — |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

![稳定频道、多主机备选与全量检测覆盖率](docs/dashboard/health-zh.svg)

前两项按主表频道计算，分别统计有稳定线路和有不同主机备选的频道。全量覆盖率按实测地址占全部去重地址的比例计算。节点覆盖率只比较分给该节点的候选地址。

### 近 7 天与 30 天 · 候选通过率（去重后） · 55.28%

![近 7 天与 30 天 · 候选通过率（去重后）](docs/dashboard/trends-zh.svg)

一个点代表一次发布。全量测活通过且去重的线路数除以实测地址数，包含独立分区。空白处没有记录。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 最近七次正式发布

| 发布 (UTC+8) | 主表线路 | 新增 / 移除 | 候选通过率（去重后） |
|---|---:|---:|---:|
| 12-30 15:37 | 45,870 | +4,558 / −7,772 | 55.28% (-3.38 pp) |
| 12-30 09:37 | 49,084 | +7,069 / −4,322 | 58.66% (+1.94 pp) |
| 12-30 03:37 | 46,337 | +7,175 / −4,817 | 56.72% (+3.48 pp) |
| 12-29 21:37 | 43,979 | +5,992 / −6,409 | 53.24% (-1.29 pp) |
| 12-29 15:37 | 44,396 | +5,592 / −9,351 | 54.53% (-9.10 pp) |
| 12-29 09:37 | 48,155 | +7,200 / −5,976 | 63.62% (+0.99 pp) |
| 12-29 03:37 | 46,931 | +6,310 / −5,763 | 62.64% (+4.16 pp) |

按主表播放地址比较，临时参数变化也会计入。pp 表示百分点。

### 订阅复测与稳定性

> ⚠️ 未观察到国内节点领取本轮候选，沿用可用历史订阅 · 上次检测 2026-12-21 09:09

主表海外复测 **96.0% (96/100)** · 原地址保留 **84.17%** · 发布延迟 **0 s**

候选通过率包含独立分区，不能代表订阅播放成功率。下表只统计本轮有效节点的普通线路，时间窗口按实测次数加权。

#### 最近七轮准备耗时（秒）

| UTC+8 | 采集 | 排队筛选 | 检测 | 打包及区域复核 | 合计 |
|---|---:|---:|---:|---:|---:|
| 2026-12-30 15:37 | 189.5 | 15.7 | 706.9 | 231.2 | 1143.3 |
| 2026-12-30 09:37 | 152.2 | 16.2 | 704.2 | 237.7 | 1110.4 |
| 2026-12-30 03:37 | 164.8 | 25.6 | 691.8 | 250.1 | 1132.3 |
| 2026-12-29 21:37 | 196.4 | 24.9 | 747.9 | 272.8 | 1241.9 |
| 2026-12-29 15:37 | 189.1 | 24.0 | 802.9 | 281.3 | 1297.3 |
| 2026-12-29 09:37 | 146.9 | 19.7 | 731.8 | 223.5 | 1121.9 |
| 2026-12-29 03:37 | 167.5 | 13.6 | 856.4 | 222.3 | 1259.8 |

上游分级 · S 108 / A 207 / B 32 / C 4 / D 6

#### 本轮主表贡献

逐源过滤（异常 / 成人标记 / 新增指纹 / 暂时隔离） · 7577 / 33749 / 566 / 1575

新增频道三轮跟踪（首轮 / 次轮 / 连续三轮入选 / 中断） · 971 / 2646 / 1916 / 720

| 来源 | 入选线路 | 独立贡献 | 获取秒数 | 新增线路 | 新增频道 | 新增频道与主机组合 | 稳定线路 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 全表去重 | 45870 | — | — | 4558 | 971 | 4024 | 25572 |
| cs3306/IPTV-Sources | 2716 | 241 | 0.18 | 183 | 17 | 178 | 1902 |
| ouomj/my-iptv | 279 | 53 | 0.28 | 44 | 10 | 42 | 10 |
| 10000ge10000/iptv-api | 18 | 0 | 0.27 | 0 | 0 | 0 | 17 |
| hujingguang/ChinaIPTV | 0 | 0 | 0.21 | 0 | 0 | 0 | 0 |
| alantang1977/IPTV_SuperA | 0 | 0 | 0.2 | 0 | 0 | 0 | 0 |

新增指标与上轮主表比较。多个来源可贡献同一线路，分项不可相加。

优质储备 **33** · 等待恢复 **29** · 高度重复 **36**

<details><summary>来源贡献排行 · 7d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 6083 | 43890 |
| CCSH/IPTV@abd09eab | 5023 | 65982 |
| jygldj/dxdszb@2c099366 | 2295 | 2087 |
| luochen1975/2026myvt2@18833056 | 2130 | 45518 |
| aamm308/iptv-playlist@80f1381b | 1701 | 6755 |
| allvinhsw/iptv-live@ab4de58a | 1449 | 31106 |
| hebijunge/tvbox-config@dd362d35 | 1372 | 6344 |
| CCSH/IPTV@98e5b433 | 1349 | 1254 |
| zhongyuan689/20260627iptv@fb8770fe | 1322 | 2777 |
| dong20210702/tv-live-aggregator@f5c9a578 | 1182 | 27177 |

</details>

<details><summary>来源贡献排行 · 30d</summary>

| 来源 | 累计新增频道 | 稳定线路累计 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 6083 | 43890 |
| CCSH/IPTV@abd09eab | 5023 | 65982 |
| jygldj/dxdszb@2c099366 | 2295 | 2087 |
| luochen1975/2026myvt2@18833056 | 2130 | 45518 |
| aamm308/iptv-playlist@80f1381b | 1701 | 6755 |
| allvinhsw/iptv-live@ab4de58a | 1449 | 31106 |
| hebijunge/tvbox-config@dd362d35 | 1372 | 6344 |
| CCSH/IPTV@98e5b433 | 1349 | 1254 |
| zhongyuan689/20260627iptv@fb8770fe | 1322 | 2777 |
| dong20210702/tv-live-aggregator@f5c9a578 | 1182 | 27177 |

</details>

重点频道加测 **37/60** · 连续分片抽检 **77**

短样本疑似异常，供复查 · audio_unseen 1 / black 1 / corrupt 48 / decode_error 20 / no_video 5 / quiet 1 / segment_error 2 / static 20 / timeout 26 / unavailable 1

近 30 天有记录的发布 · 国内有效回传 **5.0% (2/40)** · 准时发布（延迟 <60 秒） **72.5% (29/40)**

| 节点 | 7d | 30d | 隔离线路 |
|---|---:|---:|---:|
| 国内网络优选 | — | — | — |
| 香港优选 | — | — | — |
| 海外网络优选 | 62.9% (1,269,885/2,019,718) | 59.7% (1,618,647/2,712,324) | 114819 |

稳定版仅收录本轮通过、近 7 天至少实测 3 次且通过率 ≥80%、近 30 天通过率 ≥70% 的线路。数据从功能上线开始累积。

Gcore CDN 本轮待核验，建议使用 GitHub Raw。

<details>
<summary>采集统计与备用线路</summary>

URL去重：`252,959` 条 · 去重已测：`91,407` 条 · 未入测队列：`161,552` 条

活跃上游 345/330 · 采集 819,844 · 测活后去重 50,528 · 高码率 26,328 · 节目数 110,000

[M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) · [EPG](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 返回顶部](#top)

<a name="catalog"></a>

## ![频道与地区](docs/dashboard/part-3-zh.svg)

![主表线路分组与语言占比](docs/dashboard/distribution-zh.svg)

左图按主表分组字段计数，右图按语言列表统计。同一频道可有多条线路，国际分组不代表检测节点所在地。

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 国内频道汇总 | 34,539 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) |
| 央视与 CGTN | 3,345 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) |
| 卫视与地方台 | 5,941 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) |
| 其他中文频道 | 25,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) |
| 中文高清与高码率 | 15,724 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) |
| 中文 IPv4 | 34,539 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) |
| 中文 IPv6 全量候选 | 1,571 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) |
| 中文 | 34,541 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) |
| 英语 | 1,828 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) |
| 日语 | 318 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) |
| 韩语 | 295 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) |
| 其他语言 | 8,888 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) |

### IPv6 专区与双栈优选

六类 IPv6 订阅每轮同步发布，0 条表示本轮为空。全量表含未验证候选。新入选线路须通过本轮对应协议的媒体检测，双栈表合并两组结果。无 IPv6 出口时显示未检测。

⚠️ IPv6 连续至少两轮未检测

出口不可用时可沿用上次验证结果，满 24 小时停用。

中文候选频道 / 来源 · 484 / 50 · 全语种实测通过频道 · —

**IPv4** · 225/249 (90.36%) · 近七轮 · 80.56% → 80.8% → 87.3% → 77.87% → 80.56% → 77.47% → 90.36%

**IPv6** · 未检测 · 近七轮 · — → — → — → — → — → — → —

| 订阅 | 线路 | 固定入口 | 当前推荐 | 备用 |
|---|---:|---|---|---|
| 中文 IPv6 优选 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) |
| IPv6 高清 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) |
| IPv6 央视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) |
| IPv6 卫视 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方台 · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) |
| 海外 IPv6（非中文） · 未检测 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) |
| 双栈优选 | 224 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) |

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
| 成人频道（18+） | 1,536 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) |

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
