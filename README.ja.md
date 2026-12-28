<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>世界のライブ放送と番組表 · 複数拠点で検査 · 毎日 4 回更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[モニター・QR コード](https://qingyan1012.github.io/streamtv-sources/)　·　[視聴する](#subscribe)　·　[検査結果](#health)　·　[公開履歴](#history)　·　[分類](#catalog)　·　[視聴ガイド](#players)　·　[導入](#setup)　·　[更新履歴](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-ja.svg"><img src="docs/dashboard/overview-ja.svg" alt="配信数・チャンネル・高ビットレート・取得元"></picture>

**更新**　2026-12-28 09:37 (UTC+8)　·　**20,183** チャンネル　·　**35,944** 配信

<a name="subscribe"></a>

## ![視聴と QR コード](docs/dashboard/part-1-ja.svg)

**すぐに視聴 · M3U**　[テレビ](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[スマホ](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[海外](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[旅行](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[高画質](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。

スマホでは接続地域に合わせて選びます。旅行中は両地域で同時期に確認したリスト、回線に余裕があれば HD を選びます。

長期利用には公開ごとに更新される固定 URL を登録してください。リンクと QR はファイル別の検査結果に従います。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz)

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国本土向け 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| 中国本土以外向け | 33,123 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| 両地域対応 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| テレビ向け厳選 | 1,306 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| 全チャンネル | 35,944 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| 中国本土向け HD 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| 海外向け HD | 20,852 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) |
| 海外・安定版 | 25,836 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*未配信 · 中国本土・安定版 🟡 / 両地域・安定版 🟡 / 香港 / 香港 HD / 香港・安定版 / 香港と海外*

<details>
<summary>M3U 読み取り・クリックで拡大</summary>

<table>
<tr><td align="center"><a href="docs/qr/raw/domestic.png"><img src="docs/qr/raw/domestic.png" width="144" alt="domestic M3U"></a><br>中国本土向け · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>中国本土以外向け · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/global.png"><img src="docs/qr/raw/global.png" width="144" alt="global M3U"></a><br>両地域対応 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>テレビ向け厳選 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/live.png"><img src="docs/qr/raw/live.png" width="144" alt="live M3U"></a><br>全チャンネル · GitHub Raw</td><td align="center"><a href="docs/qr/raw/domestic_hq.png"><img src="docs/qr/raw/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>中国本土向け HD · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/overseas_hq.png"><img src="docs/qr/raw/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>海外向け HD · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>海外・安定版 · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>URL とミラー</summary>

**中国本土向け** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**中国本土以外向け** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**両地域対応** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**テレビ向け厳選** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**全チャンネル** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**中国本土向け HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**海外向け HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**海外・安定版** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt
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
| 検査 (UTC+8) | 2026-12-21 09:09 | — | 2026-12-28 09:29 |
| 通過 / 検査 | 2,587 / 17,740 | — | 42,562 / 82,283 |
| 通過率 | 14.58% | — | 51.73% |
| 検査率 | 17.65% | — | 100.00% |
| デコード成功 / 標本 | 36 / 100 | — | 64 / 100 |
| チャンネル | 1172 | — | 21238 |
| 安定配信 | 0 | — | 25836 |
| 他地域でも合格 | — | — | — |

配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。

![安定性と検査率](docs/dashboard/health-ja.svg)

最初の 2 項目は安定した配信先または複数ホストを持つ局の割合です。全体は重複除外後の URL、拠点別は各候補数が分母です。

### 7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合 · 49.65%

![7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合](docs/dashboard/trends-ja.svg)

各点は公開 1 回分です。全区分の正常配信数を重複除外後に検査した URL 数で割ります。空白は記録なしです。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 直近 7 回の公開

| 公開 (UTC+8) | 配信 | 追加 / 削除 | 候補採用率 |
|---|---:|---:|---:|
| 12-28 09:37 | 35,944 | +6,670 / −3,724 | 49.65% (-6.64 pp) |
| 12-28 03:37 | 32,998 | +4,178 / −4,113 | 56.29% (+1.35 pp) |
| 12-27 21:37 | 32,933 | +3,966 / −5,189 | 54.95% (-2.12 pp) |
| 12-27 15:37 | 34,156 | +3,638 / −4,301 | 57.07% (-2.42 pp) |
| 12-27 09:37 | 34,819 | +4,179 / −3,725 | 59.49% (-0.86 pp) |
| 12-27 03:37 | 34,365 | +4,402 / −3,897 | 60.35% (+2.06 pp) |
| 12-26 21:37 | 33,860 | +4,020 / −4,525 | 58.28% (-1.10 pp) |

一時パラメータを含む URL で比較します。pp はパーセントポイントです。

### 再検査と安定性

> ⚠️ 国内受取未確認。前回分を維持 · 前回検査 2026-12-21 09:09

海外からの再検査 **92.0% (92/100)** · URL 維持率 **88.71%** · 公開遅延 **1 s**

候補率は別枠を含み、再生率とは異なります。下表は当回有効なノードの通常 URL 検査で集計します。

30 日の記録 · 国内結果取得 **6.5% (2/31)** · 定刻公開（遅延 60 秒未満） **64.5% (20/31)**

| ノード | 7d | 30d | 隔離 |
|---|---:|---:|---:|
| 中国本土向け | — | — | — |
| 香港 | — | — | — |
| 中国本土以外向け | 58.4% (1,127,961/1,930,048) | 57.5% (1,165,971/2,027,764) | 98789 |

安定版は今回合格、7 日で 3 回以上かつ 80% 以上、30 日で 70% 以上。導入時から集計。

**Gcore CDN** · 33/113 推奨可能 · 2026-12-28 11:45 UTC+8 · [JSON](docs/dashboard/delivery.json)

| ミラー | 合格 | 優先 | 中央値 | 最大経過 | 最大連続失敗 | 最終復旧 |
|---|---|---|---|---|---|---|
| Gcore | 33/113 | 0 | 120 ms | 517 min | 49 | 2026-12-28 11:45 |
| GitHub Raw | 113/113 | 113 | 171 ms | — | 0 | 2026-12-28 03:52 |
| Fastly | 49/113 | 0 | 207 ms | 618 min | 43 | 2026-12-28 10:37 |
| jsDelivr | 113/113 | 0 | 584 ms | 14 min | 0 | 2026-12-28 10:07 |
| Gcore SHA | 113/113 | 0 | 580 ms | 9 min | 0 | 2026-12-28 09:52 |
| Fastly SHA | 113/113 | 0 | 377 ms | 57 min | 0 | — |

2 回合格で復帰します。SHA は当回限りです。継続利用は Pages へ。 · [30d JSON](docs/dashboard/mirror-history.json)

| ミラー | 一致率 | 推奨可能 | 変更分一致 | 確認中 | 最大遅延回数 | 通信エラー | 30 日平均復旧 |
|---|---|---|---|---|---|---|---|
| Gcore | 29.2% | 29.2% | 21.57% | 0 | 3 | — | 5806.4 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Fastly | 43.36% | 43.36% | 37.25% | 0 | 2 | — | 1816.8 s |
| jsDelivr | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Gcore SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | — |
| Fastly SHA | 100.0% | 100.0% | 100.0% | 0 | — | — | — |

直近 7 回の同期率 · GitHub Raw 100.0% / jsDelivr 99.62% / Fastly 41.59% / Gcore 35.78% / Gcore SHA 100.0% / Fastly SHA 100.0%

30 日間の復帰順位（中央値秒、件数） · Fastly 1817s (38) / Gcore 5804s (22)

<details><summary>遅延上位 10 件（回）</summary>

- Gcore · epg_upstream.txt · 3
- Gcore · playlists/cn_ipv6.m3u · 3
- Gcore · playlists/en.m3u · 3
- Gcore · playlists/overseas_stable.txt · 3
- Gcore · playlists/provinces/anhui.txt · 3
- Gcore · playlists/provinces/chongqing.m3u · 3
- Gcore · playlists/provinces/chongqing.txt · 3
- Gcore · playlists/provinces/fujian.m3u · 3
- Gcore · playlists/provinces/guangdong.txt · 3
- Gcore · playlists/provinces/guangxi.txt · 3

</details>

> ⚠️ 同期確認まで代替リンクに切り替えています。

<details><summary>CDN · 79</summary>

- live.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/live.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/live.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)
- epg.xml.gz · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/overseas.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u)
- epg_upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg_upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg_upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg_upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/epg_upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg_upstream.txt)
- playlists/cn.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u)
- playlists/cn_cctv.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_cctv.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_cctv.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt)
- playlists/cn_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv4.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u)
- playlists/cn_ipv4.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv4.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt)
- playlists/cn_ipv6.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv6.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_ipv6.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u)
- playlists/cn_lite.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_lite.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)
- playlists/cn_local.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u)
- playlists/cn_local.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_local.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt)
- playlists/cn_third.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u)
- playlists/cn_third.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/cn_third.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt)
- playlists/en.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u)
- playlists/en.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/en.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt)
- playlists/ja.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u)
- playlists/ja.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ja.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt)
- playlists/ko.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u)
- playlists/ko.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/multi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u)
- playlists/multi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/overseas.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)
- playlists/overseas_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)
- playlists/overseas_stable.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/overseas_stable.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/anhui.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)
- playlists/provinces/anhui.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/anhui.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.txt)
- playlists/provinces/beijing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/beijing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/beijing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.txt)
- playlists/provinces/chongqing.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)
- playlists/provinces/chongqing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/fujian.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)
- playlists/provinces/fujian.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/fujian.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.txt)
- playlists/provinces/guangdong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)
- playlists/provinces/guangdong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangdong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.txt)
- playlists/provinces/guangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)
- playlists/provinces/guangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.txt)
- playlists/provinces/guizhou.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hainan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hainan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.txt)
- playlists/provinces/hebei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/heilongjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)
- playlists/provinces/heilongjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/hubei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hubei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hubei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.txt)
- playlists/provinces/hunan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hunan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/hunan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.txt)
- playlists/provinces/jiangsu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)
- playlists/provinces/jiangsu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/jiangxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)
- playlists/provinces/jiangxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jiangxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.txt)
- playlists/provinces/jilin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)
- playlists/provinces/jilin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/jilin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.txt)
- playlists/provinces/liaoning.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)
- playlists/provinces/liaoning.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/liaoning.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.txt)
- playlists/provinces/ningxia.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/ningxia.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/ningxia.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.txt)
- playlists/provinces/qinghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)
- playlists/provinces/qinghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shaanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shaanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)
- playlists/provinces/shandong.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shandong.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shandong.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.txt)
- playlists/provinces/shanghai.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)
- playlists/provinces/shanghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.txt)
- playlists/provinces/shanxi.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)
- playlists/provinces/shanxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/sichuan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)
- playlists/provinces/sichuan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/sichuan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.txt)
- playlists/provinces/tianjin.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)
- playlists/provinces/tianjin.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/tianjin.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.txt)
- playlists/provinces/xinjiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)
- playlists/provinces/xinjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xizang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/xizang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.txt)
- playlists/provinces/yunnan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)
- playlists/provinces/yunnan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/yunnan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.txt)
- playlists/provinces/zhejiang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)
- playlists/provinces/zhejiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/provinces/zhejiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.txt)
- playlists/zh.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u)
- playlists/zh.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/playlists/zh.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt)
- upstream.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/upstream.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/upstream.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/upstream.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@2540924e42c7d15d8d06200d93c39592aacbd2a9/upstream.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/upstream.txt)

