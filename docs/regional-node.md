# StreamTV 国内检测节点

先使用 Windows。国内电脑和云服务器二选一，同一时刻只运行一个国内节点。脚本不需要主仓库写入权限，不开放入站服务。以下部署命令仅供批准上线后执行。

## 1. 为两个节点配置私有交换仓库

1. 创建单独的 GitHub 私有仓库，例如 OWNER/streamtv-relay，初始化 README，不放代码和其他资料。创建一个标签为 streamtv-node 的普通可更新 Release。不要开启不可变发布。也可以在拥有该私有仓库权限的终端运行以下命令。

   ```sh
   gh release create streamtv-node -R OWNER/streamtv-relay --title "StreamTV data" --notes "Private data exchange"
   ```

2. 为节点和主仓库各准备一枚不同的细粒度 GitHub 令牌。各自只选上述私有交换仓库，授予 Contents 读写权限，设置到期日。不要给令牌主仓库写权限，不要把令牌写入代码、命令行、聊天或版本库。
3. 在主仓库 Settings → Secrets and variables → Actions 配置变量 REGION_REPO（值为 OWNER/streamtv-relay）和密钥 REGION_TOKEN（主仓库侧的交换令牌）。国内节点用自己的令牌。仅将经过审核的代码合入受信任的默认分支。
4. 将完整补丁应用于主仓库对应版本，再按授权发布。脚本与工作流应同时更新。若主仓库已经应用旧版补丁，先合并差异，避免重复应用。补丁以 08dca4b 为基线。
5. 交换文件为 candidates.json.gz 和 domestic.json.gz，更新时覆盖同名附件。候选文件含原始播放地址，可能带临时参数，应限制私有仓库成员。回传文件仅含本轮标识、候选编号、检测指标、时间和清单摘要。节点不下载执行源码。节点与 Actions 须能访问 GitHub API 和 Release 附件。

## 2. Windows 本机

解压整个节点包，保留 scripts 目录。安装 Python 3.12、GitHub CLI 和受支持的 FFmpeg，确保 python、gh 和 ffmpeg 可通过 PATH 找到。在解压目录打开 PowerShell。

```powershell
python --version
gh --version
ffmpeg -version
.\scripts\start-node.ps1 -Repo OWNER/streamtv-relay -Workers 64
```

按提示输入节点令牌。脚本只在当前进程环境中临时使用它，不自动保存凭证或注册开机任务。首次应在交换仓库已有候选文件后启动。加 -Once 可以只检查一次。常驻模式每 90 秒检查一次附件编号，未变化则不重复下载。按 Ctrl+C 停止。电脑需要在准备时段保持唤醒，关机或睡眠期间无法检测。监控页面在成功发布后显示实际检测时间，不提供实时心跳。

使用 Python 直连套接字检测。关闭全局 VPN 或透明代理，确认实际出口位于中国大陆。若 GitHub 访问依赖代理，仅为 GitHub CLI 配置网络。程序不会自行判定真实出口国家。海外标签代表 GitHub 托管运行器的网络，地区可能变化。两个节点共同使用采集端已入队的非成人候选，采集端未入队的地址和部分 IPv6 地址不会传送。

## 3. 云服务器替代本机

优先试用中国内地、普通 BGP、2 核 4 GiB 的 Ubuntu 24.04 LTS 实例。先验证能访问交换仓库并下载附件。不要把云机房结果当作家庭宽带结果。若需要原生 IPv6，另选支持公网 IPv6 的实例与网络。无需为检测程序开放入站端口，管理入口仅对管理员开放。确认供应商允许计划中的合法媒体可用性检测，控制并发及流量，初期可把服务命令改为 --workers 32。

将节点包解压到服务器的临时工作目录。以下命令面向全新主机，使用已有服务器前请先备份同名文件。

```sh
sudo apt-get update
sudo apt-get install -y python3 gh ffmpeg ca-certificates
sudo useradd --system --user-group --home-dir /var/lib/streamtv --shell /usr/sbin/nologin streamtv
sudo install -d /opt/streamtv/scripts
sudo install -m 0644 scripts/*.py /opt/streamtv/scripts/
sudo install -m 0644 scripts/streamtv-node.service /etc/systemd/system/
sudo install -m 0600 /dev/null /etc/streamtv-node.env
sudoedit /etc/streamtv-node.env
```

