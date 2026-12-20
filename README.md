<h1 align="center">StreamTV</h1>
<p align="center">全球直播源与电子节目单</p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE)

[在线监控与扫码](https://qingyan1012.github.io/streamtv-sources/)　·　[快速订阅](#subscribe)　·　[检测结果](#health)　·　[频道分类](#catalog)　·　[部署指南](#setup)　·　[更新记录](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<a name="subscribe"></a>

## 快速订阅

更新于 **2026-12-20 18:19** (UTC+8)　·　**14,130** 个频道　·　**25,054** 条线路

复制 M3U 链接到播放器的「网络订阅」。电视盒子也可选 TXT。CDN 更新较慢时试用 GitHub Raw。

| 订阅 | 线路 | CDN | GitHub Raw |
|---|---:|---|---|
| 电视盒子精选 | 1,291 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 全部频道 | 25,054 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |

*待发布 · 国内网络优选 / 海外网络优选 / 双区通用 / 国内高清 / 海外高清*

按网络选订阅，按语言选分类。双区通用仅收录同轮两端都通过的地址。

<a name="health"></a>

## 节点检测

| 节点 | 状态 | 通过 / 实测 | 探测通过率 | 解码抽测 | 检测时间 (UTC+8) |
|---|---|---:|---:|---:|---|
| 国内 | ⚪ 暂无结果 | — | — | — | — |
| 海外 | ⚪ 暂无结果 | — | — | — | — |

节点会检查线路能否返回媒体数据，再用 FFmpeg 抽测部分线路能否解出三帧。横线表示暂无数据，黄色表示沿用上轮结果。

<details>
<summary>采集统计与备用线路</summary>

URL去重：`204,530` 条 · 去重已测：`78,000` 条 · 未入测队列：`126,530` 条

活跃上游 319/327 · 采集 739,748 · 测活后去重 31,564 · 高码率 17,095 · 节目数 110,000

Fastly · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

<a name="catalog"></a>

## 频道分类

| 订阅 | 线路 | CDN | GitHub Raw |
|---|---:|---|---|
| 国内频道汇总 | 19,213 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| 央视与 CGTN | 2,838 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 卫视与地方台 | 3,247 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| 其他中文频道 | 13,128 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 中文高清与高码率 | 11,343 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 中文 IPv4 | 19,213 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 中文 IPv6 | 1,564 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 中文 | 19,214 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 英语 | 1,053 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 日语 | 109 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 韩语 | 277 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| 其他语言 | 4,401 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

<details>
<summary>按省份订阅 · 31 (M3U / TXT)</summary>

- [安徽 · anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt)
- [北京 · beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt)
- [重庆 · chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt)
- [福建 · fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt)
- [甘肃 · gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt)
- [广东 · guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt)
- [广西 · guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt)
- [贵州 · guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt)
- [海南 · hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt)
- [河北 · hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt)
- [黑龙江 · heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt)
- [河南 · henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt)
- [湖北 · hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt)
- [湖南 · hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt)
- [江苏 · jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt)
- [江西 · jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt)
- [吉林 · jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt)
- [辽宁 · liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt)
- [内蒙古 · neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt)
- [宁夏 · ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt)
- [青海 · qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt)
- [陕西 · shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt)
- [山东 · shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt)
- [上海 · shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt)
- [山西 · shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt)
- [四川 · sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt)
- [天津 · tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt)
- [新疆 · xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt)
- [西藏 · xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt)
- [云南 · yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt)
- [浙江 · zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt)

</details>

<details>
<summary>🔞 成人频道（18+）</summary>

| 订阅 | 线路 | CDN | GitHub Raw |
|---|---:|---|---|
| 成人频道（18+） | 4,996 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

</details>
<!-- STATS_END -->

## 电子节目单 · EPG

在播放器的节目单设置中粘贴下方 XMLTV 地址。使用 M3U 时，支持自动读取的播放器会从文件头加载节目单。

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [节目单来源](epg_upstream.txt)

## 更新与检测

每天四轮，以下均为北京时间（UTC+8）。采集提前一小时启动。排队、网络异常或缓存可能推迟可见时间。

| 阶段 | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 开始采集 | 02:37 | 08:37 | 14:37 | 20:37 |
| 计划发布 | 03:37 | 09:37 | 15:37 | 21:37 |

<details>
<summary>双节点如何筛选线路</summary>

```mermaid
flowchart TD
    A["采集并去重"] --> B["国内节点"]
    A --> C["GitHub Actions"]
    B --> D["domestic / domestic_hq"]
    C --> E["overseas / overseas_hq"]
    B --> F["global"]
    C --> F
```

从公开仓库、索引页和上游列表采集地址。两端独立检查媒体分片，按延迟和近期稳定性选择线路。国内节点缺席时，保留已有国内与双区订阅。首次没有结果时不显示对应链接。

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

</details>

<a name="setup"></a>

## 部署与常见问题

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

1. 黑屏时换同一频道的备用线路。网络不支持 IPv6 时，优先试用中文 IPv4 订阅。
2. 卡顿时切换到普通画质或电视盒子精选。探测通过不保证在所有地区都能持续播放。
3. 列表未更新时，先检查节点时间，再刷新播放器缓存或换用 GitHub Raw。

</details>

---

> [!IMPORTANT]
> **免责声明与开源协议**：
> - 本仓库所有资料、订阅地址及频道内容均收集整理自互联网公开资源，仅供个人学习交流与测试研究使用，严禁用于任何商业用途。
> - 本项目不存储、不托管任何音视频流媒体文件；如有内容涉及侵权，请联系 **chuxinbengui@gmail.com**，核实后将第一时间删除。
> - 本仓库全部脚本与配置基于 **[MIT License](LICENSE)** 开源。
