# streamtv-sources

🌐 **言語 / Language**：[🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

2 時間ごとに **GitHub / GitLab / Codeberg / Public Gists / Web 検索・公開インデックス**から公開 IPTV リポジトリとソースを自動探索・2-Hop 疎通確認・重複排除し、**言語別・中国国内カテゴリ別**にパッケージ化するオープンソースリポジトリです。

> [!IMPORTANT]
> **免責事項・ライセンス**：
> - 本リポジトリの情報はすべてインターネット上の公開リソースから収集したものであり、学習・研究・テスト目的に限ります（商用利用禁止）。
> - ストリームデータは一切保存していません。著作権に関する削除要請は **chuxinbengui@gmail.com** までご連絡ください。
> - **MIT License** の下で公開されています。

<!-- STATS_START -->
## 利用可能ソース数サマリー

> 最終更新：`2026-12-08 05:22 UTC`（`2026-12-08 13:22 UTC+8`） ｜ 有効取得元：`309/319` ｜ 収集：`506,192` ｜ スキャン：`78,000` ｜ 疎通確認済：`34,127` ｜ 高ビットレート：`16,705`

| カテゴリ | ファイル | 件数 | 備考 |
| :--- | :--- | ---: | :--- |
| 🌐 全チャンネル（通常） | `live.m3u` / `live.txt` | **27,645** | 重複排除後 `18,165` 局（高ビットレート優先・18+ 除外） |
| 🇨🇳 中国語（`zh` / `cn`） | `playlists/zh.m3u` / `cn.m3u` | **23,379** | CCTV + 地方局 + サードパーティ |
| 🇨🇳 中国高ビットレート厳選 | `playlists/cn_hq.m3u` / `cn_hq.txt` | **12,348** | 4K / 1080P / 50fps / >=2.5Mbps |
| 🇨🇳 中国国内 IPv4 専用 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **22,860** | IPv6 除外・中国国内向け |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **749** | CCTV 全般 + 4K/8K + CGTN（高画質 `647` 件） |
| 🇨🇳 中国地方局 | `playlists/cn_local.m3u` | **2,487** | 各省衛星・地方チャンネル |
| 🇨🇳 中国サードパーティ | `playlists/cn_third.m3u` | **19,624** | 香港・マカオ・台湾・映画・音楽 |
| 🇺🇸 英語（`en`） | `playlists/en.m3u` | **2,093** | 英語チャンネル |
| 🇯🇵 日本語（`ja`） | `playlists/ja.m3u` | **121** | 日本語チャンネル |
| 🇰🇷 韓国語（`ko`） | `playlists/ko.m3u` | **86** | 韓国語チャンネル |
| 🌐 その他多言語（`multi`） | `playlists/multi.m3u` | **1,966** | その他 다국어 |
| 📅 EPG 電子番組表 | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | 有効 EPG 元 `41` 件 · `1,559` 局カバー |
| 🔞 18+ 分離ソース | `adult.m3u` / `adult.txt` | **5,847** | 重複排除後 `5,828` 局 |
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
