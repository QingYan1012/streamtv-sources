# Docker 部署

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
