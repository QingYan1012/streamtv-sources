# streamtv-sources

🌐 **语言 / Language**：[🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

7×24 小时自动扫描 GitHub 及公开 IPTV 仓库，汇总、测活、筛选、去重并按**语言与国内频道类型**分流打包的开源自动化仓库。

> [!IMPORTANT]
> **免责声明与开源协议**：
> - 本仓库所有资料、订阅地址及频道内容均收集整理自互联网公开资源，仅供个人学习交流与测试研究使用，严禁用于任何商业用途。
> - 本项目不存储、不托管任何音视频流媒体文件；如有内容涉及侵权，请联系 **chuxinbengui@gmail.com**，核实后将第一时间删除。
> - 本仓库全部脚本与配置基于 **MIT License** 开源。

<!-- STATS_START -->
## 可用订阅源数量汇总

> 最近更新：`2026-12-01 08:35 UTC` ｜ 本轮扫描：`92,232` 条 ｜ 测活通过：`46,795` 条

| 分类 | 文件 | 可用源数量 | 说明 |
| :--- | :--- | ---: | :--- |
| 🌐 正常频道总表 | `live.m3u` / `live.txt` | **25,547** | 去重频道 `18,953` 个（已过滤 18+） |
| 🇨🇳 中文 / 国内汇整 | `playlists/zh.m3u` / `cn.m3u` | **16,277** | 央视 + 地方 + 国内三方 |
| 🇨🇳 央视频道 | `playlists/cn_cctv.m3u` | **585** | CCTV 全套 + CGTN |
| 🇨🇳 地方电视 | `playlists/cn_local.m3u` | **1,380** | 各省卫视 + 省市地方台 |
| 🇨🇳 国内三方源 | `playlists/cn_third.m3u` | **14,312** | 港澳台 / 轮播影视 / 音乐 / 数字台 |
| 🇺🇸 英语 | `playlists/en.m3u` | **4,505** | 海外英语频道 |
| 🇯🇵 日语 | `playlists/ja.m3u` | **848** | 日本语频道 |
| 🇰🇷 韩语 | `playlists/ko.m3u` | **109** | 韩国语频道 |
| 🌐 其他多语种 | `playlists/multi.m3u` | **3,808** | 其他语种及国际频道 |
| 🔞 18+ 独立源 | `adult.m3u` / `adult.txt` | **20,498** | 去重频道 `20,301` 个（单独隔离） |
<!-- STATS_END -->

---

## 一、全量总表

### 🌐 正常频道总表（已严格过滤 18+ 内容）
- 🌐 国内推荐（jsDelivr GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u`
- 🌐 国内备用（jsDelivr Fastly M3U）：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u`
- 🌐 海外直连（GitHub Raw M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u`
- 🌐 国内推荐（TXT 格式）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt`
- 🌐 国内备用（TXT 格式）：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt`
- 🌐 海外直连（TXT 格式）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt`

### 🔞 18+ 独立订阅源（按需单独订阅）
- 🔞 国内推荐（M3U 格式）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u`
- 🔞 国内备用（M3U 格式）：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u`
- 🔞 海外直连（M3U 格式）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u`
- 🔞 国内推荐（TXT 格式）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt`

---

## 二、国内源（汇整源 + 央视 / 地方 / 三方拆分）

### 🇨🇳 国内汇整源（央视 + 卫视 + 地方 + 国内三方）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u`

### 🇨🇳 央视频道（CCTV 全套 + CGTN）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u`

### 🇨🇳 地方电视（各省卫视 + 省市地方台）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u`

### 🇨🇳 国内三方源（港澳台 / 轮播影视 / 音乐 / 数字台）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u`

---

## 三、多语言分类订阅源（国外源优先 GitHub 仓库托管）

### 🇨🇳 中文（zh）
- 🇨🇳 GitHub 仓库直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u`
- 🇨🇳 国内镜像（GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u`
- 🇨🇳 TXT 格式：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt`

### 🇺🇸 英语（en）
- 🇺🇸 GitHub 仓库直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u`
- 🇺🇸 国内镜像（GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u`
- 🇺🇸 TXT 格式：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt`

### 🇯🇵 日语（ja）
- 🇯🇵 GitHub 仓库直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u`
- 🇯🇵 国内镜像（GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u`
- 🇯🇵 TXT 格式：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt`

### 🇰🇷 韩语（ko）
- 🇰🇷 GitHub 仓库直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u`
- 🇰🇷 国内镜像（GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u`
- 🇰🇷 TXT 格式：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt`

### 🌐 其他多语种（multi）
- 🌐 GitHub 仓库直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u`
- 🌐 国内镜像（GCore M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u`
- 🌐 TXT 格式：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt`

---

## 开源许可

本项目采用 [MIT License](LICENSE) 开源。
