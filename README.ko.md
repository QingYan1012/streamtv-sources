<a name="top"></a>

[![StreamTV](docs/dashboard/banner.svg)](https://qingyan1012.github.io/streamtv-sources/)

<p align="center"><strong>전 세계 실시간 TV와 편성표 · 지역별 검사 · 하루 네 번 업데이트</strong></p>

[简体中文](README.md)　·　[English](README.en.md)　·　[日本語](README.ja.md)　·　[한국어](README.ko.md)

[![Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml/badge.svg?branch=main)](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml) ![M3U and TXT](https://img.shields.io/badge/M3U%20%2B%20TXT-XMLTV-13795b) [![MIT](https://img.shields.io/badge/License-MIT-3659a6)](LICENSE) [![Stars](https://img.shields.io/github/stars/QingYan1012/streamtv-sources?style=flat&color=f1b84b)](https://github.com/QingYan1012/streamtv-sources/stargazers) [![Forks](https://img.shields.io/github/forks/QingYan1012/streamtv-sources?style=flat&color=9b82fc)](https://github.com/QingYan1012/streamtv-sources/forks) [![Last commit](https://img.shields.io/github/last-commit/QingYan1012/streamtv-sources?label=Git&color=139885)](https://github.com/QingYan1012/streamtv-sources/commits/main/)

[모니터링 및 QR 코드](https://qingyan1012.github.io/streamtv-sources/)　·　[구독](#subscribe)　·　[검사 결과](#health)　·　[게시 이력](#history)　·　[분류](#catalog)　·　[사용법](#players)　·　[설치](#setup)　·　[업데이트 기록](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

<!-- STATS_START -->
<picture><source media="(max-width: 600px)" srcset="docs/dashboard/compact-ko.svg"><img src="docs/dashboard/overview-ko.svg" alt="스트림·채널·고비트레이트·활성 소스"></picture>

**업데이트**　2026-12-29 09:37 (UTC+8)　·　**26,380** 개 채널　·　**48,155** 개 스트림

<a name="subscribe"></a>

## ![구독 및 QR 코드](docs/dashboard/part-1-ko.svg)

**빠른 구독 · M3U**　[TV 박스](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u)　/　[모바일](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u)　/　[해외](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u)　/　[여행](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u)　/　[HD](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u)

M3U 링크를 복사해 플레이어에 등록하세요. 지원하는 TV 박스에서는 TXT도 사용할 수 있습니다. CDN 갱신이 늦으면 GitHub Raw를 사용하세요.

휴대폰에서는 현재 네트워크에 맞는 지역을 선택하세요. 여행 중에는 양쪽 검사를 통과한 공통 목록을, 대역폭이 넉넉할 때는 HD를 권장합니다.

자동 갱신은 고정 주소를 사용하세요. 바로가기와 QR은 파일별 검사 결과를 따릅니다.

**EPG** · [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz) · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/epg.xml.gz) · [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/epg.xml.gz)

| 재생목록 | 스트림 | 고정 주소 | 추천 | 예비 |
|---|---:|---|---|---|
| 중국 본토용 🟡 | 2,253 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt) |
| 중국 본토 외 지역용 | 40,839 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt) |
| 두 지역 공통 🟡 | 2,126 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/global.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt) |
| TV 박스 추천 | 1,301 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt) |
| 전체 채널 | 48,155 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/live.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) |
| 중국 본토 HD 🟡 | 1,077 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/domestic_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt) |
| 해외 HD | 23,201 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt) |
| 해외 안정판 | 29,162 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) |

*아직 제공되지 않음 · 중국 안정판 🟡 / 양 지역 안정판 🟡 / 홍콩 / 홍콩 HD / 홍콩 안정판 / 홍콩 및 해외*

<details>
<summary>M3U QR 코드 · 누르면 확대</summary>

