# streamtv-sources

🌐 **言語 / Language**：[🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

GitHub および公開 IPTV リポジトリを 24 時間自動スキャン・疎通確認・重複排除し、**言語別・中国国内カテゴリ別**にパッケージ化するオープンソースリポジトリです。

> [!IMPORTANT]
> **免責事項・ライセンス**：
> - 本リポジトリの情報はすべてインターネット上の公開リソースから収集したものであり、学習・研究・テスト目的に限ります（商用利用禁止）。
> - ストリームデータは一切保存していません。著作権に関する削除要請は **chuxinbengui@gmail.com** までご連絡ください。
> - **MIT License** の下で公開されています。

<!-- STATS_START -->
## 利用可能ソース数サマリー

> 最終更新：`2026-12-04 11:21 UTC`（`2026-12-04 19:21 UTC+8`） ｜ 有効取得元：`126/134` ｜ 収集：`234,001` ｜ スキャン：`60,376` ｜ 疎通確認済：`26,872` ｜ 高ビットレート：`14,819`

| カテゴリ | ファイル | 件数 | 備考 |
| :--- | :--- | ---: | :--- |
| 🌐 全チャンネル（通常） | `live.m3u` / `live.txt` | **20,530** | 重複排除後 `15,508` 局（高ビットレート優先・18+ 除外） |
| 🇨🇳 中国語（`zh` / `cn`） | `playlists/zh.m3u` / `cn.m3u` | **16,116** | CCTV + 地方局 + サードパーティ |
| 🇨🇳 中国高ビットレート厳選 | `playlists/cn_hq.m3u` | **10,799** | 4K / 1080P / 50fps / >=2.5Mbps |
| 🇨🇳 中国国内 IPv4 専用 | `playlists/cn_ipv4.m3u` | **16,085** | IPv6 除外・中国国内向け |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **773** | CCTV 全般 + 4K/8K + CGTN（高画質 `632` 件） |
| 🇨🇳 中国地方局 | `playlists/cn_local.m3u` | **1,380** | 各省衛星・地方チャンネル |
| 🇨🇳 中国サードパーティ | `playlists/cn_third.m3u` | **13,932** | 香港・マカオ・台湾・映画・音楽 |
| 🇺🇸 英語（`en`） | `playlists/en.m3u` | **2,941** | 英語チャンネル |
| 🇯🇵 日本語（`ja`） | `playlists/ja.m3u` | **59** | 日本語チャンネル |
| 🇰🇷 韓国語（`ko`） | `playlists/ko.m3u` | **122** | 韓国語チャンネル |
| 🌐 その他多言語（`multi`） | `playlists/multi.m3u` | **1,292** | その他多言語・国際放送 |
| 🔞 18+ 分離ソース | `adult.m3u` / `adult.txt` | **5,817** | 重複排除後 `5,816` 局 |
<!-- STATS_END -->

## プレイリスト一覧
- 🌐 全チャンネル（M3U）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u`
- 🇨🇳 中国語（`zh`）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u`
- 🇨🇳 中国高ビットレート厳選（`cn_hq`）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u`
- 🇨🇳 中国国内 IPv4 専用（`cn_ipv4`）：`https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u`
- 🇺🇸 英語（`en`）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u`
- 🇯🇵 日本語（`ja`）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u`
- 🇰🇷 韓国語（`ko`）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u`
- 🌐 その他多言語（`multi`）：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u`
- 🔞 18+ 分離ソース：`https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u`
