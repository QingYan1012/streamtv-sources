<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>世界のライブ放送と番組表 · 複数拠点で検査 · 毎日 4 回更新</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[モニター・QR コード](https://qingyan1012.github.io/streamtv-sources/)　·　[視聴する](#subscribe)　·　[検査結果](#health)　·　[公開履歴](#history)　·　[分類](#catalog)　·　[視聴ガイド](#players)　·　[導入](#setup)　·　[更新履歴](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-ja.svg"><img src="docs/dashboard/overview-ja.svg" alt="配信数・チャンネル・高ビットレート・取得元"></picture>

稼働中の登録元 353 · 登録済み 366 / 530 · 使用率 69.06% · 新規 +8

**更新**　2027-01-01 04:37 (UTC+8)　·　**25,312** チャンネル　·　**47,421** 配信

<a name="subscribe"></a>

## ![視聴と QR コード](docs/dashboard/part-1-ja.svg)

**すぐに視聴 · M3U**　[テレビ](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[スマホ](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[海外](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[旅行](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[高画質](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

M3U のリンクをプレーヤーに登録します。対応機器では TXT も使えます。CDN の反映が遅い場合は GitHub Raw をお試しください。

スマホでは接続地域に合わせて選びます。旅行中は両地域で同時期に確認したリスト、回線に余裕があれば HD を選びます。

長期利用には公開ごとに更新される固定 URL を登録してください。リンクと QR はファイル別の検査結果に従います。

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz)

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国本土向け | 8,244 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) |
| 中国本土以外向け | 40,509 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) |
| 両地域対応 | 7,790 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) |
| テレビ向け厳選 | 1,297 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) |
| 全チャンネル | 47,421 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) |
| 中国本土向け HD | 3,529 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) |
| 海外向け HD | 21,485 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) |
| 海外・安定版 | 29,892 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) |

*未配信 · 中国本土・安定版 / 両地域・安定版 / 香港 / 香港 HD / 香港・安定版 / 香港と海外*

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

**中国本土向け** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**中国本土以外向け** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**両地域対応** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**テレビ向け厳選** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**全チャンネル** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**中国本土向け HD** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**海外向け HD** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**海外・安定版** · [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)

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
| 状態 | 🟢 更新済み | 無効 | 🟢 更新済み |
| 検査 (UTC+8) | 2027-01-01 04:35 | — | 2027-01-01 04:25 |
| 通過 / 検査 | 11,074 / 28,419 | — | 51,895 / 74,106 |
| 通過率 | 38.97% | — | 70.03% |
| 検査率 | 38.35% | — | 100.00% |
| デコード成功 / 標本 | 49 / 100 | — | 79 / 100 |
| チャンネル | 5009 | — | 24263 |
| 安定配信 | 0 | — | 29892 |
| 他地域でも合格 | 10435 | — | 10435 |

配信データの検査とは別に、FFmpeg で 3 フレームを復号できるか抜き取り検査します。横線はデータなし、黄色は前回分です。

![安定性と検査率](docs/dashboard/health-ja.svg)

最初の 2 項目は安定した配信先または複数ホストを持つ局の割合です。全体は重複除外後の URL、拠点別は各候補数が分母です。

### 7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合 · 57.95%

![7 日・30 日間の検査済み URL に対する重複除外後の正常配信の割合](docs/dashboard/trends-ja.svg)

