<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>世界のライブ放送と番組表 · 複数拠点で検査 · 毎日 4 回更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[モニター・QR コード](https://qingyan1012.github.io/streamtv-sources/)　·　[視聴する](#subscribe)　·　[検査結果](#health)　·　[公開履歴](#history)　·　[分類](#catalog)　·　[視聴ガイド](#players)　·　[導入](#setup)　·　[更新履歴](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-ja.svg"><img src="docs/dashboard/overview-ja.svg" alt="配信数・チャンネル・高ビットレート・取得元"></picture>

稼働中の登録元 330 · 登録済み 343 / 530 · 使用率 64.72% · 新規 +13

**更新**　2026-12-31 15:37 (UTC+8)　·　**24,939** チャンネル　·　**45,978** 配信

<a name="subscribe"></a>

## ![視聴と QR コード](docs/dashboard/part-1-ja.svg)

**すぐに視聴 · M3U**　[テレビ](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.m3u)　/　[スマホ](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.m3u)　/　[海外](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.m3u)　/　[旅行](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.m3u)　/　[高画質](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.m3u)

M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。

スマホでは接続地域に合わせて選びます。旅行中は両地域で同時期に確認したリスト、回線に余裕があれば HD を選びます。

長期利用には公開ごとに更新される固定 URL を登録してください。リンクと QR はファイル別の検査結果に従います。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz)

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国本土向け 🟡 | 2,242 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| 中国本土以外向け | 39,011 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| 両地域対応 🟡 | 2,115 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| テレビ向け厳選 | 1,299 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 全チャンネル | 45,978 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| 中国本土向け HD 🟡 | 1,070 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| 海外向け HD | 21,817 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |
| 海外・安定版 | 29,032 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) |

*未配信 · 中国本土・安定版 🟡 / 両地域・安定版 🟡 / 香港 / 香港 HD / 香港・安定版 / 香港と海外*

<details>
<summary>M3U 読み取り・クリックで拡大</summary>

<table>
<tr><td align="center"><a href="docs/qr/smart/domestic.png"><img src="docs/qr/smart/domestic.png" width="144" alt="domestic M3U"></a><br>中国本土向け · Pages</td><td align="center"><a href="docs/qr/smart/overseas.png"><img src="docs/qr/smart/overseas.png" width="144" alt="overseas M3U"></a><br>中国本土以外向け · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/global.png"><img src="docs/qr/smart/global.png" width="144" alt="global M3U"></a><br>両地域対応 · Pages</td><td align="center"><a href="docs/qr/smart/cn_lite.png"><img src="docs/qr/smart/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>テレビ向け厳選 · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/live.png"><img src="docs/qr/smart/live.png" width="144" alt="live M3U"></a><br>全チャンネル · Pages</td><td align="center"><a href="docs/qr/smart/domestic_hq.png"><img src="docs/qr/smart/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>中国本土向け HD · Pages</td></tr>
<tr><td align="center"><a href="docs/qr/smart/overseas_hq.png"><img src="docs/qr/smart/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外向け HD · Pages</td><td align="center"><a href="docs/qr/smart/overseas_stable.png"><img src="docs/qr/smart/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外・安定版 · Pages</td></tr>
</table>

</details>

<details>
<summary>URL とミラー</summary>

**中国本土向け** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.txt
```

**中国本土以外向け** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.txt
```

**両地域対応** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.txt
```

**テレビ向け厳選** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.txt
```

**全チャンネル** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.txt
```

**中国本土向け HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.txt
```

**海外向け HD** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.txt
```

**海外・安定版** · [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.txt
```

</details>