在受保护的环境文件中填写以下两行，替换占位符。

```ini
REGION_REPO=OWNER/streamtv-relay
REGION_TOKEN=REPLACE_LOCALLY
```

切换前停止 Windows 节点。检查本机 gh 版本支持 gh release download、gh release upload --clobber 和 gh api --jq。

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now streamtv-node
sudo journalctl -u streamtv-node -f
```

回退时运行 sudo systemctl disable --now streamtv-node，再启动 Windows 节点。若环境不再使用，撤销相应令牌。

## 4. 验收与运行边界

北京时间 01:52、07:52、13:52、19:52 计划开始准备。目标发布时刻为 03:37、09:37、15:37、21:37。任务排队、网络和 CDN 缓存可能造成延迟。准备任务上限 45 分钟，发布任务单独等待目标时间，等待占用运行器时间。国内检测最多约 25 分钟，协调器从启动起等待本轮结果最多约 39 分钟，单次传输可能略超时。网络错误时，交换操作在 65 秒内最多尝试三次，原始候选清单不会因重试重新生成。准备窗口内由主任务与巡检任务多次检查，执行中的任务不会被取消，已完成的轮次会跳过。首次没有国内结果时只发布海外包。国内缺席或通过数跌至上次一半以下时保留已有国内和双区数据，监控标为沿用上轮。不同步修改现有 live 订阅。

核对 status.json 的 regions.domestic 和 regions.overseas。state 为 ready 表示该轮结果已采用，stale 表示沿用上轮，unavailable 表示从未取得可发布结果。checked 与 passed 统计实际入测和通过的普通地址，非全部采集数。每区最多再抽 100 条用 FFmpeg 解码 3 帧，sample 作为诊断，不表示逐条完整解码。高码率或高清判定沿用仓库规则。每区的订阅都可能含国内外节目，地区表示检测网络。

| 文件名（位于 playlists/） | 规则 |
|---|---|
| domestic | 国内节点优选 |
| overseas | 海外运行器优选 |
| global | 同一轮同一候选地址在两端均通过，按较慢一端延迟排序 |
| domestic_hq | 国内通过的高清或高码率线路 |
| overseas_hq | 海外通过的高清或高码率线路 |

每个文件均生成 .m3u 和 .txt。首轮未发布前没有有效的新订阅链接。可在门户「核心分类与双栈订阅包」复制地址。

参考 [GitHub CLI 上传附件](https://cli.github.com/manual/gh_release_upload)、[GitHub CLI 下载附件](https://cli.github.com/manual/gh_release_download)、[GitHub 附件 API 权限](https://docs.github.com/en/rest/releases/assets)、[阿里云实例规格](https://help.aliyun.com/zh/simple-application-server/product-overview/instance-families/) 和 [网络限制](https://help.aliyun.com/zh/simple-application-server/product-overview/limits)。

## 5. 看板与发布记录

每轮发布时根据主订阅和 status.json 生成四种语言的本地图表。节点检测覆盖率按本轮实测数除以分配给该节点的候选数计算。沿用旧结果时会保留原检测时间。数据时效为发布时间减去上次成功检测时间，不是实时心跳。

最近七次记录按可核验的正式快照比较主表 URL。临时参数变化也算一次移除和一次新增。历史窗口保留最近 30 个北京时间自然日。早期历史从可用提交回填，无法核对的日期不补值。

二维码直接编码正式的 M3U 地址。日常更新不需要额外依赖。如迁移仓库，先核对 scripts/subscription_qr.py 中的 BASE 和 scripts/readme_stats.py 中的 CDN，再安装 segno==1.6.6 并运行 python scripts/subscription_qr.py。发布前请重新扫码验证。验证分支会隐藏指向正式环境的二维码。


## 运行与故障判断

- Windows 用户任务在登录后运行，每 5 分钟检查一次。进程使用互斥锁防止重复检测。用户未登录、关机或休眠时无法保障回传。需要全天运行时请使用持续在线的独立主机。
- 国内节点最多 32 并发，默认超时 4 秒。海外默认 256 并发，超时 3 秒。异常批次降至一半并发，抽取失败线路以 6 秒超时再测。异常按 DNS、连接、超时、HTTP、空响应、主机跳过和媒体校验等分类。海外失败统计包含独立分区，初测失败可在重试中恢复。
- 主表复测从本轮发布地址等距抽取最多 100 条。海外解码从主表抽取，国内解码从本机优选候选抽取。HLS 有多个媒体分片时检查相邻分片，FFmpeg 至少输出三帧才通过。抽样受时间和字节限制，不能代表整场播放。
- 节点按普通线路保存最近 30 天最多 128 批次的检测记录，未测不计失败。海外连续三次失败的线路分四组轮换复检。优先安排央视、卫视和地方台，分散同频道的主机。上游按历史通过率调整保留优先级。
- 仅当国内及海外都回传有效数据时刷新双区列表。状态为 stale 时保留上次产物。新增 domestic_stable、overseas_stable、global_stable，提供 M3U 与 TXT。双区稳定版要求两地分别达标。样本不足时暂无可订阅内容。
- 发布时间保持北京时间 03:37、09:37、15:37、21:37。临近发布时间预留打包时间，错过准备窗口时按补发处理。GitHub 排队或节点断网仍可能带来延迟。发布延迟按写入发布时间和目标时间之差计算。


## 漏发补偿和订阅校验

北京时间 03:37、09:37、15:37、21:37 为目标发布时间。提前 105 分钟开放准备窗口。独立巡检工作流在窗口前待命，另于每小时第 14、44 分钟检查。当主任务空闲且本轮仍未发布时，巡检请求执行主工作流。两者都依赖 GitHub Actions，调度拥堵时可能延迟。补发采用最近一个有效发布窗口，过期任务不覆盖新版。

完成海外复测后查询本轮候选附件的下载次数。如果仍为零，最多再等待 65 秒。查询失败时正常轮次仍按原预算等待。下载计数可能延迟，未领取告警只表示未观察到下载。下一轮继续发送候选，已暂停的本机任务不会被远程启动。

发布后按文件 SHA-256 比较本轮与上轮内容，只刷新发生变化的路径。首次没有历史摘要时建立基线。刷新返回值单独记录，只有下载并核对内容后才能判定同步。GitHub 中保留当轮正式发布提交，后续报告只更新报告提交。固定 SHA 仅适合当轮下载。

五路检测记录校验时间、内容一致性、请求耗时和响应头 Age。Age 缺失时留空，不能据此推断源文件发布时间。已失败的路径需连续两次通过后恢复推荐。主任务发布完成后由独立任务按发布时间后 5、15、30、60 分钟请求复查，错过的检查点合并，之后由非发布轮次每隔至少一小时补查。队列延迟可能推后检查。运行器待命会占用 Actions 时间。最近 30 天摘要存放在 docs/dashboard/mirror-history.json。面板的失败次数按单个文件连续失败的最大值统计。

## 固定订阅与镜像选择

建议在播放器中一次性导入 [固定主表](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)。固定入口由 GitHub Pages 直接提供文件，无需播放器执行脚本。路径在原文件名之前加上 `smart/`，例如 `smart/playlists/overseas.txt` 或 `smart/epg.xml.gz`。每次门户成功部署时从正式产物重建，M3U 中的刷新地址与仓库节目单指向固定入口，频道播放地址保持原样。Pages 自身不可用时，请从仓库首页复制当前推荐直链。

四语 README、快捷链接和推荐二维码分别按 M3U、TXT 和节目单选择镜像。Gcore 与发布文件一致时优先使用。内容不符时先用 GitHub Raw，依次尝试校验通过的 Fastly、jsDelivr 主域名、Gcore 固定 SHA 和 Pages。没有当前轮次结果时暂用 Raw。主任务在非发布时段复查未同步的文件，确认恢复后更新推荐链接。播放器中已经保存的第三方直链不会自行变更。

门户自动模式按 routes.json 的文件摘要校验当前加载的播放列表，在请求失败、超时或摘要不一致时尝试下一条线路。手动选择仍可用。备用镜像的校验只反映检查节点当时的结果。
