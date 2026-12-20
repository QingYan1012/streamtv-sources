[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>전 세계 실시간 TV와 편성표 · 두 지역 검사 · 하루 네 번 업데이트</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[모니터링 및 QR 코드](https://qingyan1012.github.io/streamtv-sources/)　·　[구독](#subscribe)　·　[검사 결과](#health)　·　[분류](#catalog)　·　[사용법](#players)　·　[설치](#setup)　·　[업데이트 기록](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
![스트림·채널·고비트레이트·활성 소스](docs/dashboard/overview-ko.svg)

**업데이트**　2026-12-20 21:37 (UTC+8)　·　**16,494** 개 채널　·　**29,370** 개 스트림

<a name="subscribe"></a>

## 📡 빠른 구독

M3U 링크를 복사해 플레이어에 등록하세요. 지원하는 TV 박스에서는 TXT도 사용할 수 있습니다. CDN 갱신이 늦으면 GitHub Raw를 사용하세요.

가정용 TV는 TV 박스 추천 목록으로 시작하세요. 두 지역 공통 목록에는 같은 회차에 양쪽 검사를 통과한 주소만 포함됩니다. HD는 더 넓은 대역폭이 필요합니다.

| 재생목록 | 스트림 | CDN | GitHub Raw |
|---|---:|---|---|
| 중국 본토용 | 2,883 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) |
| 중국 본토 외 지역용 | 26,740 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) |
| 두 지역 공통 | 2,480 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) |
| TV 박스 추천 | 1,292 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) |
| 전체 채널 | 29,370 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) |
| 중국 본토 HD | 1,034 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) |
| 해외 HD | 16,623 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) |

<details>
<summary>주소 복사 및 미러</summary>

**중국 본토용** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt
```

**중국 본토 외 지역용** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt
```

**두 지역 공통** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt
```

**TV 박스 추천** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt
```

**전체 채널** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt
```

**중국 본토 HD** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt
```