<table>
<tr><td align="center"><a href="docs/qr/raw/domestic.png"><img src="docs/qr/raw/domestic.png" width="144" alt="domestic M3U"></a><br>중국 본토용 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas.png"><img src="docs/qr/raw/overseas.png" width="144" alt="overseas M3U"></a><br>중국 본토 외 지역용 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/global.png"><img src="docs/qr/raw/global.png" width="144" alt="global M3U"></a><br>두 지역 공통 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/cn_lite.png"><img src="docs/qr/raw/cn_lite.png" width="144" alt="cn_lite M3U"></a><br>TV 박스 추천 · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/live.png"><img src="docs/qr/raw/live.png" width="144" alt="live M3U"></a><br>전체 채널 · GitHub Raw</td><td align="center"><a href="docs/qr/raw/domestic_hq.png"><img src="docs/qr/raw/domestic_hq.png" width="144" alt="domestic_hq M3U"></a><br>중국 본토 HD · GitHub Raw</td></tr>
<tr><td align="center"><a href="docs/qr/raw/overseas_hq.png"><img src="docs/qr/raw/overseas_hq.png" width="144" alt="overseas_hq M3U"></a><br>해외 HD · GitHub Raw</td><td align="center"><a href="docs/qr/raw/overseas_stable.png"><img src="docs/qr/raw/overseas_stable.png" width="144" alt="overseas_stable M3U"></a><br>해외 안정판 · GitHub Raw</td></tr>
</table>

</details>

<details>
<summary>주소 복사 및 미러</summary>

**중국 본토용** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic.txt
```

**중국 본토 외 지역용** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas.txt
```

**두 지역 공통** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/global.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/global.txt
```

**TV 박스 추천** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.txt
```

**전체 채널** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt
```

**중국 본토 HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/domestic_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/domestic_hq.txt
```

