# 香港独立检测节点

默认关闭。仓库更新不会安装服务或启动本机任务。香港出口只反映该机房网络，不能用于推断内地运营商可用性。

## 规划

建议先按月试用腾讯云轻量应用服务器中国香港 Linux 锐驰型，2 核 4 GB、60 GB SSD、峰值 200 Mbps。参见[官方香港价格表](https://cloud.tencent.com/document/product/1207/73452)。峰值带宽不保证持续吞吐。用 Ubuntu 24.04 LTS，关闭代理和公网应用端口，只允许管理 IP 使用 SSH 密钥登录。保留 DNS、时间同步、GitHub 和合法媒体访问所需的出站连接。限制访问云元数据与私网，核实云商使用条款、出口地区和流量告警。

## 以后启用

1. 在香港主机上下载并核对经过审核的仓库版本。在仓库根目录执行 `bash scripts/install-hongkong.sh` 仅检查安装文件。安装器仅适用于新主机，遇到已有配置会停止。
2. 为香港节点单独创建有期限的 fine-grained token。只授权私有 `QingYan1012/streamtv-relay` 的 Contents 读写与默认 Metadata 读取。确认已有 `streamtv-node` Release。两个节点共用私有交换仓库，文件按地区分开，令牌权限覆盖整个交换仓库，不能限制到单个文件。
3. 获准部署后，在香港主机交互执行 `sudo bash scripts/install-hongkong.sh --install`。按提示输入令牌，避免放进命令行、聊天、仓库或日志。服务以 systemd 动态用户运行，令牌保存在 root 专用的 `/etc/streamtv-hk.env`。
4. 确认服务正常后，才在主仓库 Settings → Secrets and variables → Actions → Variables 设置 `HK_NODE_ENABLED=true`。这一步只影响后续批次。保留现有 REGION_REPO、REGION_TOKEN 和发布时间。无需调整 Windows 任务。

## 首轮验收

- 用 `sudo journalctl -u streamtv-hk -n 60 --no-pager` 核对批次。节点每 35 秒轮询，共享去重后的候选，默认 24 并发。只回传索引和测量数据到 `hongkong.json.gz`。发布端校验地区、批次、摘要、时效和样本范围。缺失或通过量低于上次一半时保留历史结果。
- 在 [状态文件](../status.json) 核对 `regions.hongkong` 的时间、实测量、通过率、抽样解码和跨区通过量。对照三轮的覆盖率、超时和 CPU 再调并发。跨区通过只在相同音视频与延迟档位内优先。三地通过率按各自实测集合计算，抽样解码无法保证持续流畅。
- [订阅页面](https://qingyan1012.github.io/streamtv-sources/) 仅展示非空包。香港优选、高清、稳定和香港与海外同轮交集分别使用 `hongkong`、`hongkong_hq`、`hongkong_stable`、`hongkong_global`。固定路径为 `smart/playlists/<名称>.m3u` 或 `.txt`。稳定版要求本轮通过、近 7 天至少 3 次检测且通过率 ≥80%、近 30 天 ≥70%。原 `global` 仍指内地与海外。
- 复查报告发生变化后直接调用 Pages 发布，并在 5 分钟内核对线上路由清单。门户会优先采用时间更新的 Raw 报告。播放器的固定地址仍依赖 Pages 成功部署。

## 暂停与退役

将 `HK_NODE_ENABLED` 设为 `false`，在香港服务器运行 `sudo systemctl disable --now streamtv-hk`。退役时撤销香港专用令牌。已有产物保留上次检测时间。