**해외 HD** · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) (Fastly)

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt
```

</details>

<a name="health"></a>

## 📶 지역별 검사

![지역별 통과율](docs/dashboard/nodes-ko.svg)

| 노드 | 상태 | 통과 / 검사 | 통과율 | 디코딩 성공 / 표본 | 검사 시각 (UTC+8) |
|---|---|---:|---:|---:|---|
| 중국 본토 | 🟢 갱신됨 | 3,296 / 99,461 | 3.31% | 0 / 6 | 2026-12-20 21:19 |
| 해외 | 🟢 갱신됨 | 33,688 / 99,461 | 33.87% | — | 2026-12-20 21:10 |

미디어 데이터 검사와 별도로 FFmpeg가 세 프레임을 디코딩하는지 표본 검사합니다. 대시는 데이터 없음, 노란색은 이전 결과를 뜻합니다.

### 7일 및 30일 · 검사한 URL 대비 중복 제거 후 정상 스트림 비율 · 34.17%

![7일 및 30일 · 검사한 URL 대비 중복 제거 후 정상 스트림 비율](docs/dashboard/trends-ko.svg)

점 하나는 게시 한 회차입니다. 전체 분류의 중복 제거 후 정상 스트림 수를 검사한 URL 수로 나눈 값입니다. 빈 구간은 기록이 없습니다. [JSON](docs/dashboard/history.json)

<details>
<summary>수집 통계 및 미러</summary>

고유 URL 205,098 · 검사 107,461 · 미검사 97,637

활성 소스 321/327 · 수집 713,815 · 통과 후 중복 제거 36,721 · 고비트레이트 17,856 · 프로그램 110,000

Fastly · [M3U](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

<a name="catalog"></a>

## 🗂️ 채널 분류

| 재생목록 | 스트림 | CDN | GitHub Raw |
|---|---:|---|---|
| 중국 채널 모음 | 23,291 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) |
| CCTV 및 CGTN | 3,486 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) |
| 위성 및 지역 방송 | 3,605 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) |
| 기타 중국어 채널 | 16,200 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) |
| 중국어 HD 및 고화질 | 11,928 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) |
| 중국어 IPv4 | 23,291 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) |
| 중국어 IPv6 | 1,563 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) |
| 중국어 | 23,293 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) |
| 영어 | 1,092 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) |
| 일본어 | 190 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) |
| 한국어 | 245 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) |
| 기타 언어 | 4,550 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) |

<details>
<summary>🗺️ 성·지역별 구독 · 31 (M3U / TXT)</summary>

**화북**　[北京 · Beijing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.txt)　/　[天津 · Tianjin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/tianjin.txt)　/　[河北 · Hebei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt)　/　[山西 · Shanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt)　/　[内蒙古 · Neimenggu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.txt)

**동북**　[辽宁 · Liaoning](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/liaoning.txt)　/　[吉林 · Jilin](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jilin.txt)　/　[黑龙江 · Heilongjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/heilongjiang.txt)

**화동**　[上海 · Shanghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanghai.txt)　/　[江苏 · Jiangsu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt)　/　[浙江 · Zhejiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/zhejiang.txt)　/　[安徽 · Anhui](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/anhui.txt)　/　[福建 · Fujian](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/fujian.txt)　/　[江西 · Jiangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangxi.txt)　/　[山东 · Shandong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.txt)

**화중**　[河南 · Henan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt)　/　[湖北 · Hubei](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.txt)　/　[湖南 · Hunan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.txt)

**화남**　[广东 · Guangdong](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangdong.txt)　/　[广西 · Guangxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guangxi.txt)　/　[海南 · Hainan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.txt)

**서남**　[重庆 · Chongqing](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt)　/　[四川 · Sichuan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/sichuan.txt)　/　[贵州 · Guizhou](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt)　/　[云南 · Yunnan](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/yunnan.txt)　/　[西藏 · Xizang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.txt)

**서북**　[陕西 · Shaanxi](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt)　/　[甘肃 · Gansu](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt)　/　[青海 · Qinghai](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt)　/　[宁夏 · Ningxia](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.txt)　/　[新疆 · Xinjiang](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.m3u) [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt)

</details>

<details>
<summary>🔞 성인 전용 (18+)</summary>

| 재생목록 | 스트림 | CDN | GitHub Raw |
|---|---:|---|---|
| 성인 전용 (18+) | 4,996 | [M3U](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) | [M3U](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) |

</details>
<!-- STATS_END -->

<a name="players"></a>

## 📺 플레이어 사용법

위 표에서 링크를 복사하세요. 자동으로 갱신하려면 네트워크 재생목록으로 등록하세요. 내려받은 파일에는 저장 시점의 내용만 있습니다.

**TV 및 셋톱박스**　휴대폰에서 [포털](https://qingyan1012.github.io/streamtv-sources/)을 열고 TV 박스용 목록을 선택하세요. TV 앱에 M3U 주소를 입력하거나 지원하는 경우 QR 코드로 가져오세요. 채널을 재생한 뒤 자동 갱신을 켜세요.

**휴대폰 및 태블릿**　M3U를 길게 눌러 링크를 복사한 후 IPTV 앱에서 URL로 새 목록을 추가하세요. 목록이 비어 있으면 같은 행의 GitHub Raw를 사용하세요.

**PC**　M3U 지원 플레이어의 네트워크 스트림에 URL을 입력하세요. 재생목록에서 채널을 바꿀 수 있으며 같은 이름은 보통 다른 경로입니다.

## 🗓️ 전자 편성표 · EPG

플레이어의 편성표 설정에 아래 XMLTV 주소를 붙여 넣으세요. 지원하는 플레이어는 M3U 헤더에서도 편성표를 불러옵니다.

```text
https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [편성표 출처](epg_upstream.txt)

## 🛰️ 업데이트 일정

하루 네 번, 게시 한 시간 전부터 준비합니다. 아래는 베이징 시간(UTC+8)입니다. 대기열이나 네트워크, 캐시 상태에 따라 반영이 늦어질 수 있습니다.