**해외 HD** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.txt
```

**해외 안정판** · [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt)

```text
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u
https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt
```

</details>

[↑ 맨 위로](#top)

<a name="health"></a>

## ![노드 및 상태](docs/dashboard/part-2-ko.svg)

![지역별 통과율](docs/dashboard/nodes-ko.svg)

[홍콩 노드 설정](docs/hongkong-node.md)

| 지표 | 중국 본토 | 홍콩 | 해외 |
|---|---:|---:|---:|
| 상태 | 🟡 이전 결과 | 비활성 | 🟢 갱신됨 |
| 검사 (UTC+8) | 2026-12-21 09:09 | — | 2026-12-29 08:51 |
| 통과 / 검사 | 2,587 / 17,740 | — | 52,179 / 76,101 |
| 통과율 | 14.58% | — | 68.57% |
| 검사 범위 | 17.65% | — | 100.00% |
| 디코딩 성공 / 표본 | 36 / 100 | — | 79 / 100 |
| 채널 | 1172 | — | 25081 |
| 안정 경로 | 0 | — | 29162 |
| 타 지역도 통과 | — | — | — |

미디어 데이터 검사와 별도로 FFmpeg가 세 프레임을 디코딩하는지 표본 검사합니다. 대시는 데이터 없음, 노란색은 이전 결과를 뜻합니다.

![채널 안정성과 검사 범위](docs/dashboard/health-ko.svg)

앞의 두 항목은 안정적인 경로 또는 여러 호스트가 있는 채널 비율입니다. 전체는 고유 URL 수, 각 노드는 배정된 후보 수가 기준입니다.

### 7일 및 30일 · 검사한 URL 대비 중복 제거 후 정상 스트림 비율 · 63.62%

![7일 및 30일 · 검사한 URL 대비 중복 제거 후 정상 스트림 비율](docs/dashboard/trends-ko.svg)

점 하나는 게시 한 회차입니다. 전체 분류의 중복 제거 후 정상 스트림 수를 검사한 URL 수로 나눈 값입니다. 빈 구간은 기록이 없습니다. [JSON](docs/dashboard/history.json)

<a name="history"></a>

### 최근 게시 7회

| 게시 (UTC+8) | 스트림 | 추가 / 제외 | 후보 통과율 |
|---|---:|---:|---:|
| 12-29 09:37 | 48,155 | +7,200 / −5,976 | 63.62% (+0.99 pp) |
| 12-29 03:37 | 46,931 | +6,310 / −5,763 | 62.64% (+4.16 pp) |
| 12-28 21:37 | 46,384 | +7,391 / −6,043 | 58.48% (-0.69 pp) |
| 12-28 15:37 | 45,036 | +12,669 / −3,577 | 59.16% (+9.51 pp) |
| 12-28 09:37 | 35,944 | +6,670 / −3,724 | 49.65% (-6.64 pp) |
| 12-28 03:37 | 32,998 | +4,178 / −4,113 | 56.29% (+1.35 pp) |
| 12-27 21:37 | 32,933 | +3,966 / −5,189 | 54.95% (-2.12 pp) |

임시 매개변수를 포함한 전체 URL을 비교합니다. pp는 퍼센트포인트입니다.

### 재검사 및 안정성

> ⚠️ 국내 수신 미확인. 이전 결과 유지 · 마지막 검사 2026-12-21 09:09

메인 해외 재검사 **96.0% (96/100)** · 주소 유지율 **87.27%** · 배포 지연 **0 s**

후보 비율에는 별도 목록이 포함되며 재생률과 다릅니다. 현재 결과가 있는 노드의 일반 검사 기준입니다.

#### 최근 7회 준비 시간(초)

| UTC+8 | 수집 | 선별 | 검사 | 패키징 및 지역 검사 | 합계 |
|---|---:|---:|---:|---:|---:|
| 2026-12-29 09:37 | 146.9 | 19.7 | 731.8 | 223.5 | 1121.9 |
| 2026-12-29 03:37 | 167.5 | 13.6 | 856.4 | 222.3 | 1259.8 |
| 2026-12-28 21:37 | 152.5 | 13.1 | 856.5 | 247.2 | 1269.3 |
| 2026-12-28 15:37 | 136.1 | 13.3 | 783.8 | 268.1 | 1201.3 |

소스 등급 · S 93 / A 201 / B 43 / C 7 / D 3

#### 이번 주기 기여도

| 출처 | 게시 | 단독 | 수집 초 | 새 경로 | 새 채널 | 새 채널·호스트 조합 | 안정 경로 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 전체 | 48155 | — | — | 7200 | 2744 | 6749 | 23003 |
| cs3306/IPTV-Sources | 2303 | 0 | 0.55 | 37 | 62 | 77 | 2132 |
| ouomj/my-iptv | 295 | 62 | 0.28 | 62 | 23 | 57 | 13 |
| 10000ge10000/iptv-api | 17 | 1 | 0.23 | 3 | 1 | 3 | 13 |
| hujingguang/ChinaIPTV | 0 | 0 | 0.21 | 0 | 0 | 0 | 0 |
| alantang1977/IPTV_SuperA | 0 | 0 | 0.21 | 0 | 0 | 0 | 0 |

이전 배포 대비이며 출처별 수치는 중복될 수 있습니다.

예비 **22** · 복구 대기 **15** · 중복 후보 **42**

<details><summary>출처 순위 · 7d</summary>

| 출처 | 신규 채널 누계 | 안정 경로 누계 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 4159 | 17194 |
| CCSH/IPTV@abd09eab | 2494 | 30115 |
| jygldj/dxdszb@2c099366 | 1184 | 650 |
| aamm308/iptv-playlist@80f1381b | 1073 | 1829 |
| luochen1975/2026myvt2@18833056 | 969 | 20613 |
| zhongyuan689/20260627iptv@fb8770fe | 808 | 1007 |
| pan.vma.cc@7a59875c | 755 | 134 |
| CCSH/IPTV@98e5b433 | 670 | 570 |
| allvinhsw/iptv-live@ab4de58a | 548 | 14670 |
| dong20210702/tv-live-aggregator@f5c9a578 | 427 | 12681 |

</details>

<details><summary>출처 순위 · 30d</summary>

| 출처 | 신규 채널 누계 | 안정 경로 누계 |
|---|---:|---:|
| Tarke4618/iptv@72c3de63 | 4159 | 17194 |
| CCSH/IPTV@abd09eab | 2494 | 30115 |
| jygldj/dxdszb@2c099366 | 1184 | 650 |
| aamm308/iptv-playlist@80f1381b | 1073 | 1829 |
| luochen1975/2026myvt2@18833056 | 969 | 20613 |
| zhongyuan689/20260627iptv@fb8770fe | 808 | 1007 |
| pan.vma.cc@7a59875c | 755 | 134 |
| CCSH/IPTV@98e5b433 | 670 | 570 |
| allvinhsw/iptv-live@ab4de58a | 548 | 14670 |
| dong20210702/tv-live-aggregator@f5c9a578 | 427 | 12681 |

</details>

주요 채널 추가 검사 **39/60** · 연속 구간 검사 **77**

짧은 표본 재확인 항목 · audio_unseen 1 / corrupt 51 / decode_error 22 / no_video 7 / quiet 1 / segment_error 1 / static 14 / timeout 10 / unavailable 2

30일간 기록 · 국내 수신 **5.7% (2/35)** · 정시 배포 (지연 60초 미만) **68.6% (24/35)**

| 노드 | 7d | 30d | 격리 |
|---|---:|---:|---:|
| 중국 본토용 | — | — | — |
| 홍콩 | — | — | — |
| 중국 본토 외 지역용 | 61.5% (1,216,179/1,978,249) | 58.5% (1,368,071/2,337,819) | 109610 |

안정판은 이번 검사 통과, 7일 3회 이상 및 80% 이상, 30일 70% 이상이 필요합니다. 도입일부터 집계합니다.

**Gcore CDN** · 88/127 추천 가능 · 2026-12-29 09:38 UTC+8 · [JSON](docs/dashboard/delivery.json)

| 미러 | 통과 | 우선 | 중앙값 | 최대 경과 | 최대 연속 실패 | 최근 복구 |
|---|---|---|---|---|---|---|
| Gcore | 88/127 | 0 | 68 ms | 1 min | 25 | 2026-12-29 09:38 |
| GitHub Raw | 127/127 | 127 | 118 ms | — | 0 | — |
| Fastly | 42/127 | 0 | 319 ms | 714 min | 19 | 2026-12-29 09:38 |
| jsDelivr | 124/127 | 0 | 528 ms | 1 min | 1 | 2026-12-29 09:38 |
| Gcore SHA | 119/127 | 0 | 558 ms | — | 1 | — |
| Fastly SHA | 122/127 | 0 | 555 ms | 0 min | 1 | — |

두 번 연속 통과 후 복구됩니다. SHA는 단일 버전이며 구독은 Pages를 사용하세요. · [30d JSON](docs/dashboard/mirror-history.json)

| 미러 | 일치율 | 추천 가능 | 변경 일치 | 확인 중 | 최대 지연 회차 | 요청 오류 | 30일 평균 복구 |
|---|---|---|---|---|---|---|---|
| Gcore | 69.29% | 69.29% | 62.5% | 0 | 3 | http_403 × 1 | 6639.1 s |
| GitHub Raw | 100.0% | 100.0% | 100.0% | 0 | — | — | 381.5 s |
| Fastly | 33.07% | 33.07% | 19.23% | 0 | 3 | http_403 × 1 | 1856.8 s |
| jsDelivr | 97.64% | 97.64% | 98.08% | 0 | 1 | http_403 × 2 | 562.2 s |
| Gcore SHA | 93.7% | 93.7% | 93.27% | 0 | — | http_403 × 8 | 380.5 s |
| Fastly SHA | 96.06% | 96.06% | 96.15% | 0 | — | http_403 × 5 | 373.5 s |

최근 7회 동기화율 · GitHub Raw 100.0% / jsDelivr 99.3% / Fastly 49.23% / Gcore 40.36% / Fastly SHA 99.21% / Gcore SHA 99.1%

30일 복구 순위(초 중앙값, 건수) · Fastly SHA 371.5s (6) / jsDelivr 381.5s (18) / GitHub Raw 381.5s (2) / Gcore SHA 382s (6) / Fastly 1817s (209) / Gcore 3684s (185)

#### 최근 7회(초, 탐색과 수집 병행)

| 배포 | 탐색 | 수집 | 중복 제거 | 검사 | 패키징 | 준비 | 대기 | 전송 | 신규/분 |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 09:37 | 48.57 | 146.88 | 19.67 | 824.25 | 21.7 | 1012.5 | 2455.506 | 9.43 | 426.67 |
| 2026-12-29 03:37 | 35.9 | 167.54 | 13.55 | 957.11 | 15.18 | 1153.38 | 1117.56 | 9.789 | 328.25 |
| 2026-12-28 21:37 | 38.59 | 152.49 | 13.1 | 978.92 | 15.05 | 1159.56 | 2190.81 | 9.672 | 382.44 |
| 2026-12-28 15:37 | 51.98 | 136.05 | 13.29 | 908.81 | 16.21 | 1074.37 | 3772.263 | 9.101 | 707.52 |

**Gcore SHA** · 첫 일치 / 핵심 / 전체(초) · 11.67 / 14.92 / —

**Fastly SHA** · 첫 일치 / 핵심 / 전체(초) · 11.71 / 14.81 / —

<details><summary>지연 상위 10개(회)</summary>

- Gcore · playlists/cn_lite.m3u · 3
- Fastly · playlists/multi.m3u · 3
- Gcore · playlists/cn.txt · 2
- Fastly · playlists/cn_ipv4.txt · 2
- Fastly · playlists/cn.txt · 2
- Fastly · playlists/cn_cctv.txt · 2
- Fastly · playlists/cn_lite.m3u · 2
- Fastly · playlists/cn_local.txt · 2
- Fastly · playlists/cn_third.m3u · 2
- Fastly · playlists/ja.m3u · 2

</details>

> ⚠️ 동기화 확인 시까지 대체 경로를 사용합니다.

<details><summary>CDN · 37</summary>

- status.json · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/status.json) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/status.json) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/status.json) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/status.json) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/status.json)
- live.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/live.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/live.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/live.m3u)
- epg.xml.gz · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/epg.xml.gz) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/epg.xml.gz) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz)
- playlists/cn_lite.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_lite.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_lite.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_lite.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_lite.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_lite.m3u)
- playlists/dualstack_best.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/dualstack_best.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/dualstack_best.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u)
- playlists/cn.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt)
- playlists/cn_cctv.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_cctv.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_cctv.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u)
- playlists/cn_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u)
- playlists/cn_hq.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_hq.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_hq.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt)
- playlists/cn_ipv6.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_ipv6.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/cn_ipv6.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt)
- playlists/dualstack_best.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/dualstack_best.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/dualstack_best.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt)
- playlists/ko.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/ko.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/ko.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt)
- playlists/multi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/multi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt)
- playlists/overseas_hq.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_hq.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_hq.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_hq.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_hq.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_hq.m3u)
- playlists/overseas_stable.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_stable.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_stable.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.m3u)
- playlists/overseas_stable.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_stable.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_stable.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_stable.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/overseas_stable.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_stable.txt)
- playlists/provinces/beijing.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/beijing.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/beijing.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/beijing.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)
- playlists/provinces/chongqing.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/chongqing.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/chongqing.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/chongqing.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.txt)
- playlists/provinces/gansu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/gansu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/gansu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)
- playlists/provinces/gansu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/gansu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/gansu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/gansu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.txt)
- playlists/provinces/guizhou.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/guizhou.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/guizhou.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)
- playlists/provinces/guizhou.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/guizhou.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/guizhou.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/guizhou.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.txt)
- playlists/provinces/hainan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hainan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hainan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hainan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)
- playlists/provinces/hebei.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hebei.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hebei.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hebei.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.txt)
- playlists/provinces/heilongjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/heilongjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/heilongjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.txt)
- playlists/provinces/henan.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/henan.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/henan.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/henan.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.txt)
- playlists/provinces/hubei.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hubei.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hubei.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hubei.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)
- playlists/provinces/hunan.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/hunan.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hunan.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/hunan.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)
- playlists/provinces/jiangsu.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/jiangsu.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/jiangsu.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/jiangsu.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.txt)
- playlists/provinces/neimenggu.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/neimenggu.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/neimenggu.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/neimenggu.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)
- playlists/provinces/ningxia.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/ningxia.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)
- playlists/provinces/qinghai.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/qinghai.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/qinghai.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/qinghai.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.txt)
- playlists/provinces/shaanxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shaanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shaanxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shaanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.txt)
- playlists/provinces/shandong.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shandong.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shandong.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shandong.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)
- playlists/provinces/shanxi.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/shanxi.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shanxi.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/shanxi.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.txt)
- playlists/provinces/xinjiang.txt · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xinjiang.txt) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/xinjiang.txt) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/xinjiang.txt) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.txt)
- playlists/provinces/xizang.m3u · [GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) / [jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/provinces/xizang.m3u) / [Fastly SHA](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/xizang.m3u) / [Gcore SHA](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@a464d3a02b6d4b0d1fadfe993b5b6340cc637a6e/playlists/provinces/xizang.m3u) / [Pages](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

</details>

<details>
<summary>수집 통계 및 미러</summary>

고유 URL 254,452 · 검사 92,101 · 미검사 162,351

활성 소스 326/330 · 수집 813,344 · 통과 후 중복 제거 58,599 · 고비트레이트 28,394 · 프로그램 110,000

[M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.txt) · [EPG](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [status.json](status.json)

</details>

[↑ 맨 위로](#top)

<a name="catalog"></a>

## ![채널 및 지역](docs/dashboard/part-3-ko.svg)

![그룹 및 언어별 스트림 비율](docs/dashboard/distribution-ko.svg)

왼쪽은 그룹별, 오른쪽은 언어별 스트림 수입니다. 채널마다 경로가 여러 개일 수 있습니다. 국제는 콘텐츠 분류입니다.

| 재생목록 | 스트림 | 고정 주소 | 추천 | 예비 |
|---|---:|---|---|---|
| 중국 채널 모음 | 36,407 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.txt) |
| CCTV 및 CGTN | 3,784 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_cctv.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.txt) |
| 위성 및 지역 방송 | 6,636 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_local.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.txt) |
| 기타 중국어 채널 | 25,987 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_third.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_third.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.txt) |
| 중국어 HD 및 고화질 | 17,207 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.txt) |
| 중국어 IPv4 | 36,407 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv4.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv4.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.txt) |
| 중국어 IPv6 후보 | 1,761 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6.txt) |
| 중국어 | 36,409 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/zh.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/zh.txt) |
| 영어 | 1,825 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/en.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/en.txt) |
| 일본어 | 410 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ja.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.m3u) · [TXT · Gcore](https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ja.txt) |
| 한국어 | 379 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/ko.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/ko.txt) |
| 기타 언어 | 9,132 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/multi.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/multi.txt) |

### IPv6 및 듀얼 스택

IPv6 목록 6개를 매번 함께 게시합니다. 0개는 빈 목록입니다. 전체 목록에는 미검증 후보가 포함됩니다. 추천 목록은 이번 프로토콜별 미디어 검사 통과분이며 듀얼은 두 목록의 합집합입니다. IPv6 미연결 시 미검사로 표시됩니다.

**IPv4** · 202/250 (80.8%) · 최근 7회 · 80.56% → 80.8%

**IPv6** · 미검사 · 최근 7회 · — → —

| 재생목록 | 스트림 | 고정 주소 | 추천 | 예비 |
|---|---:|---|---|---|
| 중국어 IPv6 추천 · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_best.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_best.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_best.txt) |
| IPv6 고화질 · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_hq.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_hq.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_hq.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_hq.txt) |
| IPv6 CCTV · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_cctv.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_cctv.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_cctv.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_cctv.txt) |
| IPv6 위성 · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_satellite.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_satellite.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_satellite.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_satellite.txt) |
| IPv6 지역 방송 · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/cn_ipv6_local.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/cn_ipv6_local.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_local.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv6_local.txt) |
| IPv6 중국어 외 · 미검사 | 0 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/overseas_ipv6.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/overseas_ipv6.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_ipv6.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/overseas_ipv6.txt) |
| 듀얼 스택 추천 | 192 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/playlists/dualstack_best.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/dualstack_best.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/dualstack_best.txt) |

<details>
<summary>🗺️ 성·지역별 구독 · 31 (M3U / TXT)</summary>

**화북**　[北京 · Beijing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/beijing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/beijing.m3u)　/　[天津 · Tianjin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/tianjin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/tianjin.m3u)　/　[河北 · Hebei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hebei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hebei.m3u)　/　[山西 · Shanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanxi.m3u)　/　[内蒙古 · Neimenggu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/neimenggu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/neimenggu.m3u)

**동북**　[辽宁 · Liaoning](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/liaoning.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/liaoning.m3u)　/　[吉林 · Jilin](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jilin.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jilin.m3u)　/　[黑龙江 · Heilongjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/heilongjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/heilongjiang.m3u)

**화동**　[上海 · Shanghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shanghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shanghai.m3u)　/　[江苏 · Jiangsu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangsu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangsu.m3u)　/　[浙江 · Zhejiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/zhejiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/zhejiang.m3u)　/　[安徽 · Anhui](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/anhui.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/anhui.m3u)　/　[福建 · Fujian](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/fujian.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/fujian.m3u)　/　[江西 · Jiangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/jiangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/jiangxi.m3u)　/　[山东 · Shandong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shandong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shandong.m3u)

**화중**　[河南 · Henan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/henan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/henan.m3u)　/　[湖北 · Hubei](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hubei.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hubei.m3u)　/　[湖南 · Hunan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hunan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hunan.m3u)

**화남**　[广东 · Guangdong](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangdong.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangdong.m3u)　/　[广西 · Guangxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guangxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guangxi.m3u)　/　[海南 · Hainan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/hainan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/hainan.m3u)

**서남**　[重庆 · Chongqing](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/chongqing.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/chongqing.m3u)　/　[四川 · Sichuan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/sichuan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/sichuan.m3u)　/　[贵州 · Guizhou](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/guizhou.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/guizhou.m3u)　/　[云南 · Yunnan](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/yunnan.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/yunnan.m3u)　/　[西藏 · Xizang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xizang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xizang.m3u)

**서북**　[陕西 · Shaanxi](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/shaanxi.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/shaanxi.m3u)　/　[甘肃 · Gansu](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/gansu.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/gansu.m3u)　/　[青海 · Qinghai](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/qinghai.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/qinghai.m3u)　/　[宁夏 · Ningxia](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/ningxia.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/ningxia.m3u)　/　[新疆 · Xinjiang](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.m3u) [TXT](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/provinces/xinjiang.txt) · [Pages M3U](https://qingyan1012.github.io/streamtv-sources/smart/playlists/provinces/xinjiang.m3u)

</details>

<details>
<summary>🔞 성인 전용 (18+)</summary>

| 재생목록 | 스트림 | 고정 주소 | 추천 | 예비 |
|---|---:|---|---|---|
| 성인 전용 (18+) | 6,547 | [M3U](https://qingyan1012.github.io/streamtv-sources/smart/adult.m3u) · [TXT](https://qingyan1012.github.io/streamtv-sources/smart/adult.txt) | [M3U · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u) · [TXT · GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.txt) | [M3U · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.m3u) · [TXT · jsDelivr](https://cdn.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/adult.txt) |

</details>

[↑ 맨 위로](#top)
<!-- STATS_END -->

<a name="players"></a>

## ![플레이어 및 편성표](docs/dashboard/part-4-ko.svg)

### 플레이어 선택

**Windows / macOS**　[VLC](https://www.videolan.org/vlc/)에서 네트워크 스트림으로 M3U 주소를 여세요. 첫 항목이 재생되면 재생목록에서 채널을 전환하세요.

**Android TV**　[Kodi](https://kodi.tv/download/android/)에서 [IPTV Simple Client](https://kodi.wiki/view/Add-on:IPTV_Simple_Client)를 활성화하고 M3U 주소와 아래 XMLTV 주소를 등록하세요.

**iPhone / iPad**　[VLC](https://apps.apple.com/app/id650377962)에서 네트워크 주소를 시험하세요. 편성표는 M3U와 XMLTV를 모두 지원하는 앱을 이용하세요.

<details>
<summary>구독 추가 및 자동 갱신</summary>

위 표에서 링크를 복사하세요. 자동으로 갱신하려면 네트워크 재생목록으로 등록하세요. 내려받은 파일에는 저장 시점의 내용만 있습니다.

**TV 및 셋톱박스**　휴대폰에서 [포털](https://qingyan1012.github.io/streamtv-sources/)을 열고 TV 박스용 목록을 선택하세요. TV 앱에 M3U 주소를 입력하거나 지원하는 경우 QR 코드로 가져오세요. 채널을 재생한 뒤 자동 갱신을 켜세요.

**휴대폰 및 태블릿**　M3U를 길게 눌러 링크를 복사한 후 IPTV 앱에서 URL로 새 목록을 추가하세요. 목록이 비어 있으면 같은 행의 GitHub Raw를 사용하세요.

**PC**　M3U 지원 플레이어의 네트워크 스트림에 URL을 입력하세요. 재생목록에서 채널을 바꿀 수 있으며 같은 이름은 보통 다른 경로입니다.

</details>

### 🗓️ 전자 편성표 · EPG

플레이어의 편성표 설정에 아래 XMLTV 주소를 붙여 넣으세요. 지원하는 플레이어는 M3U 헤더에서도 편성표를 불러옵니다.

```text
https://qingyan1012.github.io/streamtv-sources/smart/epg.xml.gz
```

[GitHub Raw](https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/epg.xml.gz) · [Fastly](https://fastly.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz) · [편성표 출처](epg_upstream.txt)

[↑ 맨 위로](#top)

## ![동기화 및 게시](docs/dashboard/part-5-ko.svg)

![UTC+8](docs/dashboard/timeline-ko.svg)

위 그림은 직전 회차의 실제 시각, 아래 표는 예정 시각입니다. 기록이 없으면 대시로 표시합니다.

하루 네 번, 게시 105분 전부터 준비합니다. 아래는 베이징 시간(UTC+8)입니다. 대기열이나 네트워크, 캐시 상태에 따라 반영이 늦어질 수 있습니다.

| 단계 | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 수집 시작 | 01:52 | 07:52 | 13:52 | 19:52 |
| 게시 예정 | 03:37 | 09:37 | 15:37 | 21:37 |

### 각 노드의 검사 흐름

```mermaid
flowchart TD
    A["수집 및 중복 제거"] --> B["중국 본토"]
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