</details>

<details>
<summary>収集統計とミラー</summary>

重複除外後 300,639 · 検査済み 90,283 · 未検査 210,356

稼働中の取得元 323/327 · 収集 841,191 · 検査後の重複除外 44,827 · 高ビットレート 21,995 · 番組数 110,000

[M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ ページ上部へ](#top)

<a name="catalog"></a>

## ![チャンネルと地域](docs/dashboard/part-3-ja.svg)

![配信と使用言語の内訳](docs/dashboard/distribution-ja.svg)

左は配信グループ別、右は言語別の内訳です。同じ局に複数の配信があります。国際は番組分類です。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国チャンネル | 28,601 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| CCTV・CGTN | 3,046 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| 衛星・地方局 | 4,568 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| その他の中国語放送 | 20,987 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| 中国語 HD・高ビットレート | 14,982 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| 中国語 IPv4 | 28,601 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| 中国語 IPv6 | 1,734 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| 中国語 | 28,603 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| 英語 | 1,173 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| 日本語 | 341 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| 韓国語 | 279 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| その他の言語 | 5,548 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

<details>
<summary>🗺️ 省・地域別 · 31 (M3U / TXT)</summary>

**華北**　[北京 · Beijing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**東北**　[辽宁 · Liaoning](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**華東**　[上海 · Shanghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**華中**　[河南 · Henan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**華南**　[广东 · Guangdong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**西南**　[重庆 · Chongqing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**西北**　[陕西 · Shaanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 成人向け（18+）</summary>

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 成人向け（18+） | 5,010 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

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