[↑ ページ上部へ](#top)

<a name="health"></a>

## ![測定拠点と稼働状況](docs/dashboard/part-2-ja.svg)

![地域別通過率](docs/dashboard/nodes-ja.svg)

[香港ノード設定](docs/hongkong-node.md)

| 項目 | 中国本土 | 香港 | 海外 |
|---|---:|---:|---:|
| 状態 | 🟡 前回分 | 無効 | 🟢 更新済み |
| 検査 (UTC+8) | 2026-12-21 09:09 | — | 2026-12-31 14:23 |
| 通過 / 検査 | 2,587 / 17,740 | — | 50,382 / 72,614 |
| 通過率 | 14.58% | — | 69.38% |
| 検査率 | 17.65% | — | 100.00% |
| デコード成功 / 標本 | 36 / 100 | — | 72 / 100 |
| チャンネル | 1166 | — | 23981 |
| 安定配信 | 0 | — | 29032 |
| 他地域でも合格 | — | — | — |

配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。

![安定性と検査率](docs/dashboard/health-ja.svg)

最初の 2 項目は安定した配信先または複数ホストを持つ局の割合です。全体は重複除外後の URL、拠点別は各候補数が分母です。

### 7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合 · 57.56%

![7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合](docs/dashboard/trends-ja.svg)

各点は公開 1 回分です。全区分の正常配信数を重複除外後に検査した URL 数で割ります。空白は記録なしです。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 直近 7 回の公開

| 公開 (UTC+8) | 配信 | 追加 / 削除 | 候補採用率 |
|---|---:|---:|---:|
| 12-31 15:37 | 45,978 | +5,054 / −6,239 | 57.56% (-1.01 pp) |
| 12-31 09:37 | 47,163 | +6,062 / −4,948 | 58.57% (+1.40 pp) |
| 12-31 03:37 | 46,049 | +6,454 / −4,934 | 57.18% (+2.96 pp) |
| 12-30 21:37 | 44,529 | +5,888 / −7,229 | 54.22% (-1.06 pp) |
| 12-30 15:37 | 45,870 | +4,558 / −7,772 | 55.28% (-3.38 pp) |
| 12-30 09:37 | 49,084 | +7,069 / −4,322 | 58.66% (+1.94 pp) |
| 12-30 03:37 | 46,337 | +7,175 / −4,817 | 56.72% (+3.48 pp) |

一時パラメータを含む URL で比較します。pp はパーセントポイントです。

### 再検査と安定性

> ⚠️ 国内受取未確認。前回分を維持 · 前回検査 2026-12-21 09:09

海外からの再検査 **98.0% (98/100)** · URL 維持率 **86.77%** · 公開遅延 **0 s**

候補率は別枠を含み、再生率とは異なります。下表は当回有効なノードの通常 URL 検査で集計します。

#### 直近 7 回の準備時間（秒）

| UTC+8 | 収集 | 選別 | 検査 | 出力・地域検査 | 合計 |
|---|---:|---:|---:|---:|---:|
| 2026-12-31 15:37 | 195.9 | 16.9 | 801.8 | 254.9 | 1269.5 |
| 2026-12-31 09:37 | 137.3 | 13.4 | 704.3 | 210.6 | 1065.6 |
| 2026-12-31 03:37 | 146.5 | 13.8 | 615.9 | 243.1 | 1019.3 |
| 2026-12-30 21:37 | 159.0 | 18.9 | 770.1 | 244.1 | 1192.0 |
| 2026-12-30 15:37 | 189.5 | 15.7 | 706.9 | 231.2 | 1143.3 |
| 2026-12-30 09:37 | 152.2 | 16.2 | 704.2 | 237.7 | 1110.4 |
| 2026-12-30 03:37 | 164.8 | 25.6 | 691.8 | 250.1 | 1132.3 |

配信元ランク · S 120 / A 190 / B 24 / C 0 / D 9

#### 今回の貢献

配信元別（除外 / 成人 / 新規指紋 / 一時保留） · 7793 / 33760 / 431 / 1448

新規局（初回 / 2 回目 / 3 回連続 / 中断） · 1575 / 1216 / 1484 / 491

旧版・集計可能な重点配信元のみ

| 配信元 | 掲載 | 独自 | 新規配信 | 新規局 | 新規局とホストの組 | 安定配信 |
|---|---:|---:|---:|---:|---:|---:|
| 全体 | 45978 | — | 5054 | 1575 | 4500 | 25617 |
| cs3306/IPTV-Sources | 2976 | 253 | 518 | 229 | 508 | 1808 |
| ouomj/my-iptv | 300 | 54 | 40 | 14 | 39 | 15 |
| 10000ge10000/iptv-api | 15 | 0 | 0 | 0 | 0 | 14 |

<details><summary>重点・観察ファイル</summary>

**cs3306/IPTV-Sources** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 2976

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 2976 | 0.45 | 掲載 | — |

**ouomj/my-iptv** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 300

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 300 | 0.26 | 掲載 | — |

**10000ge10000/iptv-api** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 15

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 15 | 0.24 | 掲載 | — |

**hujingguang/ChinaIPTV** · 1 ファイル · HTTP(S) — · 通過 4/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | — / — / — | 4/12 | 0 | 0.17 | 通過あり | — |

**alantang1977/IPTV_SuperA** · 1 ファイル · HTTP(S) — · 通過 1/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | — / — / — | 1/12 | 0 | 0.38 | 通過あり | — |

**xisohi/CHINA-IPTV** · 8 ファイル · HTTP(S) — · 通過 0/24 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| hainan/unicom.txt | — / — / — | — | 0 | 0.21 | 記録なし | — |
| hainan/mobile.txt | — / — / — | 0/12 | 0 | 0.24 | 当ノード通過なし | — |
| hainan/telecom.txt | — / — / — | — | 0 | 0.26 | 記録なし | — |
| hainan/broadent.txt | — / — / — | — | 0 | 2.07 | 取得失敗 | — |
| hebei/unicom.txt | — / — / — | — | 0 | 0.24 | 記録なし | — |
| hebei/mobile.txt | — / — / — | 0/12 | 0 | 0.34 | 当ノード通過なし | — |
| hebei/telecom.txt | — / — / — | — | 0 | 0.24 | 記録なし | — |
| hebei/broadent.txt | — / — / — | — | 0 | 1.51 | 取得失敗 | — |

</details>

前回比。配信元別の数値は重複します。

予備 **34** · 復帰待ち **32** · 重複候補 **33**

<details><summary>配信元ランキング · 7d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 8615 | 67375 |
| CCSH/IPTV@abd09eab | 7334 | 93471 |
| luochen1975/2026myvt2@18833056 | 3182 | 65586 |
| jygldj/dxdszb@2c099366 | 2795 | 4463 |
| allvinhsw/iptv-live@ab4de58a | 2746 | 42929 |
| dong20210702/tv-live-aggregator@f5c9a578 | 2266 | 38052 |
| alvendarthy/tv-live@040b55cf | 2145 | 50999 |
| aamm308/iptv-playlist@80f1381b | 2119 | 12399 |
| pq0000/iptv-auto@08404706 | 2072 | 50754 |
| cheney-hub/tvbox-feed@92a0c78c | 2029 | 50569 |

</details>

<details><summary>配信元ランキング · 30d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 8615 | 67375 |
| CCSH/IPTV@abd09eab | 7334 | 93471 |
| luochen1975/2026myvt2@18833056 | 3182 | 65586 |
| jygldj/dxdszb@2c099366 | 2795 | 4463 |
| allvinhsw/iptv-live@ab4de58a | 2746 | 42929 |
| dong20210702/tv-live-aggregator@f5c9a578 | 2266 | 38052 |
| alvendarthy/tv-live@040b55cf | 2145 | 50999 |
| aamm308/iptv-playlist@80f1381b | 2119 | 12399 |
| pq0000/iptv-auto@08404706 | 2072 | 50754 |
| cheney-hub/tvbox-feed@92a0c78c | 2029 | 50569 |

</details>

重点局の追加検査 **38/60** · 連続区間検査 **87**

短い検査の要確認項目 · audio_error 3 / audio_unseen 1 / black 1 / corrupt 42 / decode_error 22 / no_video 11 / quiet 1 / segment_error 2 / static 19 / timeout 12 / unavailable 3

30 日の記録 · 国内結果取得 **4.5% (2/44)** · 定刻公開（遅延 60 秒未満） **75.0% (33/44)**

| ノード | 7d | 30d | 隔離 |
|---|---:|---:|---:|
| 中国本土向け | — | — | — |
| 香港 | — | — | — |
| 中国本土以外向け | 63.9% (1,308,117/2,047,542) | 60.6% (1,819,589/3,004,605) | 120022 |

安定版は今回合格、7 日で 3 回以上かつ 80% 以上、30 日で 70% 以上。導入時から集計。

**Gcore CDN** · 51/151 推奨可能 · 2026-12-31 15:52 UTC+8 · [JSON](docs/dashboard/delivery.json)

| ミラー | 合格 | 優先 | 中央値 | 最大経過 | 最大連続失敗 | 最終復旧 |
|---|---|---|---|---|---|---|
| Gcore | 51/151 | 0 | 125 ms | 673 min | 51 | 2026-12-31 15:44 |
| GitHub Raw | 151/151 | 0 | 177 ms | — | 0 | — |
| Fastly | 71/151 | 0 | 93 ms | 719 min | 16 | 2026-12-31 15:44 |
| jsDelivr | 151/151 | 0 | 531 ms | 719 min | 0 | 2026-12-31 15:43 |
| Gcore SHA | 151/151 | 151 | 133 ms | 9 min | 0 | 2026-12-31 15:44 |
| Fastly SHA | 151/151 | 0 | 78 ms | 15 min | 0 | 2026-12-31 15:44 |

2 回合格で復帰します。SHA は当回限りです。継続利用は Pages へ。 · [30d JSON](docs/dashboard/mirror-history.json)

| ミラー | 一致率 | 推奨可能 | 変更分一致 | 確認中 | 最大遅延回数 | 通信エラー | 30 日平均復旧 |
|---|---|---|---|---|---|---|---|
| Gcore | 33.77% | 33.77% | 25.37% | 0 | 3 | — | 3912.1 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 6716.7 s |
| Fastly | 47.02% | 47.02% | 40.3% | 0 | 2 | — | 3087.4 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | 525.3 s |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 455.7 s |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | 373.0 s |

分 / 開始 (UTC+8) / 統合 / 切替数

- 0 / 2026-12-31 15:37 / — / 0
- 5 / 2026-12-31 15:42 / — / 1
- 15 / 2026-12-31 15:52 / — / 0

直近 7 回の同期率 · GitHub Raw 100.0% / jsDelivr 99.89% / Fastly 52.72% / Gcore 51.39% / Gcore SHA 100.0% / Fastly SHA 100.0%

30 日間の復帰順位（中央値秒、件数） · Fastly SHA 364.5s (42) / Gcore SHA 365.5s (40) / jsDelivr 381s (35) / Gcore 1306.5s (622) / Fastly 1872s (682) / GitHub Raw 7543s (21)

#### 直近 7 回（秒、探索と収集は並行）

| 公開 | 探索 | 収集 | 重複排除 | 検査 | 生成 | 準備 | 待機 | 送信 | 新規/分 |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 15:37 | 45.17 | 195.88 | 16.93 | 915.48 | 19.3 | 1147.59 | 4111.638 | 14.142 | 264.24 |
| 2026-12-31 09:37 | 52.56 | 137.3 | 13.42 | 783.02 | 12.72 | 946.45 | 4580.125 | 9.999 | 384.3 |
| 2026-12-31 03:37 | 53.61 | 146.48 | 13.79 | 723.6 | 13.71 | 897.58 | 4062.096 | 11.099 | 431.43 |
| 2026-12-30 21:37 | 50.19 | 159.04 | 18.86 | 870.81 | 16.4 | 1065.11 | 5038.948 | 9.685 | 331.69 |
| 2026-12-30 15:37 | 57.29 | 189.46 | 15.72 | 802.36 | 15.51 | 1023.05 | 4003.239 | 8.902 | 267.32 |
| 2026-12-30 09:37 | 48.61 | 152.24 | 16.22 | 808.36 | 13.55 | 990.37 | 5115.275 | 11.711 | 428.26 |
| 2026-12-30 03:37 | 57.44 | 164.8 | 25.58 | 790.02 | 23.42 | 1003.82 | 4899.282 | 10.452 | 428.86 |

**Gcore SHA** · 初回 / 主要 / 全体（秒） · 16.23 / 91.35 / 421.93

**Fastly SHA** · 初回 / 主要 / 全体（秒） · 16.25 / 150.91 / 424.32

<details><summary>遅延上位 10 件（回）</summary>

- Gcore · playlists/cn.m3u · 3
- Gcore · epg_upstream.txt · 3
- Gcore · playlists/cn_ipv4.m3u · 3
- Gcore · playlists/cn_ipv4.txt · 3
- Gcore · playlists/cn_lite.txt · 3
- Gcore · playlists/cn_local.txt · 3
- Gcore · playlists/cn_third.m3u · 3
- Gcore · playlists/cn_third.txt · 3
- Gcore · playlists/en.m3u · 3
- Gcore · playlists/en.txt · 3

</details>

> ⚠️ 同期確認まで代替リンクに切り替えています。

<details><summary>CDN · 98</summary>

- status.json · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/status.json) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/status.json) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/status.json) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/status.json)
- live.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)
- live.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/live.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)
- epg.xml.gz · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg.xml.gz) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- playlists/domestic.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u)
- epg_upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg_upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/cn.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt)
- playlists/cn_cctv.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_cctv.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u)
- playlists/cn_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_ipv6.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt)
- playlists/cn_lite.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/domestic.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)
- playlists/domestic_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u)
- playlists/domestic_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/domestic_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)
- playlists/dualstack_best.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/dualstack_best.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/dualstack_best.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt)
- playlists/en.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/global.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u)
- playlists/global.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/global.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt)
- playlists/ja.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u)
- playlists/ja.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt)
- playlists/ko.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u)
- playlists/ko.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/multi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/overseas.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_hq.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_hq.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)
- playlists/overseas_stable.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/provinces/anhui.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/anhui.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.txt)
- playlists/provinces/beijing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/beijing.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.txt)
- playlists/provinces/chongqing.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/chongqing.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/chongqing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)
- playlists/provinces/fujian.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)
- playlists/provinces/fujian.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.txt)
- playlists/provinces/gansu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)
- playlists/provinces/gansu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.txt)
- playlists/provinces/guangdong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangdong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangdong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)
- playlists/provinces/guizhou.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)
- playlists/provinces/guizhou.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hainan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.txt)
- playlists/provinces/hebei.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)
- playlists/provinces/hebei.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/heilongjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)
- playlists/provinces/heilongjiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/henan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)
- playlists/provinces/henan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.txt)
- playlists/provinces/hubei.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hubei.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hubei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)
- playlists/provinces/hunan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)
- playlists/provinces/hunan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/jiangsu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)
- playlists/provinces/jiangsu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jiangxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.txt)
- playlists/provinces/jilin.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)
- playlists/provinces/jilin.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/liaoning.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)
- playlists/provinces/liaoning.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)
- playlists/provinces/neimenggu.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)
- playlists/provinces/neimenggu.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.txt)
- playlists/provinces/ningxia.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)
- playlists/provinces/ningxia.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.txt)
- playlists/provinces/qinghai.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)
- playlists/provinces/shaanxi.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.txt)
- playlists/provinces/shandong.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)
- playlists/provinces/shandong.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanghai.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)
- playlists/provinces/shanghai.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.txt)
- playlists/provinces/shanxi.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanxi.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)
- playlists/provinces/sichuan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)
- playlists/provinces/sichuan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.txt)
- playlists/provinces/tianjin.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/tianjin.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.txt)
- playlists/provinces/xinjiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xinjiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xizang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xizang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xizang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.txt)
- playlists/provinces/yunnan.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)
- playlists/provinces/yunnan.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.txt)
- playlists/provinces/zhejiang.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)
- playlists/provinces/zhejiang.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.txt)
- playlists/zh.m3u · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.m3u) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u)
- playlists/zh.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt)
- upstream.txt · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/upstream.txt) / [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/upstream.txt)