공개 저장소와 색인, 재생목록에서 주소를 수집합니다. 각 노드가 미디어 조각을 각각 검사하고 지연 시간과 최근 안정성에 따라 순위를 정합니다. 본토 노드 결과가 없으면 본토용과 공통 목록의 이전 버전을 유지합니다. 링크는 첫 게시 후 표시됩니다.

[upstream.txt](upstream.txt) · [status.json](status.json) · [GitHub Actions](https://github.com/QingYan1012/streamtv-sources/actions/workflows/sync-sources.yml)

**경로 선택**　지연 시간 구간별로 최근 두 번 모두, 최근 여덟 번 중 네 번 이상 통과한 경로를 우선합니다. 장애에 대비해 다른 호스트의 주소도 보관합니다.

**HD 기준**　영상이 2.5 Mbps, 세로 1080픽셀, 50 fps 중 한 가지 이상을 충족하면 포함됩니다. 추정치나 재생목록 정보가 사용될 수 있습니다.

<a name="setup"></a>

[↑ 맨 위로](#top)

## ![설치 및 지원](docs/dashboard/part-6-ko.svg)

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

**검은 화면 또는 403**　새로 고침 후 같은 채널의 다른 호스트를 시도하고 오류가 난 그룹과 시각을 기록하세요.

**버퍼링**　일반 화질로 전환한 후 여러 경로가 계속 끊기면 유선 연결에서 확인하세요.

**편성표 누락**　XMLTV 주소와 시간대를 확인하세요. 일부 채널만 누락되면 tvg-id와 편성표의 채널 ID를 비교하세요.

**IPv6 연결 실패**　기기, 라우터, 통신사가 모두 IPv6를 지원할 때까지 IPv4 목록을 사용하세요.

**지역 제한**　현재 지역에 맞는 목록을 선택하세요. 두 지역에서 성공해도 모든 회선에서 보장되지는 않습니다. 현지에서 허가된 소스를 이용하세요.

**갱신 지연**　게시 시각과 검사 시각을 확인하세요. URL 등록 여부와 앱 캐시를 확인하고 같은 행의 GitHub Raw를 사용하세요.

</details>

## 🤝 기여하기

[★ Star](https://github.com/QingYan1012/streamtv-sources)　·　[⑂ Fork](https://github.com/QingYan1012/streamtv-sources/fork)　·　[문제 신고](https://github.com/QingYan1012/streamtv-sources/issues/new)　·　[Pull requests](https://github.com/QingYan1012/streamtv-sources/pulls)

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

[↑ 맨 위로](#top)