各点は公開 1 回分です。全区分の正常配信数を重複除外後に検査した URL 数で割ります。空白は記録なしです。 [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 直近 7 回の公開

| 公開 (UTC+8) | 配信 | 追加 / 削除 | 候補採用率 |
|---|---:|---:|---:|
| 01-01 04:37 | 47,421 | +7,995 / −4,422 | 57.95% (+4.22 pp) |
| 12-31 21:37 | 43,848 | +5,809 / −7,939 | 53.73% (-3.83 pp) |
| 12-31 15:37 | 45,978 | +5,054 / −6,239 | 57.56% (-1.01 pp) |
| 12-31 09:37 | 47,163 | +6,062 / −4,948 | 58.57% (+1.40 pp) |
| 12-31 03:37 | 46,049 | +6,454 / −4,934 | 57.18% (+2.96 pp) |
| 12-30 21:37 | 44,529 | +5,888 / −7,229 | 54.22% (-1.06 pp) |
| 12-30 15:37 | 45,870 | +4,558 / −7,772 | 55.28% (-3.38 pp) |

一時パラメータを含む URL で比較します。pp はパーセントポイントです。

### 再検査と安定性

海外からの再検査 **98.0% (98/100)** · URL 維持率 **89.92%** · 公開遅延 **3629 s**

候補率は別枠を含み、再生率とは異なります。下表は当回有効なノードの通常 URL 検査で集計します。

> ⚠️ 予定時刻を超過 · 60 min

#### 直近 7 回の準備時間（秒）

| UTC+8 | 収集 | 選別 | 検査 | 出力・地域検査 | 合計 |
|---|---:|---:|---:|---:|---:|
| 2027-01-01 04:37 | 201.3 | 27.2 | 773.9 | 700.8 | 1703.2 |
| 2026-12-31 21:37 | 170.6 | 17.1 | 782.6 | 789.0 | 1759.3 |
| 2026-12-31 15:37 | 195.9 | 16.9 | 801.8 | 254.9 | 1269.5 |
| 2026-12-31 09:37 | 137.3 | 13.4 | 704.3 | 210.6 | 1065.6 |
| 2026-12-31 03:37 | 146.5 | 13.8 | 615.9 | 243.1 | 1019.3 |
| 2026-12-30 21:37 | 159.0 | 18.9 | 770.1 | 244.1 | 1192.0 |
| 2026-12-30 15:37 | 189.5 | 15.7 | 706.9 | 231.2 | 1143.3 |

配信元ランク · S 141 / A 180 / B 36 / C 1 / D 9

#### 今回の貢献

配信元別（除外 / 成人 / 新規指紋 / 一時保留） · 8150 / 33744 / 276 / 1477

新規局（初回 / 2 回目 / 3 回連続 / 中断） · 2149 / 1941 / 1168 / 608

| 配信元 | 掲載 | 独自 | 新規配信 | 新規局 | 新規局とホストの組 | 安定配信 |
|---|---:|---:|---:|---:|---:|---:|
| 全体 | 47421 | — | 7995 | 2149 | 7390 | 25347 |
| CCSH/IPTV | 11386 | 1450 | 916 | 524 | 873 | 7509 |
| luochen1975/2026myvt2 | 9317 | 4720 | 1760 | 264 | 1560 | 4644 |
| Tarke4618/iptv | 8420 | 4085 | 878 | 417 | 776 | 5934 |
| allvinhsw/iptv-live | 7266 | 646 | 558 | 207 | 461 | 5101 |
| gjx0753/live | 5963 | 343 | 578 | 97 | 485 | 3810 |
| alvendarthy/tv-live | 5162 | 177 | 356 | 100 | 266 | 3718 |
| pq0000/iptv-auto | 5142 | 2 | 344 | 132 | 289 | 3656 |
| cheney-hub/tvbox-feed | 4780 | 38 | 327 | 124 | 325 | 3436 |
| duckkota/iptv | 4249 | 5 | 295 | 102 | 305 | 2949 |
| Zaman-Topu/Ip-tv-Collection | 4211 | 17 | 235 | 110 | 227 | 3075 |
| dong20210702/tv-live-aggregator | 4203 | 100 | 361 | 174 | 292 | 2648 |
| aamm308/iptv-playlist | 4158 | 3690 | 782 | 177 | 736 | 1371 |
| qingtingjjjjjjj/iptv-API | 3931 | 115 | 440 | 4 | 392 | 2283 |
| cs3306/IPTV-Sources | 3644 | 635 | 903 | 339 | 966 | 2052 |
| LiuQ780/m3utv | 3532 | 7 | 190 | 82 | 160 | 2477 |
| iptv-org/iptv | 3184 | 0 | 111 | 62 | 109 | 2286 |
| dearbulut/iptv | 2925 | 0 | 101 | 64 | 103 | 2099 |
| HQX8888/IPTV-cs | 2502 | 763 | 911 | 675 | 909 | 1224 |
| JE668/iptv-api | 2000 | 9 | 134 | 72 | 102 | 1413 |
| zqhtym/output | 1997 | 109 | 135 | 13 | 111 | 1791 |

外部順位から除外した再収録 · 30369

再検査 / 復帰 / 配信数 · 19 / 4 / 159

<details><summary>独自 · Top 20</summary>

1. luochen1975/2026myvt2 · 4720
2. Tarke4618/iptv · 4085
3. aamm308/iptv-playlist · 3690
4. CCSH/IPTV · 1450
5. hebijunge/tvbox-config · 1260
6. freetv.us.ci@0c2686a9 · 788
7. HQX8888/IPTV-cs · 763
8. allvinhsw/iptv-live · 646
9. cs3306/IPTV-Sources · 635
10. zhongyuan689/20260627iptv · 575
11. wangjiayun110-art/iptv-web · 522
12. guangzhongliou/iptv-list · 361
13. gjx0753/live · 343
14. gclgg/iptv-api · 301
15. vinkerq/iptv-api · 295
16. tzk426/iptv-api3 · 273
17. 4kings6114/IPTV · 257
18. qaz1371041/iptv-api-1 · 247
19. JE668/m3u-checker-max · 238
20. LIUJEI/ZBTV · 213

</details>

<details><summary>新規局 · Top 20</summary>

1. HQX8888/IPTV-cs · 675
2. CCSH/IPTV · 524
3. Tarke4618/iptv · 417
4. wangjiayun110-art/iptv-web · 411
5. guangzhongliou/iptv-list · 346
6. cs3306/IPTV-Sources · 339
7. luochen1975/2026myvt2 · 264
8. allvinhsw/iptv-live · 207
9. aamm308/iptv-playlist · 177
10. dong20210702/tv-live-aggregator · 174
11. pq0000/iptv-auto · 132
12. cheney-hub/tvbox-feed · 124
13. zhongyuan689/20260627iptv · 123
14. Zaman-Topu/Ip-tv-Collection · 110
15. duckkota/iptv · 102
16. alvendarthy/tv-live · 100
17. jygldj/dxdszb · 100
18. gjx0753/live · 97
19. LiuQ780/m3utv · 82
20. JE668/iptv-api · 72

</details>

<details><summary>重点・観察ファイル</summary>

**10000ge10000/iptv-api** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 17

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f057a921 | — / — / — | — | 17 | 0.09 | 掲載 | — |

**alantang1977/IPTV_SuperA** · 1 ファイル · HTTP(S) 791 · 通過 1/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| cefa23d0 | 791 / 59 / 9 | 1/12 | 0 | 0.54 | 通過あり | — |

**cs3306/IPTV-Sources** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 3644

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| f2eea878 | — / — / — | — | 3644 | 0.77 | 掲載 | — |

**hujingguang/ChinaIPTV** · 1 ファイル · HTTP(S) 59 · 通過 3/12 · 掲載 0

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| a928cc1c | 59 / 32 / 0 | 3/12 | 0 | 0.25 | 通過あり | — |

**ouomj/my-iptv** · 1 ファイル · HTTP(S) — · 通過 — · 掲載 277

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| 97ce0cca | — / — / — | — | 277 | 0.07 | 掲載 | — |

**xisohi/CHINA-IPTV** · 42 ファイル · HTTP(S) 794 · 通過 8/72 · 掲載 8

| ファイル | HTTP(S) / HTTPS / RTSP | 通過/検査 | 掲載 | 取得秒数 | 状態 | 再検査可 UTC+8 |
|---|---:|---:|---:|---:|---|---|
| anhui/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| anhui/mobile.txt | 239 / 0 / 0 | — | 0 | — | 当ノード通過なし | 01-01 03:37 |
| anhui/telecom.txt | 108 / 6 / 0 | 0/12 | 0 | 0.08 | 当ノード通過なし | 01-01 09:37 |
| anhui/unicom.txt | 17 / 13 / 0 | 8/12 | 8 | 0.23 | 掲載 | — |
| beijing/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| beijing/mobile.txt | 180 / 0 / 0 | 0/12 | 0 | 0.15 | 当ノード通過なし | 01-01 09:37 |
| beijing/telecom.txt | 0 / — / 0 | — | 0 | 0.15 | 空テンプレート | 01-08 03:37 |
| beijing/unicom.txt | 0 / — / 178 | — | 0 | 0.16 | RTSP のみ | 01-08 03:37 |
| chongqing/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| fujian/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| gansu/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guangdong/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guangxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| guizhou/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hainan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hebei/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| heilongjiang/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| heilongjiang/mobile.txt | 92 / 0 / 0 | 0/12 | 0 | 0.14 | 当ノード通過なし | 01-01 09:37 |
| heilongjiang/telecom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-07 21:37 |
| heilongjiang/unicom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-07 21:37 |
| henan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| henan/mobile.txt | 144 / 0 / 0 | 0/12 | 0 | 0.14 | 当ノード通過なし | 01-01 09:37 |
| henan/telecom.txt | 253 / 0 / 0 | 0/12 | 0 | 0.14 | 当ノード通過なし | 01-01 09:37 |
| henan/unicom.txt | 0 / — / 0 | — | 0 | — | 空テンプレート | 01-07 21:37 |
| hubei/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| hunan/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| jiangxi/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| jilin/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
| liaoning/broadent.txt | — / — / — | — | 0 | — | ファイルなし | 01-07 21:37 |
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

予備 **23** · 復帰待ち **32** · 重複候補 **33**

<details><summary>配信元ランキング（旧回は最大値） · 7d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| Tarke4618/iptv | 9569 | 79182 |
| CCSH/IPTV | 8737 | 108484 |
| luochen1975/2026myvt2 | 3703 | 75001 |
| allvinhsw/iptv-live | 3472 | 59222 |
| dong20210702/tv-live-aggregator | 3078 | 43292 |
| jygldj/dxdszb | 2952 | 6068 |
| pq0000/iptv-auto | 2557 | 58010 |
| alvendarthy/tv-live | 2550 | 58365 |
| zhongyuan689/20260627iptv | 2500 | 4983 |
| cheney-hub/tvbox-feed | 2457 | 57388 |
| aamm308/iptv-playlist | 2441 | 15246 |
| HQX8888/IPTV-cs | 2397 | 9649 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| Zaman-Topu/Ip-tv-Collection | 2094 | 49147 |
| cs3306/IPTV-Sources | 2092 | 29717 |
| LiuQ780/m3utv | 2067 | 37772 |
| iptv-org/iptv | 1998 | 35658 |
| duckkota.github.io@07730ba2 | 1987 | 32179 |
| duckkota.github.io@087c1578 | 1954 | 32019 |
| iptv-org.github.io@64b7976c | 1934 | 33329 |

</details>

<details><summary>配信元ランキング（旧回は最大値） · 30d</summary>

| 配信元 | 新規局累計 | 安定配信累計 |
|---|---:|---:|
| Tarke4618/iptv | 9569 | 79182 |
| CCSH/IPTV | 8737 | 108484 |
| luochen1975/2026myvt2 | 3703 | 75001 |
| allvinhsw/iptv-live | 3472 | 59222 |
| dong20210702/tv-live-aggregator | 3078 | 43292 |
| jygldj/dxdszb | 2952 | 6068 |
| pq0000/iptv-auto | 2557 | 58010 |
| alvendarthy/tv-live | 2550 | 58365 |
| zhongyuan689/20260627iptv | 2500 | 4983 |
| cheney-hub/tvbox-feed | 2457 | 57388 |
| aamm308/iptv-playlist | 2441 | 15246 |
| HQX8888/IPTV-cs | 2397 | 9649 |
| duckkota.github.io@1140f4a7 | 2341 | 46134 |
| Zaman-Topu/Ip-tv-Collection | 2094 | 49147 |
| cs3306/IPTV-Sources | 2092 | 29717 |
| LiuQ780/m3utv | 2067 | 37772 |
| iptv-org/iptv | 1998 | 35658 |
| duckkota.github.io@07730ba2 | 1987 | 32179 |
| duckkota.github.io@087c1578 | 1954 | 32019 |
| iptv-org.github.io@64b7976c | 1934 | 33329 |

</details>

重点局の追加検査 **41/60** · 連続区間検査 **85**

短い検査の要確認項目 · audio_error 1 / audio_unseen 4 / corrupt 42 / decode_error 13 / no_video 6 / quiet 4 / static 16 / timeout 19 / unavailable 2

30 日の記録 · 国内結果取得 **8.7% (4/46)** · 定刻公開（遅延 60 秒未満） **73.9% (34/46)**

| ノード | 7d | 30d | 隔離 |
|---|---:|---:|---:|
| 中国本土向け | 43.8% (20,358/46,439) | 35.8% (22,945/64,179) | 1451 |
| 香港 | — | — | — |
| 中国本土以外向け | 64.6% (1,288,879/1,995,637) | 60.9% (1,918,610/3,152,327) | 124644 |

安定版は今回合格、7 日で 3 回以上かつ 80% 以上、30 日で 70% 以上。導入時から集計。

Gcore CDN 確認待ち。GitHub Raw を利用してください。

<details>
<summary>収集統計とミラー</summary>

重複除外後 251,861 · 検査済み 90,106 · 未検査 161,755

登録済み取得元 366 · 収集 834,586 · 検査後の重複除外 52,217 · 高ビットレート 25,913 · 番組数 110,000 · 自動登録 / 上限 336/500 · 貢献後に未登録 0

[M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) · [EPG](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [status.json](status.json)

</details>

[↑ ページ上部へ](#top)

<a name="catalog"></a>

## ![チャンネルと地域](docs/dashboard/part-3-ja.svg)

![配信と使用言語の内訳](docs/dashboard/distribution-ja.svg)

左は配信グループ別、右は言語別の内訳です。同じ局に複数の配信があります。国際は番組分類です。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国チャンネル | 35,937 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) |
| CCTV・CGTN | 2,822 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) |
| 衛星・地方局 | 6,217 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) |
| その他の中国語放送 | 26,898 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) |
| 中国語 HD・高ビットレート | 15,541 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) |
| 中国語 IPv4 | 35,937 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) |
| 中国語 IPv6 候補 | 1,521 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) |
| 中国語 | 35,939 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) |
| 英語 | 1,805 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) |
| 日本語 | 238 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) |
| 韓国語 | 286 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) |
| その他の言語 | 9,153 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) |