</details>

<details>
<summary>収集統計とミラー</summary>

重複除外後 247,882 · 検査済み 88,614 · 未検査 159,268

登録済み取得元 343 · 収集 832,238 · 検査後の重複除外 51,006 · 高ビットレート 26,312 · 番組数 110,000 · 自動登録 / 上限 313/500 · 貢献後に未登録 0

[M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) · [EPG](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ ページ上部へ](#top)

<a name="catalog"></a>

## ![チャンネルと地域](docs/dashboard/part-3-ja.svg)

![配信と使用言語の内訳](docs/dashboard/distribution-ja.svg)

左は配信グループ別、右は言語別の内訳です。同じ局に複数の配信があります。国際は番組分類です。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国チャンネル | 34,602 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| CCTV・CGTN | 3,074 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 衛星・地方局 | 6,306 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| その他の中国語放送 | 25,222 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 中国語 HD・高ビットレート | 15,894 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 中国語 IPv4 | 34,602 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 中国語 IPv6 候補 | 1,522 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 中国語 | 34,604 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 英語 | 1,730 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 日本語 | 243 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 韓国語 | 274 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| その他の言語 | 9,127 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

### IPv6 とデュアルスタック

IPv6 の 6 種類を毎回同時に公開します。0 件は空のリストです。全候補には未検証の配信も含みます。新規採用は今回の通信方式別検査に合格した配信のみ。デュアルは両方の合格分です。IPv6 未接続時は未検査。

⚠️ IPv6 は 2 回以上未検査

接続障害時は検証済みの配信を最長 24 時間維持します。

中国語候補局 / 配信元 · 471 / 49 · 全言語の合格局 · —

**IPv4** · 204/254 (80.31%) · 直近 7 回 · 80.56% → 77.47% → 90.36% → 88.71% → 82.47% → 80.24% → 80.31%

**IPv6** · 未検査 · 直近 7 回 · — → — → — → — → — → — → —

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国語 IPv6 厳選 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) |
| IPv6 高画質 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_hq.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_cctv.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) |
| IPv6 衛星局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_satellite.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_local.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) |
| IPv6 中国語以外 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_ipv6.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) |
| デュアルスタック厳選 | 195 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/dualstack_best.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) |

