# streamtv-sources

7×24 小时自动扫描 GitHub 及公开 IPTV 仓库，汇总、测活、筛选、去重并按**语言与国内频道类型**分流打包的自动化订阅源仓库。

> [!NOTE]
> 所有正常订阅源均已严格过滤 18+ 内容；18+ 频道已彻底分离至独立源 `adult.m3u` / `adult.txt`。

---

## 一、全量总表

| 类型 | 国内推荐（jsDelivr GCore） | 国内备用（jsDelivr Fastly） | GitHub Raw 直连 |
| --- | --- | --- | --- |
| **正常频道总表（M3U）** | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u` | `https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u` | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u` |
| **正常频道总表（TXT）** | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt` | `https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt` | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt` |
| **18+ 独立源（M3U）** | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u` | `https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u` | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u` |
| **18+ 独立源（TXT）** | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt` | `https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt` | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt` |

---

## 二、国内源（支持汇整源 + 央视 / 地方 / 三方拆分）

| 分类 | 说明 | 国内推荐（M3U） | TXT 格式 |
| --- | --- | --- | --- |
| **国内汇整源** | 央视 + 卫视 + 地方 + 国内三方 | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt` |
| **央视频道** | CCTV 全套 + CGTN | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt` |
| **地方电视** | 各省卫视 + 省市地方台 | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt` |
| **国内三方源** | 港澳台 / 轮播影视 / 音乐 / 数字台 | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt` |

---

## 三、多语言分类订阅源（国外源优先 GitHub 仓库托管）

| 语言分类 | 说明 | GitHub 仓库直连（海外/代理推荐） | 国内镜像（jsDelivr GCore） |
| --- | --- | --- | --- |
| **中文（zh）** | 华语全量频道 | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u` |
| **英语（en）** | 美/英/加/澳/新闻/电影/体育 | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u` |
| **日语（ja）** | 日本语频道（含 NHK 等） | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u` |
| **韩语（ko）** | 韩国语频道（含 KBS/SBS/MBC 等） | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u` |
| **多语种（multi）** | 法/德/西/俄/印/阿拉伯等其他语种 | `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u` | `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u` |

> 同目录下均提供对应的 `.txt` 格式（将链接末尾 `.m3u` 改为 `.txt` 即可）。

---

## 自动化流程

- **定时扫描**：`.github/workflows/sync-sources.yml` 每 **2 小时** 自动运行一次（7×24h），也支持在 GitHub Actions 页面手动触发。
- **多源聚合与测活**：汇总 `upstream.txt`（含 `iptv-org` 英语/日语/韩语/中文及精选公开源）与 GitHub 自动发现仓库，并发探测流可用性、按 URL 去重、严格隔离 18+，并输出全量、国内拆分及多语言分类订阅。
