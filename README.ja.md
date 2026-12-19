# streamtv-sources

🌐 **言語 / Language**：[🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

6 時間ごとに **GitHub / GitLab / Codeberg / Public Gists / Web 検索・公開インデックス**から公開 IPTV リポジトリとソースを自動探索・2-Hop 疎通確認・重複排除し、**言語別・中国国内カテゴリ別**にパッケージ化するオープンソースリポジトリです。

> [!IMPORTANT]
> **免責事項・ライセンス**：
> - 本リポジトリの情報はすべてインターネット上の公開リソースから収集したものであり、学習・研究・テスト目的に限ります（商用利用禁止）。
> - ストリームデータは一切保存していません。著作権に関する削除要請は **chuxinbengui@gmail.com** までご連絡ください。
> - **MIT License** の下で公開されています。

<!-- STATS_START -->
## 利用可能ソース数サマリー

> 最終更新：`2026-12-19 14:37 UTC`（`2026-12-19 22:37 UTC+8`） ｜ 有効取得元：`316/327` ｜ 収集：`731,477` ｜ スキャン：`78,000` ｜ 疎通確認済：`30,899` ｜ 高ビットレート：`16,260`

| カテゴリ | ファイル | 件数 | 備考 |
| :--- | :--- | ---: | :--- |
| 🌐 全チャンネル（通常） | `live.m3u` / `live.txt` | **25,206** | 重複排除後 `13,888` 局（高ビットレート優先・18+ 除外） |
| ⚡ TVボックス高速厳選 | `playlists/cn_lite.m3u` / `cn_lite.txt` | **1,290** | 定番チャンネル厳選・高速読込 |
| 🇨🇳 中国語（`zh` / `cn`） | `playlists/zh.m3u` / `cn.m3u` | **19,250** | CCTV + 地方局 + 31省別リスト |
| 🇨🇳 中国高ビットレート厳選 | `playlists/cn_hq.m3u` / `cn_hq.txt` | **10,426** | 4K / 1080P / 50fps / >=2.5Mbps |
| 🇨🇳 中国国内 IPv4 専用 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **19,249** | IPv6 除外・中国国内向け |
| 🚀 中国国内 IPv6 専用 | `playlists/cn_ipv6.m3u` / `cn_ipv6.txt` | **1,561** | ネイティブ IPv6 高速ストリーム |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **2,700** | CCTV 全般 + 4K/8K + CGTN（高画質 `1,848` 件） |
| 🇨🇳 中国地方局 | `playlists/cn_local.m3u` | **3,265** | 各省衛星・地方チャンネル |
| 🇨🇳 中国サードパーティ | `playlists/cn_third.m3u` | **13,284** | 香港・マカオ・台湾・映画・音楽 |
| 🇺🇸 英語（`en`） | `playlists/en.m3u` | **1,067** | 英語チャンネル |
| 🇯🇵 日本語（`ja`） | `playlists/ja.m3u` | **138** | 日本語チャンネル |
| 🇰🇷 韓国語（`ko`） | `playlists/ko.m3u` | **263** | 韓国語チャンネル |
| 🌐 その他多言語（`multi`） | `playlists/multi.m3u` | **4,488** | その他多言語 |
| 📅 EPG 電子番組表 | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | 有効 EPG 元 `42` 件 · `1,310` 局カバー |
| 🔞 18+ 分離ソース | `adult.m3u` / `adult.txt` | **3,526** | 重複排除後 `3,493` 局 |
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