| 단계 | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 수집 시작 | 02:37 | 08:37 | 14:37 | 20:37 |
| 게시 예정 | 03:37 | 09:37 | 15:37 | 21:37 |

### 두 노드의 검사 흐름

```mermaid
flowchart TD
    A["수집 및 중복 제거"] --> B["중국 본토"]
    A --> C["GitHub Actions"]
    B --> D["domestic / domestic_hq"]
    C --> E["overseas / overseas_hq"]
    B --> F["global"]
    C --> F
    classDef source fill:#122846,stroke:#72cbff,color:#fff
    classDef cn fill:#0b4947,stroke:#56e1bd,color:#fff
    classDef os fill:#372c67,stroke:#bfabff,color:#fff
    classDef shared fill:#563716,stroke:#ffc36a,color:#fff
    class A source
    class B,D cn
    class C,E os
    class F shared
```

공개 저장소와 색인, 재생목록에서 주소를 수집합니다. 두 노드가 미디어 조각을 각각 검사하고 지연 시간과 최근 안정성에 따라 순위를 정합니다. 본토 노드 결과가 없으면 본토용과 공통 목록의 이전 버전을 유지합니다. 링크는 첫 게시 후 표시됩니다.

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

**경로 선택**　지연 시간 구간별로 최근 두 번 모두, 최근 여덟 번 중 네 번 이상 통과한 경로를 우선합니다. 장애에 대비해 다른 호스트의 주소도 보관합니다.

**HD 기준**　영상이 2.5 Mbps, 세로 1080픽셀, 50 fps 중 한 가지 이상을 충족하면 포함됩니다. 추정치나 재생목록 정보가 사용될 수 있습니다.

<a name="setup"></a>

## 🛠️ 설치 및 문제 해결

[Windows 및 Linux 노드(중국어)](docs/regional-node.md)　·　[Docker 포털(중국어)](docs/docker.md)

<details>
<summary>로컬 포털은 어떻게 실행하나요?</summary>

```bash
git clone https://github.com/QingYan1012/streamtv-sources.git
cd streamtv-sources
docker compose up -d --build
```

[로컬 포털](http://localhost:8080/)을 여세요. 컨테이너는 빌드 시점의 파일을 제공합니다. 최신 버전을 받아 다시 빌드하면 갱신됩니다.

</details>

<details>
<summary>검은 화면, 끊김 또는 갱신 지연이 발생하면?</summary>

1. 화면이 나오지 않으면 같은 채널의 다른 주소를 시도하세요. IPv6를 지원하지 않으면 IPv4를 선택하세요.
2. 끊김이 잦으면 낮은 비트레이트를 선택하세요. 지역과 네트워크에 따라 재생 상태가 다를 수 있습니다.
3. 노드의 검사 시각을 확인하고 플레이어 캐시를 갱신하거나 GitHub Raw로 전환하세요.

</details>

## 🤝 기여하기

재생 오류나 잘못 연결된 채널은 [Issues](https://github.com/QingYan1012/streamtv-sources/issues)에 채널명, 목록, 지역, 통신사, 확인 시각과 함께 알려 주세요. 인증 정보가 담긴 URL은 공개하지 마세요. 변경 사항을 제출하기 전에 아래 테스트를 실행하세요.

```bash
python -m unittest discover -s tests -v
```

---

> [!IMPORTANT]
> **면책 조항 및 오픈소스 라이선스**:
> - 모든 자료와 채널 링크는 인터넷 공개 리소스에서 수집되었으며 학습 및 테스트 연구 목적으로만 사용해야 합니다(상업적 이용 금지).
> - 스트리밍 미디어 파일은 저장하지 않습니다. 저작권 침해 삭제 문의는 **chuxinbengui@gmail.com** 으로 연락해 주세요.
> - **[MIT License](LICENSE)** 로 오픈소스 공개됩니다.
