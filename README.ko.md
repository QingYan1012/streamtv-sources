# streamtv-sources

🌐 **언어 / Language**: [🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

6시간마다 **GitHub / GitLab / Codeberg / Public Gists / 웹 검색 및 공개 인덱스**에서 공개 IPTV 저장소와 소스를 자동 탐색·2-Hop 활성 확인·중복 제거 후 **언어별 및 중국 국내 카테고리별**로 패키징하는 오픈소스 프로젝트입니다.

> [!IMPORTANT]
> **면책 조항 및 오픈소스 라이선스**:
> - 모든 자료와 채널 링크는 인터넷 공개 리소스에서 수집되었으며 학습 및 테스트 연구 목적으로만 사용해야 합니다(상업적 이용 금지).
> - 스트리밍 미디어 파일은 저장하지 않습니다. 저작권 침해 삭제 문의는 **chuxinbengui@gmail.com** 으로 연락해 주세요.
> - **MIT License** 로 오픈소스 공개됩니다.

<!-- STATS_START -->
## 사용 가능한 소스 수량 요약

> 최근 업데이트: `2026-12-20 10:19 UTC` (`2026-12-20 18:19 UTC+8`) | 활성 소스: `319/327` | 수집: `739,748` | URL중복제거: `204,530` | 스캔: `78,000` | 미검사: `126,530` | 정상 확인: `31,564` | 고비트레이트: `17,095`

| 분류 | 파일 | 수량 | 비고 |
| :--- | :--- | ---: | :--- |
| 🌐 전체 정상 채널 | `live.m3u` / `live.txt` | **25,054** | 중복 제거 `14,130`개 채널 (고화질 우선, 18+ 제외) |
| ⚡ TV박스 초고속 엄선 | `playlists/cn_lite.m3u` / `cn_lite.txt` | **1,291** | 핵심 채널 템플릿 정렬 |
| 🇨🇳 중국어 (`zh` / `cn`) | `playlists/zh.m3u` / `cn.m3u` | **19,214** | CCTV + 지역 + 31개 성별 목록 |
| 🇨🇳 중국 고비트레이트 엄선 | `playlists/cn_hq.m3u` / `cn_hq.txt` | **11,343** | 4K / 1080P / 50fps / >=2.5Mbps |
| 🇨🇳 중국 국내 IPv4 전용 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **19,213** | IPv6 제외 중국 내 접속 최적화 |
| 🚀 중국 국내 IPv6 전용 | `playlists/cn_ipv6.m3u` / `cn_ipv6.txt` | **1,564** | 네이티브 IPv6 고속 스트림 |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **2,838** | CCTV 4K/8K 및 CGTN (고화질 `2,072`개) |
| 🇨🇳 중국 지역 방송 | `playlists/cn_local.m3u` | **3,247** | 성별 위성 및 지역 채널 |
| 🇨🇳 중국 서드파티 | `playlists/cn_third.m3u` | **13,128** | 홍콩/마카오/대만/영화/음악 |
| 🇺🇸 영어 (`en`) | `playlists/en.m3u` | **1,053** | 영어 채널 |
| 🇯🇵 일본어 (`ja`) | `playlists/ja.m3u` | **109** | 일본어 채널 |
| 🇰🇷 한국어 (`ko`) | `playlists/ko.m3u` | **277** | 한국어 채널 |
| 🌐 기타 다국어 (`multi`) | `playlists/multi.m3u` | **4,401** | 기타 다국어 및 국제 채널 |
| 📅 EPG 전자 편성표 | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | 활성 EPG 소스 `42`개 · `1,339`개 채널 |
| 🔞 18+ 분리 소스 | `adult.m3u` / `adult.txt` | **4,996** | 중복 제거 `4,961`개 채널 |
<!-- STATS_END -->

## 구독 주소 목록
- 🌐 전체 정상 채널 (M3U): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u`
- 🇨🇳 중국어 (`zh`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u`
- 🇨🇳 중국 고비트레이트 엄선 (`cn_hq`): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u`
- 🇨🇳 중국 국내 IPv4 전용 (`cn_ipv4`): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u`
- 🇺🇸 영어 (`en`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u`
- 🇯🇵 일본어 (`ja`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u`
- 🇰🇷 한국어 (`ko`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u`
- 🌐 기타 다국어 (`multi`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u`
- 🔞 18+ 분리 소스: `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u`
