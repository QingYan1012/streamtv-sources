<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>世界のライブ放送と番組表 · 複数拠点で検査 · 毎日 4 回更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[モニター・QR コード](https://qingyan1012.github.io/streamtv-sources/)　·　[視聴する](#subscribe)　·　[検査結果](#health)　·　[公開履歴](#history)　·　[分類](#catalog)　·　[視聴ガイド](#players)　·　[導入](#setup)　·　[更新履歴](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-ja.svg"><img src="docs/dashboard/overview-ja.svg" alt="配信数・チャンネル・高ビットレート・取得元"></picture>

稼働中の登録元 382 · 登録済み 398 / 530 · 使用率 75.09% · 新規 +3

**更新**　2027-01-02 17:01 (UTC+8)　·　**27,049** チャンネル　·　**46,413** 配信

<a name="subscribe"></a>

## ![視聴と QR コード](docs/dashboard/part-1-ja.svg)

**すぐに視聴 · M3U**　[テレビ](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u)　/　[スマホ](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u)　/　[海外](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u)　/　[旅行](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u)　/　[高画質](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u)

M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。

スマホでは接続地域に合わせて選びます。旅行中は両地域で同時期に確認したリスト、回線に余裕があれば HD を選びます。

長期利用には公開ごとに更新される固定 URL を登録してください。リンクと QR はファイル別の検査結果に従います。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国本土向け | 7,215 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| 中国本土以外向け | 39,089 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| 両地域対応 | 6,644 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| テレビ向け厳選 | 1,304 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 全チャンネル | 46,413 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| 中国本土向け HD | 2,787 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| 海外向け HD | 21,659 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| 中国本土・安定版 | 2,204 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt) |
| 海外・安定版 | 30,826 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |
| 両地域・安定版 | 1,972 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt) |

*未配信 · 香港 / 香港 HD / 香港・安定版 / 香港と海外*

<details>
<summary>M3U 読み取り・クリックで拡大</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>中国本土向け · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>中国本土以外向け · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>両地域対応 · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>テレビ向け厳選 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>全チャンネル · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>中国本土向け HD · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外向け HD · Pages</td><td align="center"><a href="docs/qr/smart/domestic_stable.png"><img src="docs/qr/smart/domestic_stable.png" width="144" alt="domestic_stable M3U"></a><br>中国本土・安定版 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外・安定版 · Pages</td><td align="center"><a href="docs/qr/smart/global_stable.png"><img src="docs/qr/smart/global_stable.png" width="144" alt="global_stable M3U"></a><br>両地域・安定版 · Pages</td></tr>
</table>

</details>

<details>
<summary>URL とミラー</summary>

**中国本土向け** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt
```

**中国本土以外向け** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas.txt
```

**両地域対応** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.txt
```

**テレビ向け厳選** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt
```

**全チャンネル** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.txt
```

**中国本土向け HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt
```

**海外向け HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_hq.txt
```

**中国本土・安定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt
```

**海外・安定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt
```

**両地域・安定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.txt
```

</details>