### IPv6 とデュアルスタック

IPv6 の 6 種類を毎回同時に公開します。0 件は空のリストです。全候補には未検証の配信も含みます。新規採用は今回の通信方式別検査に合格した配信のみ。デュアルは両方の合格分です。IPv6 未接続時は未検査。

⚠️ IPv6 は 2 回以上未検査

接続障害時は検証済みの配信を最長 24 時間維持します。

中国語候補局 / 配信元 · 472 / 48 · 全言語の合格局 · —

**IPv4** · 192/247 (77.73%) · 直近 7 回 · 90.36% → 88.71% → 82.47% → 80.24% → 80.31% → 80.16% → 77.73%

**IPv6** · 未検査 · 直近 7 回 · — → — → — → — → — → — → —

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 中国語 IPv6 厳選 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) |
| IPv6 高画質 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) |
| IPv6 衛星局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) |
| IPv6 地方局 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) |
| IPv6 中国語以外 · 未検査 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) |
| デュアルスタック厳選 | 184 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) |

### 品質と冗長化

番組表（補正前 → 補正後 / 全体） · 5,392 → 6,558 / 47,421

デコード成功 / 検査 · 32 / 48

各局最大 3 ホスト。画質はデコードした標本に限定し、0 は該当なし。

| プレイリスト | 配信数 | 固定 URL | 推奨 | 予備 |
|---|---:|---|---|---|
| 各局 1 回線 | 25,219 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_one.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_one.txt) |
| 各局最大 3 回線 | 34,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/best_three.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/best_three.txt) |
| 長期安定 | 22,058 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ultra_stable.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ultra_stable.txt) |
| 低遅延 | 21,879 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_latency.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_latency.txt) |
| 検証済み HD | 3 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_hd.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_hd.txt) |
| 検証済み 4K | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/verified_4k.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/verified_4k.txt) |
| テレビ向け | 14 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/tv_compatible.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/tv_compatible.txt) |
| 低帯域 | 6 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/low_bandwidth.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/low_bandwidth.txt) |
| 番組表対応 | 6,526 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/epg_verified.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/epg_verified.txt) |
| 複数ホスト | 14,564 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi_host.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi_host.txt) |
| 公式ドメイン | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/official.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/official.txt) |
| 新規厳選 | 1 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/new_verified.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/new_verified.txt) |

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
| 成人向け（18+） | 797 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT · Pages](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) |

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
