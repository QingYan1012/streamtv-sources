# streamtv-sources

🌐 **语言 / Language**：[🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

🖥️ **在线可视化频道监控 · 31 省分省订阅 · 扫码推源 · M3U ⇄ TXT 转换工具箱**：**[https://qingyan1012.github.io/streamtv-sources/](https://qingyan1012.github.io/streamtv-sources/)**

7×24 小时每 6 小时定期全网搜寻 **GitHub / GitLab / Codeberg / Gist 公开仓库与全网公开直播源 / TVBox 配置 / 导航索引页**，经异步 2-Hop 媒体段测活、筛选、去重并按**语言与国内频道类型**分流打包的开源自动化仓库。

> [!IMPORTANT]
> **免责声明与开源协议**：
> - 本仓库所有资料、订阅地址及频道内容均收集整理自互联网公开资源，仅供个人学习交流与测试研究使用，严禁用于任何商业用途。
> - 本项目不存储、不托管任何音视频流媒体文件；如有内容涉及侵权，请联系 **chuxinbengui@gmail.com**，核实后将第一时间删除。
> - 本仓库全部脚本与配置基于 **MIT License** 开源。

<!-- STATS_START -->
## 可用订阅源数量汇总

> 最近更新：`2026-12-20 06:04 UTC+8`（`2026-12-19 22:04 UTC`） ｜ 活跃上游：`317/327` 个 ｜ 原始采集：`731,240` 条 ｜ URL去重：`204,041` 条 ｜ 去重已测：`78,000` 条 ｜ 未入测队列：`126,041` 条 ｜ 测活通过：`33,151` 条 ｜ 高码率优选：`17,152` 条（央视高码 `1,981` 条）

| 分类 | 文件 | 可用源数量 | 说明 |
| :--- | :--- | ---: | :--- |
| 🌐 正常频道总表 | `live.m3u` / `live.txt` | **26,041** | 去重频道 `14,322` 个（高码率优先排序，已过滤 18+） |
| ⚡ 电视盒子秒开精选 | `playlists/cn_lite.m3u` / `cn_lite.txt` | **1,298** | 国民核心台模板定序（央视+34省卫视+精选港澳台） |
| 🇨🇳 中文 / 国内汇整 | `playlists/zh.m3u` / `cn.m3u` | **20,105** | 央视 + 地方 + 国内三方（含 31 省分省子表 `provinces/`） |
| 🇨🇳 国内高码率精选 | `playlists/cn_hq.m3u` / `cn_hq.txt` | **11,339** | 4K / 1080P / 50fps / ≥2.5Mbps（SPS 比特流真分辨率校验） |
| 🇨🇳 国内纯 IPv4 源 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **20,104** | 剔除纯 IPv6 与海外受限域名 |
| 🚀 国内纯 IPv6 高速源 | `playlists/cn_ipv6.m3u` / `cn_ipv6.txt` | **1,559** | 宽带/教育网/5G 原生 IPv6 骨干直连专享 |
| 🇨🇳 央视频道 | `playlists/cn_cctv.m3u` | **2,734** | CCTV 全套 + 4K/8K + CGTN（高码率置顶：`1,981` 条） |
| 🇨🇳 地方电视 | `playlists/cn_local.m3u` | **3,281** | 各省卫视 + 省市地方台 |
| 🇨🇳 国内三方源 | `playlists/cn_third.m3u` | **14,089** | 港澳台 / 轮播影视 / 音乐 / 数字台 |
| 🇺🇸 英语 | `playlists/en.m3u` | **1,071** | 海外英语频道 |
| 🇯🇵 日语 | `playlists/ja.m3u` | **144** | 日本语频道 |
| 🇰🇷 韩语 | `playlists/ko.m3u` | **272** | 韩国语频道 |
| 🌐 其他多语种 | `playlists/multi.m3u` | **4,449** | 其他语种及国际频道 |
| 📅 EPG 电子节目单 | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | 全网自动搜寻 `43` 个有效源 · 覆盖 `1,299` 个频道 |
| 🔞 18+ 独立源 | `adult.m3u` / `adult.txt` | **5,006** | 去重频道 `4,974` 个（单独隔离） |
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

## 二、国内源（秒开精选 + 汇整源 + 双栈 + 31 省分省拆分）

### ⚡ 电视盒子秒开精选（`cn_lite`：央视 + 34 省卫视 + 精选港澳台模板定序，零杂台）
- ⚡ 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u`
- ⚡ 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt`

### 🇨🇳 国内汇整源（央视 + 卫视 + 地方 + 国内三方）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u`

### 🇨🇳 国内高码率精选源（4K / 1080P / 50fps / ≥2.5Mbps 央视与卫视）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u`

### 🇨🇳 国内纯 IPv4 汇整源（无 IPv6 环境专享）
- 🇨🇳 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u`
- 🇨🇳 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt`
- 🇨🇳 GitHub 直连（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u`

### 🚀 国内纯 IPv6 高速源（家庭宽带 / 5G / 教育网骨干直连专享）
- 🚀 国内推荐（M3U）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u`
- 🚀 国内推荐（TXT）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt`

### 🗺️ 全国 31 省市独立分省源（`playlists/provinces/<省份拼音>.m3u` / `.txt`）
- 📍 示例（广东）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u`
- 📍 示例（浙江）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u`
- 📍 示例（北京 / 上海 / 江苏 / 山东 / 四川 / 湖南 / 湖北 ... 全 31 省）：可在 [在线监控门户](https://qingyan1012.github.io/streamtv-sources/) 一键检索与扫码复制。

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

## 四、EPG 电子节目单全网聚合源

- 📅 国内推荐（jsDelivr GCore XMLTV.gz）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz`
- 📅 国内备用（jsDelivr Fastly XMLTV.gz）：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz`
- 📅 海外直连（GitHub Raw XMLTV.gz）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz`
- 📅 全网自动收录 EPG 上游清单：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt`

---

## 五、7×24h 定期全网公开库、直播源与 EPG 搜寻机制

本仓库通过 GitHub Actions 每 **6 小时**（`23 */6 * * *`）自动执行全网公开源及 EPG 节目单搜寻与存活淘汰闭环：
1. **多代码托管平台公开库扫描**：并发检索 **GitHub**（仓库最新更新 + 高星双榜、代码内容搜索、Topics 专题）、**GitLab 公共项目 API**、**Codeberg 开源仓库 API** 及 **GitHub Public Gists** 中的 `.m3u` / `.m3u8` / `.txt`、TVBox `lives`/`epg` JSON 配置及 `.xml` / `.xml.gz` 节目单。
2. **全网搜索引擎与公开导航页历寻**：并发查询 Bing RSS 与 DuckDuckGo 搜索结果，深度遍历 `index_pages.txt` 中的公开直播源导航站，并自动从全部上游 M3U 头部提取 `x-tvg-url` / `url-tvg` 节目单节点。
3. **2-Hop 实流与 XMLTV 核验及优胜劣汰**：新发现的直播源须通过真实 MPEG-TS / fMP4 媒体分片抽检写入 `upstream.txt`（择优保留前 **300 个**高产公开源）；新发现的 EPG 源须通过有效 `<programme>` 节目块核验写入 `epg_upstream.txt`，并按在播频道优先去重合并打包为 `epg.xml.gz`，连续 2 轮失效自动剔除。

---

## 🐳 Docker 部署

本仓库支持用 Docker 自托管订阅文件和在线门户。镜像使用 Nginx 提供与 GitHub Pages 相同的静态内容：门户首页、`live.m3u` / `live.txt`、分类订阅、31 省分省源和 `epg.xml.gz`。

需要本机已安装 Docker，以及 Docker Compose。

```bash
git clone https://github.com/QingYan1012/streamtv-sources.git
cd streamtv-sources
docker compose up -d --build
```

启动后访问：

| 用途 | 地址 |
| :--- | :--- |
| 在线门户 | http://localhost:8080/ |
| 全量订阅 | http://localhost:8080/live.m3u |
| 电视盒子秒开精选 | http://localhost:8080/playlists/cn_lite.m3u |
| EPG 节目单 | http://localhost:8080/epg.xml.gz |

门户在 `localhost`、局域网地址或自有域名下打开时，会默认使用「本地 / Docker 同源」，直接读取这个容器里的文件。GitHub Pages 上的默认线路不变。

如果 8080 端口已被占用，把 `docker-compose.yml` 里的 `"8080:80"` 改成其他宿主机端口，例如 `"18080:80"`。

停止服务：

```bash
docker compose down
```

### 🤖 支持 AI Agent 一键部署

可以把下面的提示词整段复制，发给 Cursor、ChatGPT、Gemini、Claude 等 AI Agent，由它完成 Docker 部署并回报访问地址。

**一键部署提示词（整段复制）：**

```text
请帮我用 Docker 一键部署这个仓库的订阅源和在线门户。

仓库：https://github.com/QingYan1012/streamtv-sources

请按仓库里的 Docker 文件操作，不要改仓库可见性，也不要改订阅内容：
1. 克隆 https://github.com/QingYan1012/streamtv-sources.git ，进入 streamtv-sources。
2. 确认本机已安装 Docker 和 Docker Compose。如果没有安装，先告诉我缺什么，不要擅自改系统以外的无关配置。
3. 在仓库根目录执行：docker compose up -d --build
4. 如果 8080 端口已被占用，改用空闲端口，并告诉我实际端口。
5. 验证下面地址可以打开：
   - http://localhost:8080/
   - http://localhost:8080/live.m3u
   - http://localhost:8080/playlists/cn_lite.m3u
   - http://localhost:8080/epg.xml.gz
6. 打开门户后，确认加速线路是「本地 / Docker 同源」，页面能列出频道。
7. 最后告诉我：容器是否在运行、实际访问地址、上述文件是否返回成功，以及停止命令 docker compose down。
```

---

## 开源许可

本项目采用 [MIT License](LICENSE) 开源。
