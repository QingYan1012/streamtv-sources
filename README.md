# streamtv-sources

7×24 小时自动扫描 GitHub 及公开 IPTV 仓库，汇总、测活、筛选、去重并打包为单一订阅源的自动化仓库。

## 订阅地址（单文件汇总源）

创建并推送到 `QingYan1012/streamtv-sources` 后，可直接在 StreamTV 中订阅以下任一地址（StreamTV 已内置 `raw.githubusercontent.com` → `jsDelivr` 自动镜像回退）：

- **GitHub Raw**：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u`
- **jsDelivr Fastly 镜像（国内推荐）**：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u`
- **jsDelivr CDN 镜像**：`https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u`
- **TXT 格式（兼容 TVBox / 传统壳）**：`https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt`

## 自动化流程

- **定时扫描**：`.github/workflows/sync-sources.yml` 每 **2 小时** 自动运行一次（7×24h），也支持在 GitHub Actions 页面手动点击 `Run workflow`。
- **多源聚合**：
  1. 读取 `upstream.txt` 中的公开 M3U / TXT 订阅源；
  2. 可选通过 GitHub API 自动发现近期活跃更新的 IPTV 仓库列表；
  3. 合并 `seed.m3u` 中的本地精选源；
  4. 并发探测流可用性（HTTP 2xx、非空、M3U8 有效性、MPEG-TS 非纯 `0x1FFF` 空包）；
  5. 按 URL 去重、按频道归一化分组（央视频道 / 卫视频道 / 港澳台 / 其他）、按延迟排序并每台保留最多 4 路最优备用线路，最终打包输出单一 `live.m3u`、`live.txt` 与 `status.json`。
