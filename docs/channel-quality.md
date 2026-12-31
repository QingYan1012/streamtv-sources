# 频道质量与多线路订阅

[在线监控和导出](https://qingyan1012.github.io/streamtv-sources/) · [策略参数](../sources/quality.json) · [发布数据](../status.json)

每次正式发布从同一份通过测活的公开主表生成以下订阅。长期订阅请用 README 对应的 Pages 固定入口，首次生成前没有可用文件。空表表示本轮没有符合条件的样本。

| 文件名（M3U 和 TXT） | 规则 |
|---|---|
| `best_one` | 每个频道版本按评分、延迟和地址排序，选第一条 |
| `best_three` | 每个频道版本最多三个不同主机名，每主机取一条 |
| `multi_host` | 至少两个可选主机才收录，最多三个。同一 CDN 的不同域名仍可能共用基础设施 |
| `ultra_stable` | 稳定性记录最近至少 7 次观测连续成功 |
| `low_latency` | 响应不超过 1 秒，且达到 B 级、通过深度验证或连续成功至少 3 次 |
| `verified_hd` / `verified_4k` | 视频解码成功，FFprobe 测得高度分别至少 1080 / 2160 像素 |
| `tv_compatible` | 实测 H.264，AAC、MP2 或 MP3 音频，视频不高于 1080p |
| `low_bandwidth` | 解码通过且视频码率或完整分片估算值不超过 1800 kbps |
| `epg_verified` | 频道 ID 与本轮 XMLTV 含节目的频道匹配。节目是否覆盖当前时段需查看节目表 |
| `official` | 原始地址与首个请求最终地址的主机均在人工维护的官方域名清单内 |
| `new_verified` | 上轮没有同名频道，且本轮通过深度抽样 |

## 如何解读数据

- 主表 M3U 的 `x-q` 用竖线分隔版本号、分数、等级、连续次数、节目单、主机数、来源、延迟、省市、运营商、编码、实测高度、国家、异常和补充频道 ID。尾部空值省略。媒体通过占 25 分，连续成功 25 分，实测画质 15 分，响应时间 10 分，多点解码 10 分，主机冗余、节目单、来源质量各 5 分。S+、S、A、B、C 的下限依次为 95、90、80、70、60。没有抽样证据时相应项目不加分。
- 质量订阅排除广告、成人、纯音频和抽样失败或画面异常的线路。一次静帧提示只暂停推荐，重复异常按指纹复核。已知广告画面可在 `blocked_frames` 配置末帧 32×18 灰度像素的 SHA-256。系统不做全量 OCR，不能保证识别所有视频内嵌广告。
- 使用 [iptv-org 频道目录](https://iptv-org.github.io/api/channels.json) 的 ID、唯一别名、国家和成人标记。目录下载失败可沿用七天内的缓存，仍无法读取则采用本地 XMLTV。同名冲突不自动选择，多版本不强行改写。台标仅在同一频道身份内补缺。
- [Collect-IPTV](https://github.com/zilong7728/Collect-IPTV) 两个文件平时主备取用，每 28 轮同时读取。按 [CHINA-IPTV](https://github.com/xisohi/CHINA-IPTV) 的单播目录轮换观察，每两轮取 8 份，沿用连续两轮至少 10 个样本、通过率至少 50% 等准入条件。地区与运营商为目录或标签推断，不代表从对应网络验证通过。
- 参考 [Guovin/iptv-api](https://github.com/Guovin/iptv-api) 的参数化筛选、[IPTVChecker](https://github.com/kristofferR/IPTVChecker) 的媒体核验、[OwnTV](https://github.com/ahXN00/OwnTV) 的兼容性思路和 [akiralereal/iptv](https://github.com/akiralereal/iptv) 的来源编排。未部署这些服务。播放设备的真实切换能力由客户端决定。

## 时间预算和故障排查

新增深度抽样在正式准备阶段运行，默认最多 48 条，预算 35 秒并受原测活截止时间限制。若时间不足，跳过抽样。FFmpeg、FFprobe 仅读取内存里的有限媒体片段。没有实测结果时不以频道标题或上游分辨率代替。在线导出仅包含当前加载列表中符合筛选条件的条目，建议使用主表 M3U。

查看 `status.json` 中的 `performance.contributions.quality`。其中 `deep` 记录解码、疑似异常与编码，`trend` 按轮保存近 30 天指标。缺席和回归按公开主表中频道名称变化计算，可能受到更名和上游变动影响。未检测、疑似限制、授权失败和实际媒体失败分开解读。