[↑ ページ上部へ](#top)

<a name="health"></a>

## ![測定拠点と稼働状況](docs/dashboard/part-2-ja.svg)

![地域別通過率](docs/dashboard/nodes-ja.svg)

[香港ノード設定](docs/hongkong-node.md)

| 項目 | 中国本土 | 香港 | 海外 |
|---|---:|---:|---:|
| 状態 | 🟢 更新済み | 無効 | 🟢 更新済み |
| 検査 (UTC+8) | 2027-01-02 16:59 | — | 2027-01-02 16:48 |
| 通過 / 検査 | 7,303 / 32,049 | — | 49,920 / 72,841 |
| 通過率 | 22.79% | — | 68.53% |
| 検査率 | 44.00% | — | 100.00% |
| デコード成功 / 標本 | 47 / 100 | — | 73 / 100 |
| チャンネル | 6701 | — | 24807 |
| 安定配信 | 2204 | — | 30826 |
| 他地域でも合格 | 6721 | — | 6721 |

配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。

![安定性と検査率](docs/dashboard/health-ja.svg)

最初の 2 項目は安定した配信先または複数ホストを持つ局の割合です。全体は重複除外後の URL、拠点別は各候補数が分母です。

### 7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合 · 57.84%

![7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合](docs/dashboard/trends-ja.svg)

各点は公開 1 回分です。全区分の正常配信数を重複除外後に検査した URL 数で割ります。空白は記録なしです。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 直近 7 回の公開

| 公開 (UTC+8) | 配信 | 追加 / 削除 | 候補採用率 |
|---|---:|---:|---:|
| 01-02 17:01 | 46,413 | +4,653 / −5,513 | 57.84% (-1.84 pp) |
| 01-02 09:37 | 47,273 | +6,374 / −5,378 | 59.68% (+0.52 pp) |
| 01-02 03:37 | 46,277 | +8,108 / −4,918 | 59.16% (+5.22 pp) |
| 01-01 21:37 | 43,087 | +6,495 / −7,649 | 53.93% (-1.09 pp) |
| 01-01 15:37 | 44,241 | +5,018 / −9,563 | 55.03% (-4.02 pp) |
| 01-01 10:24 | 48,786 | +6,448 / −5,083 | 59.04% (+1.09 pp) |
| 01-01 04:37 | 47,421 | +7,995 / −4,422 | 57.95% (+4.22 pp) |

一時パラメータを含む URL で比較します。pp はパーセントポイントです。

### 再検査と安定性

国内カバー率 / 最大・平均並列数 / 経過時間 / 出口 · 44.09% / 48 · 28.92 / 0 min / cn

受取 / 返信 / 採用 · ✓ / ✓ / ✓

国内失敗内訳 · access_denied 393 / empty 32 / host_skip 6901 / http 502 / media 991 / network 14372 / segment 3 / timeout 1515 / decode 53

海外からの再検査 **92.0% (92/100)** · URL 維持率 **88.34%** · 公開遅延 **5053 s**

候補率は別枠を含み、再生率とは異なります。下表は当回有効なノードの通常 URL 検査で集計します。

> ⚠️ 予定時刻を超過 · 84 min

#### 直近 7 回の準備時間（秒）

| UTC+8 | 収集 | 選別 | 検査 | 出力・地域検査 | 合計 |
|---|---:|---:|---:|---:|---:|
| 2027-01-02 17:01 | 195.6 | 27.8 | 753.2 | 754.3 | 1730.9 |
| 2027-01-02 09:37 | 155.6 | 21.0 | 708.4 | 256.6 | 1141.6 |
| 2027-01-02 03:37 | 206.5 | 28.2 | 652.4 | 251.4 | 1138.4 |
| 2027-01-01 21:37 | 229.4 | 27.5 | 840.9 | 1266.4 | 2364.2 |
| 2027-01-01 15:37 | 190.5 | 21.0 | 885.5 | 1255.3 | 2352.2 |
| 2027-01-01 10:24 | 191.0 | 29.0 | 687.6 | 931.4 | 1839.1 |
| 2027-01-01 04:37 | 201.3 | 27.2 | 773.9 | 700.8 | 1703.2 |

配信元ランク · S 137 / A 212 / B 39 / C 1 / D 9

#### 今回の貢献

配信元別（除外 / 成人 / 新規指紋 / 一時保留） · 8110 / 33806 / 489 / 1442

新規局（初回 / 2 回目 / 3 回連続 / 中断） · 1815 / 1746 / 3332 / 675

| 配信元 | 掲載 | 独自 | 新規配信 | 新規局 | 新規局とホストの組 | 安定配信 |
|---|---:|---:|---:|---:|---:|---:|
| 全体 | 46413 | — | 4653 | 1815 | 4539 | 25448 |
| CCSH/IPTV | 12581 | 1694 | 1568 | 805 | 1493 | 7556 |
| Tarke4618/iptv | 9341 | 4934 | 642 | 351 | 831 | 7203 |
| luochen1975/2026myvt2 | 8794 | 4163 | 670 | 187 | 594 | 5191 |
| allvinhsw/iptv-live | 7875 | 984 | 845 | 549 | 797 | 5047 |
| gjx0753/live | 6108 | 266 | 464 | 76 | 424 | 3784 |
| pq0000/iptv-auto | 5201 | 3 | 427 | 230 | 346 | 3739 |
| alvendarthy/tv-live | 5016 | 161 | 354 | 150 | 282 | 3706 |
| qingtingjjjjjjj/iptv-API | 4417 | 231 | 313 | 4 | 302 | 2579 |
| cheney-hub/tvbox-feed | 4396 | 27 | 277 | 170 | 289 | 3358 |
| dong20210702/tv-live-aggregator | 4239 | 109 | 307 | 136 | 238 | 2845 |
| Zaman-Topu/Ip-tv-Collection | 4226 | 17 | 269 | 205 | 270 | 3177 |
| duckkota/iptv | 3956 | 0 | 257 | 160 | 277 | 2968 |
| aamm308/iptv-playlist | 3776 | 3350 | 386 | 63 | 373 | 1347 |
| LiuQ780/m3utv | 3501 | 1 | 199 | 137 | 176 | 2624 |
| iptv-org/iptv | 3232 | 0 | 165 | 129 | 165 | 2470 |
| dearbulut/iptv | 2943 | 0 | 143 | 110 | 152 | 2275 |
| cs3306/IPTV-Sources | 2673 | 40 | 96 | 59 | 88 | 2037 |
| guangzhongliou/iptv-list | 2004 | 43 | 566 | 107 | 539 | 461 |
| JE668/iptv-api | 1985 | 37 | 176 | 106 | 150 | 1455 |
| HQX8888/IPTV-cs | 1871 | 197 | 174 | 99 | 171 | 1208 |

外部順位から除外した再収録 · 28833

再検査 / 復帰 / 配信数 · 7 / 0 / 0

<details><summary>独自 · Top 20</summary>

1. Tarke4618/iptv · 4934
2. luochen1975/2026myvt2 · 4163
3. aamm308/iptv-playlist · 3350
4. CCSH/IPTV · 1694
5. hebijunge/tvbox-config · 1259
6. zhongyuan689/20260627iptv · 1086
7. allvinhsw/iptv-live · 984
8. freetv.us.ci@0c2686a9 · 780
9. gclgg/iptv-api · 290
10. wangjiayun110-art/iptv-web · 273
11. gjx0753/live · 266
12. tzk426/iptv-api3 · 262
13. qaz1371041/iptv-api-1 · 256
14. xiaolong-nihao/IPTV-api · 252
15. qingtingjjjjjjj/iptv-API · 231
16. JE668/m3u-checker-max · 206
17. nexonic-technologies/nexonic-iptv · 204
18. LIUJEI/ZBTV · 198
19. HQX8888/IPTV-cs · 197
20. vinkerq/iptv-api · 176

</details>

<details><summary>新規局 · Top 20</summary>

1. CCSH/IPTV · 805
2. allvinhsw/iptv-live · 549
3. Tarke4618/iptv · 351
4. pq0000/iptv-auto · 230
5. zhongyuan689/20260627iptv · 227
6. Zaman-Topu/Ip-tv-Collection · 205
7. luochen1975/2026myvt2 · 187
8. cheney-hub/tvbox-feed · 170
9. duckkota/iptv · 160
10. alvendarthy/tv-live · 150
11. LiuQ780/m3utv · 137
12. dong20210702/tv-live-aggregator · 136
13. iptv-org/iptv · 129
14. dearbulut/iptv · 110
15. guangzhongliou/iptv-list · 107
16. JE668/iptv-api · 106
17. HQX8888/IPTV-cs · 99
18. jygldj/dxdszb · 96
19. peterhchina/iptv · 81
20. Free-TV/IPTV · 76

</details>

<details><summary>重点・観察ファイル</summary>

**10000ge10000/iptv-api** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 16

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 16 | 0.13 | 掲載 | — |

**alantang1977/IPTV_SuperA** · 1 ファイル · HTTP(S) 791 · 通過 1/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.4 | 通過あり | — |

**cs3306/IPTV-Sources** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 2673

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2673 | 0.48 | 掲載 | — |

**hujingguang/ChinaIPTV** · 1 ファイル · HTTP(S) 57 · 通過 4/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 57 / 29 / 0 | 4/12 | 0 | 0.29 | 通過あり | — |

**ouomj/my-iptv** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 316

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 316 | 0.21 | 掲載 | — |

**xisohi/CHINA-IPTV** · 65 ファイル · HTTP(S) 2517 · 通過 0/72 · 掲載 9

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | 0/12 | 0 | 0.16 | 当ノード通過なし | 01-03 15:37 |
| anhui/telecom.txt | 108 / 6 / 0 | — | 0 | — | 当ノード通過なし | 01-02 21:37 |
| beijing/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| beijing/mobile.txt | 180 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-02 21:37 |
| beijing/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-08 03:37 |
| beijing/unicom.txt | 0 / — / 178 | — | 0 | — | RTSP のみ | 01-08 03:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| chongqing/mobile.txt | 244 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-03 09:37 |
| chongqing/telecom.txt | 0 / 0 / 224 | — | 0 | — | 候補 10 未満 | 01-03 03:37 |
| chongqing/unicom.txt | 0 / 0 / 280 | — | 0 | — | 候補 10 未満 | 01-02 15:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| fujian/mobile.txt | 242 / 0 / 6 | 0/12 | 0 | 0.18 | 当ノード通過なし | 01-02 21:37 |
| fujian/unicom.txt | 0 / — / 66 | — | 0 | 0.19 | RTSP のみ | 01-09 15:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-03 09:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | 0/12 | 0 | 0.13 | 当ノード通過なし | 01-03 15:37 |
| henan/telecom.txt | 253 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-02 15:37 |
| henan/unicom.txt | 0 / 0 / 150 | — | 0 | — | 候補 10 未満 | 01-03 03:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hubei/mobile.txt | 173 / 0 / 121 | — | 0 | — | 当ノード通過なし | 01-02 21:37 |
| hubei/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-08 09:37 |
| hubei/unicom.txt | 0 / — / 62 | — | 0 | — | RTSP のみ | 01-08 09:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hunan/mobile.txt | 894 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-03 09:37 |
| hunan/telecom.txt | 0 / 0 / 61 | — | 0 | — | 候補 10 未満 | 01-02 15:37 |
| hunan/unicom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-08 09:37 |
| jiangsu/broadent.txt | 0 / 0 / 0 | — | 0 | — | 候補 10 未満 | 01-02 21:37 |
| jiangsu/mobile.txt | 698 / 1 / 0 | 0/12 | 0 | 0.19 | 当ノード通過なし | 01-03 15:37 |
| jiangsu/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-08 21:37 |
| jiangsu/unicom.txt | 95 / 0 / 151 | — | 0 | — | 当ノード通過なし | 01-03 09:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| jiangxi/mobile.txt | 648 / 0 / 0 | 0/12 | 0 | 0.15 | 当ノード通過なし | 01-02 21:37 |
| jiangxi/telecom.txt | 0 / 0 / 192 | — | 0 | — | 候補 10 未満 | 01-03 03:37 |
| jiangxi/unicom.txt | 0 / 0 / 202 | — | 0 | — | 候補 10 未満 | 01-03 03:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| jilin/mobile.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-09 09:37 |
| jilin/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-09 09:37 |
| jilin/unicom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-09 09:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| liaoning/mobile.txt | 546 / 0 / 0 | 0/12 | 0 | 0.2 | 当ノード通過なし | 01-02 21:37 |
| liaoning/telecom.txt | 0 / 0 / 0 | — | 0 | 0.28 | 候補 10 未満 | 01-03 15:37 |
| liaoning/unicom.txt | 0 / — / 150 | — | 0 | — | RTSP のみ | 01-09 09:37 |
| neimenggu/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| ningxia/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| qinghai/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| shaanxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| shandong/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| shanghai/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| shanxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| shenzhen/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| tianjin/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| xinjiang/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| xizang/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| yunnan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| zhejiang/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |

</details>

前回比。配信元別の数値は重複します。

予備 **11** · 復帰待ち **34** · 重複候補 **31**

<details><summary>配信元ランキング（旧回は最大値） · 7d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| CCSH/IPTV | 13354 | 152685 |
| Tarke4618/iptv | 12969 | 119819 |
| allvinhsw/iptv-live | 6204 | 88376 |
| luochen1975/2026myvt2 | 5337 | 104118 |
| dong20210702/tv-live-aggregator | 4664 | 59840 |
| pq0000/iptv-auto | 3900 | 80530 |
| zhongyuan689/20260627iptv | 3823 | 6506 |
| jygldj/dxdszb | 3804 | 10300 |
| alvendarthy/tv-live | 3697 | 80823 |
| cheney-hub/tvbox-feed | 3649 | 77839 |
| HQX8888/IPTV-cs | 3515 | 16862 |
| Zaman-Topu/Ip-tv-Collection | 3347 | 68173 |
| cs3306/IPTV-Sources | 3170 | 42517 |
| aamm308/iptv-playlist | 3131 | 23341 |
| LiuQ780/m3utv | 3042 | 53634 |
| iptv-org/iptv | 2937 | 50359 |
| hebijunge/tvbox-config | 2813 | 14797 |
| guangzhongliou/iptv-list | 2641 | 8185 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2133 | 84501 |

</details>

<details><summary>配信元ランキング（旧回は最大値） · 30d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| CCSH/IPTV | 13354 | 152685 |
| Tarke4618/iptv | 12969 | 119819 |
| allvinhsw/iptv-live | 6204 | 88376 |
| luochen1975/2026myvt2 | 5337 | 104118 |
| dong20210702/tv-live-aggregator | 4664 | 59840 |
| pq0000/iptv-auto | 3900 | 80530 |
| zhongyuan689/20260627iptv | 3823 | 6506 |
| jygldj/dxdszb | 3804 | 10300 |
| alvendarthy/tv-live | 3697 | 80823 |
| cheney-hub/tvbox-feed | 3649 | 77839 |
| HQX8888/IPTV-cs | 3515 | 16862 |
| Zaman-Topu/Ip-tv-Collection | 3347 | 68173 |
| cs3306/IPTV-Sources | 3170 | 42517 |
| aamm308/iptv-playlist | 3131 | 23341 |
| LiuQ780/m3utv | 3042 | 53634 |
| iptv-org/iptv | 2937 | 50359 |
| hebijunge/tvbox-config | 2813 | 14797 |
| guangzhongliou/iptv-list | 2641 | 8185 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| gjx0753/live | 2133 | 84501 |

</details>

重点局の追加検査 **34/60** · 連続区間検査 **81**

短い検査の要確認項目 · audio_unseen 2 / corrupt 44 / decode_error 23 / no_video 13 / static 12 / timeout 13 / unavailable 4

30 日の記録 · 国内結果取得 **13.5% (7/52)** · 定刻公開（遅延 60 秒未満） **73.1% (38/52)**

| ノード | 7d | 30d | 隔離 |
|---|---:|---:|---:|
| 中国本土向け | 41.0% (58,164/141,782) | 38.1% (60,751/159,522) | 6181 |
| 香港 | — | — | — |
| 中国本土以外向け | 65.8% (1,341,557/2,039,478) | 61.8% (2,218,896/3,590,895) | 131767 |

安定版は今回合格、7 日で 3 回以上かつ 80% 以上、30 日で 70% 以上。導入時から集計。

**Gcore CDN** · 67/151 推奨可能 · 2027-01-02 19:22 UTC+8 · [JSON](docs/dashboard/delivery.json)

| ミラー | 合格 | 優先 | 中央値 | 最大経過 | 最大連続失敗 | 最終復旧 |
|---|---|---|---|---|---|---|
| Gcore | 67/151 | 0 | 78 ms | 704 min | 99 | 2027-01-02 17:07 |
| GitHub Raw | 151/151 | 0 | 145 ms | — | 0 | — |
| Fastly | 38/151 | 0 | 137 ms | 584 min | 23 | 2027-01-02 19:22 |
| jsDelivr | 151/151 | 0 | 494 ms | 1 min | 0 | 2027-01-02 17:07 |
| Gcore SHA | 151/151 | 151 | 75 ms | 139 min | 0 | 2027-01-02 17:07 |
| Fastly SHA | 151/151 | 0 | 259 ms | 139 min | 0 | 2027-01-02 17:07 |

2 回合格で復帰します。SHA は当回限りです。継続利用は Pages へ。 · [30d JSON](docs/dashboard/mirror-history.json)

| ミラー | 一致率 | 推奨可能 | 変更分一致 | 確認中 | 最大遅延回数 | 通信エラー | 30 日平均復旧 |
|---|---|---|---|---|---|---|---|
| Gcore | 44.37% | 44.37% | 36.36% | 0 | 3 | — | 3329.8 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 3626.1 s |
| Fastly | 25.17% | 25.17% | 14.39% | 0 | 2 | — | 2879.2 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | 501.1 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 396.7 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 341.7 s |

分 / 開始 (UTC+8) / 統合 / 切替数

- 0 / 2027-01-02 17:01 / — / 0
- 5 / 2027-01-02 17:06 / — / 3
- 15 / 2027-01-02 17:17 / — / 0
- 30 / 2027-01-02 17:32 / — / 0
- 60 / 2027-01-02 18:01 / — / 0
- — / 2027-01-02 19:21 / — / 0

直近 7 回の同期率 · GitHub Raw 100.0% / jsDelivr 99.43% / Fastly 49.39% / Gcore 44.94% / Gcore SHA 100.0% / Fastly SHA 100.0%

30 日間の復帰順位（中央値秒、件数） · Fastly SHA 354s (71) / Gcore SHA 361s (61) / jsDelivr 373s (79) / GitHub Raw 383s (41) / Gcore 985s (1059) / Fastly 1817s (1156)

#### 直近 7 回（秒、探索と収集は並行）

| 公開 | 探索 | 収集 | 重複排除 | 検査 | 生成 | 準備 | 待機 | 送信 | 新規/分 |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 17:01 | 57.35 | 195.59 | 27.84 | 858.88 | 35.74 | 1118.05 | 0.032 | 18.754 | 249.7 |
| 2027-01-02 09:37 | 61.94 | 155.63 | 20.98 | 810.18 | 26.78 | 1013.57 | 3303.479 | 14.989 | 377.32 |
| 2027-01-02 03:37 | 62.62 | 206.5 | 28.2 | 756.27 | 35.29 | 1026.27 | 5014.717 | 15.179 | 474.03 |
| 2027-01-01 21:37 | 71.83 | 229.4 | 27.51 | 980.9 | 33.66 | 1271.47 | 1017.686 | 15.897 | 306.5 |
| 2027-01-01 15:37 | 51.8 | 190.46 | 20.98 | 992.59 | 25.78 | 1229.81 | 789.73 | 16.047 | 244.82 |
| 2027-01-01 10:24 | 63.96 | 191.02 | 29.02 | 790.09 | 36.6 | 1046.73 | 0.021 | 15.796 | 369.61 |
| 2027-01-01 04:37 | 51.99 | 201.26 | 27.22 | 884.32 | 33.92 | 1146.72 | 0.024 | 16.688 | 418.32 |

**Gcore SHA** · 初回 / 主要 / 全体（秒） · 21.07 / 150.96 / 392.39

**Fastly SHA** · 初回 / 主要 / 全体（秒） · 21.12 / 91.27 / 392.37

<details><summary>遅延上位 10 件（回）</summary>

- Gcore · playlists/domestic.m3u · 3
- Gcore · playlists/cn_lite.m3u · 2
- Gcore · playlists/cn_ipv4.m3u · 2
- Gcore · playlists/cn_third.m3u · 2
- Gcore · playlists/en.m3u · 2
- Gcore · playlists/multi.m3u · 2
- Gcore · playlists/provinces/beijing.m3u · 2
- Fastly · playlists/best_three.m3u · 2
- Fastly · playlists/cn_ipv4.txt · 2
- Fastly · playlists/cn_lite.m3u · 2

</details>

> ⚠️ 同期確認まで代替リンクに切り替えています。

<details><summary>CDN · 83</summary>

- status.json · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/status.json) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/status.json) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/status.json) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/status.json)
- live.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/live.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)
- epg.xml.gz · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/dualstack_best.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u)
- playlists/domestic.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u)
- playlists/domestic.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)
- playlists/domestic_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u)
- playlists/domestic_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)
- playlists/domestic_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.m3u)
- playlists/domestic_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/domestic_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_stable.txt)
- epg_upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg_upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/best_one.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u)
- playlists/best_one.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_one.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt)
- playlists/best_three.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u)
- playlists/best_three.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/best_three.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt)
- playlists/cn.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt)
- playlists/cn_cctv.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u)
- playlists/cn_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_ipv6.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt)
- playlists/cn_lite.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/dualstack_best.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt)
- playlists/en.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/epg_verified.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u)
- playlists/epg_verified.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/epg_verified.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt)
- playlists/global.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u)
- playlists/global_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/global_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global_stable.m3u)
- playlists/ko.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/low_bandwidth.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u)
- playlists/low_bandwidth.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_bandwidth.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt)
- playlists/low_latency.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u)
- playlists/low_latency.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/low_latency.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt)
- playlists/multi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/multi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/multi_host.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u)
- playlists/multi_host.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi_host.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt)
- playlists/overseas_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/anhui.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/beijing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/chongqing.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/gansu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)
- playlists/provinces/gansu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.txt)
- playlists/provinces/guangdong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangdong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)
- playlists/provinces/guizhou.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hebei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/henan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.txt)
- playlists/provinces/hubei.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)
- playlists/provinces/hubei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/hunan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)
- playlists/provinces/jiangsu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jilin.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/ningxia.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)
- playlists/provinces/qinghai.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.txt)
- playlists/provinces/shandong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)
- playlists/provinces/shandong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/tianjin.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/xinjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)
- playlists/tv_compatible.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u)
- playlists/tv_compatible.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/tv_compatible.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt)
- playlists/ultra_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u)
- playlists/ultra_stable.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ultra_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt)
- playlists/verified_hd.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u)
- playlists/verified_hd.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/verified_hd.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt)