### 品質と冗長化

番組表（補正前 → 補正後 / 全体） · 3,900 → 6,804 / 45,978

デコード成功 / 検査 · 34 / 48

各局最大 3 ホスト。画質はデコードした標本に限定し、0 は該当なし。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 各局 1 回線 | 24,641 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/best_one.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) |
| 各局最大 3 回線 | 32,581 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/best_three.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) |
| 長期安定 | 21,387 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ultra_stable.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) |
| 低遅延 | 21,394 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/low_latency.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) |
| 検証済み HD | 5 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/verified_hd.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) |
| 検証済み 4K | 1 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/verified_4k.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) |
| テレビ向け | 17 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/tv_compatible.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) |
| 低帯域 | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/low_bandwidth.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) |
| 番組表対応 | 6,770 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/epg_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) |
| 複数ホスト | 13,247 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi_host.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) |
| 公式ドメイン | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/official.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) |
| 新規厳選 | 1 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/new_verified.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) |

<details>
<summary>🗺️ 省・地域別 · 31 (M3U / TXT)</summary>

**華北**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**東北**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**華東**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**華中**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**華南**　[广东 · Guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人向け（18+）</summary>

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 成人向け（18+） | 1,047 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/adult.m3u) · [TXT · Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@abfec4020b9ab898f6da4ced878d2bd52c471c9d/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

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