</details>

<details>
<summary>収集統計とミラー</summary>

重複除外後 253,090 · 検査済み 88,841 · 未検査 164,249

登録済み取得元 398 · 収集 836,169 · 検査後の重複除外 51,384 · 高ビットレート 26,078 · 番組数 110,000 · 自動登録 / 上限 368/500 · 貢献後に未登録 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ ページ上部へ](#top)

<a name="catalog"></a>

## ![チャンネルと地域](docs/dashboard/part-3-ja.svg)

![配信と使用言語の内訳](docs/dashboard/distribution-ja.svg)

左は配信グループ別、右は言語別の内訳です。同じ局に複数の配信があります。国際は番組分類です。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国チャンネル | 34,524 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| CCTV・CGTN | 2,587 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 衛星・地方局 | 6,058 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| その他の中国語放送 | 25,879 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 中国語 HD・高ビットレート | 15,638 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 中国語 IPv4 | 34,524 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 中国語 IPv6 候補 | 1,521 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 中国語 | 34,526 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 英語 | 1,666 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 日本語 | 258 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 韓国語 | 299 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| その他の言語 | 9,664 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 とデュアルスタック

IPv6 の 6 種類を毎回同時に公開します。0 件は空のリストです。全候補には未検証の配信も含みます。新規採用は今回の通信方式別検査に合格した配信のみ。デュアルは両方の合格分です。IPv6 未接続時は未検査。

⚠️ IPv6 は 2 回以上未検査

接続障害時は検証済みの配信を最長 24 時間維持します。

中国語候補局 / 配信元 · 470 / 50 · 全言語の合格局 · —

**IPv4** · 208/247 (84.21%) · 直近 7 回 · 77.73% → 89.33% → 84.58% → 81.53% → 86.9% → 79.6% → 84.21%

**IPv6** · 未検査 · 直近 7 回 · — → — → — → — → — → — → —

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国語 IPv6 厳選 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 高画質 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 衛星局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| IPv6 中国語以外 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| デュアルスタック厳選 | 205 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### 品質と冗長化

番組表（補正前 → 補正後 / 全体） · 5,254 → 6,214 / 46,413

デコード成功 / 検査 · 35 / 48

各局最大 3 ホスト。画質はデコードした標本に限定し、0 は該当なし。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 各局 1 回線 | 26,280 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| 各局最大 3 回線 | 33,499 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| 長期安定 | 21,157 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| 低遅延 | 21,140 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| 検証済み HD | 4 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| 検証済み 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| テレビ向け | 17 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| 低帯域 | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| 番組表対応 | 6,176 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| 複数ホスト | 12,089 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| 公式ドメイン | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| 新規厳選 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ 省・地域別 · 31 (M3U / TXT)</summary>

**華北**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**東北**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**華東**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**華中**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**華南**　[广东 · Guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人向け（18+）</summary>

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 成人向け（18+） | 1,027 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@7ef8b842693c72aff03d61ee952b2df1a52e322b/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

</details>

[↑ ページ上部へ](#top)
<!-- STATS_END -->

<a name="players"></a>

## ![プレーヤーと番組表](docs/dashboard/part-4-ja.svg)

### プレーヤーの選び方

**Windows / macOS**　[VLC](https://www.videolan.org/vlc/) のネットワーク再生で M3U URL を開きます。先頭の項目が再生されたら、一覧からチャンネルを切り替えます。

**Android TV**　[Kodi](https://kodi.tv/download/android/) の [IPTV Simple Client](https://kodi.wiki/view/Add-on:IPTV_Simple_Client) を有効にし、M3U URL と下記の XMLTV URL を設定します。

**iPhone / iPad**　[VLC](https://apps.apple.com/app/id650377962) で URL を再生します。番組表には M3U と XMLTV の両方に対応するアプリを選びます。

<details>
<summary>登録と自動更新</summary>

上の表からリンクをコピーし、自動更新にはネットワークの再生リストとして登録します。ダウンロードしたファイルは保存時点の内容です。

**テレビ・セットトップボックス**　スマートフォンで[ポータル](https://qingyan1012.github.io/streamtv-sources/)を開き、テレビ向けリストを選びます。テレビに M3U URL を登録するか、対応アプリで QR コードを読み取ります。再生確認後に自動更新を有効にします。

**スマートフォン・タブレット**　M3U を長押しして URL をコピーします。アプリで再生リストを作成し、URL から読み込みます。空の場合は同じ行の GitHub Raw を試します。

**パソコン**　M3U 対応プレーヤーのネットワーク再生で URL を入力します。一覧からチャンネルを切り替えます。同名の項目は別の配信先です。

</details>

### 🗓️ 電子番組表 · EPG

プレーヤーの番組表設定に次の XMLTV URL を貼り付けます。対応プレーヤーでは M3U のヘッダーからも読み込めます。

```text
https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [番組表の取得元](epg_upstream.txt)

[↑ ページ上部へ](#top)

## ![更新と公開](docs/dashboard/part-5-ja.svg)

![UTC+8](docs/dashboard/timeline-ja.svg)

上図は直近の実績、下表は予定です。記録がない時刻は横線で表示します。

毎日 4 回、公開の 105 分前から準備します。時刻は北京時間（UTC+8）です。混雑や通信障害、キャッシュにより反映が遅れることがあります。

| 処理 | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 収集開始 | 01:52 | 07:52 | 13:52 | 19:52 |
| 公開予定 | 03:37 | 09:37 | 15:37 | 21:37 |

### 複数拠点の検査フロー

```mermaid
flowchart TD
    A["収集・重複除外"] --> B["中国本土"]
    A --> C["GitHub Actions"]
    B --> D["domestic / domestic_hq"]
    C --> E["overseas / overseas_hq"]
    B --> F["global"]
    C --> F
    A --> H["Hong Kong (optional)"]
    H --> I["hongkong / hongkong_hq / hongkong_stable"]
    H --> J["hongkong_global"]
    C --> J
    classDef source fill:#122846,stroke:#72cbff,color:#fff
    classDef cn fill:#0b4947,stroke:#56e1bd,color:#fff
    classDef os fill:#372c67,stroke:#bfabff,color:#fff
    classDef shared fill:#563716,stroke:#ffc36a,color:#fff
    class A source
    class B,D cn
    class C,E os
    class F shared
```

公開リポジトリや索引、配信リストから URL を収集し、各拠点で配信データを検査します。遅延と直近の安定性で配信先を選びます。中国本土側の結果が届かなかった場合、本土向けと両地域対応の前回分を保持します。初回公開まではリンクを表示しません。

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

**配信先の選択**　遅延の範囲ごとに、直近 2 回と過去 8 回中 4 回以上の検査に通った配信先を優先します。別ホストの予備配信も残します。

**HD の条件**　映像のビットレート 2.5 Mbps、縦 1080 画素、50 fps のいずれか以上が対象です。推定値や配信リスト記載の値を含みます。

<a name="setup"></a>

[↑ ページ上部へ](#top)

## ![導入とサポート](docs/dashboard/part-6-ja.svg)

[Windows・Linux の検査拠点（中国語）](docs/regional-node.md)　·　[Docker での配信（中国語）](docs/docker.md)

<details>
<summary>ローカルでポータルを開くには？</summary>

```bash
git clone https://github.com/QingYan1012/streamtv-sources.git
cd streamtv-sources
docker compose up -d --build
```

[ローカルポータル](http://localhost:8080/)を開きます。コンテナ内のファイルを更新するには、最新版を取得し再ビルドします。

</details>

<details>
<summary>映像が出ない、途切れる、更新されない場合</summary>

**画面が映らない・403**　更新後に同じ局の別ホストを試し、不具合がある分類と時刻を記録します。

**途切れ**　通常画質のリストに切り替え、複数の配信先で途切れる場合は有線回線でも試します。

**番組表が空**　XMLTV URL とタイムゾーンを確認し、一部の局だけ欠ける場合は tvg-id と番組表の ID を照合します。

**IPv6 非対応**　端末・ルーター・通信事業者の IPv6 対応を確認するまでは IPv4 を使用します。

**地域制限**　地域に合うリストを選びます。両拠点で成功しても全回線での再生を保証できません。利用地域で許諾された配信をお使いください。

**更新されない**　公開時刻と検査時刻を確認し、URL 登録を確認してからキャッシュを消去し、同じ行の GitHub Raw を試します。

</details>

## 🤝 メンテナンスへの参加

[★ Star](https://github.com/QingYan1012/streamtv-sources)　·　[⑂ Fork](https://github.com/QingYan1012/streamtv-sources/fork)　·　[問題を報告](https://github.com/QingYan1012/streamtv-sources/issues/new)　·　[Pull requests](https://github.com/QingYan1012/streamtv-sources/pulls)

配信停止や誤ったチャンネルは[Issues](https://github.com/QingYan1012/streamtv-sources/issues)に局名、リスト、地域、回線事業者、確認日時を添えて報告してください。認証情報を含む URL は公開しないでください。変更前に以下のテストを実行します。

```bash
python -m unittest discover -s tests -v
```

---

> [!IMPORTANT]
> **免責事項・ライセンス**：
> - 本リポジトリの情報はすべてインターネット上の公開リソースから収集したものであり、学習・研究・テスト目的に限ります（商用利用禁止）。
> - ストリームデータは一切保存していません。著作権に関する削除要請は **chuxinbengui@gmail.com** までご連絡ください。
> - **[MIT License](LICENSE)** の下で公開されています。

[↑ ページ上部へ](#top)
