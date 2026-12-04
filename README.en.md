# streamtv-sources

🌐 **Language**: [🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

Automated 24/7 IPTV source aggregator that discovers, probes, deduplicates, filters 18+ streams, and packages playlists by **language and Chinese domestic categories**.

> [!IMPORTANT]
> **Disclaimer & Open-Source License**:
> - All playlists and channel links are collected from public internet resources for educational, research, and testing purposes only. Commercial use is strictly prohibited.
> - This repository does not host or store any media streams. For copyright or takedown requests, please contact **chuxinbengui@gmail.com** and we will remove the content promptly.
> - Open-sourced under the **MIT License**.

<!-- STATS_START -->
## Available Streams Summary

> Last Updated: `2026-12-04 21:12 UTC` (`2026-12-05 05:12 UTC+8`) | Active Sources: `127/134` | Collected: `231,999` | Scanned: `60,372` | Healthy: `26,740` | High-Bitrate: `14,977` (CCTV HQ `587`)

| Category | File | Streams | Notes |
| :--- | :--- | ---: | :--- |
| 🌐 Full Clean Playlist | `live.m3u` / `live.txt` | **20,412** | `15,398` unique channels (High-bitrate prioritized, 18+ filtered) |
| 🇨🇳 Chinese / China All-in-One | `playlists/zh.m3u` / `cn.m3u` | **16,002** | CCTV + Local + Third-party |
| 🇨🇳 China High-Bitrate HD/4K | `playlists/cn_hq.m3u` / `cn_hq.txt` | **10,961** | 4K / 1080P / 50fps / >=2.5Mbps CCTV & domestic |
| 🇨🇳 China Pure IPv4 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **15,974** | IPv4-only & CN-accessible |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **709** | CCTV 1-17, 4K/8K & CGTN (`587` HQ prioritized) |
| 🇨🇳 Provincial & Local TV | `playlists/cn_local.m3u` | **1,398** | Satellite & local channels |
| 🇨🇳 Chinese Third-Party | `playlists/cn_third.m3u` | **13,867** | HK/MO/TW, movies, music, digital |
| 🇺🇸 English | `playlists/en.m3u` | **2,956** | English channels |
| 🇯🇵 Japanese | `playlists/ja.m3u` | **75** | Japanese channels |
| 🇰🇷 Korean | `playlists/ko.m3u` | **114** | Korean channels |
| 🌐 Other Languages | `playlists/multi.m3u` | **1,265** | Multilingual & international |
| 🔞 18+ Isolated | `adult.m3u` / `adult.txt` | **5,920** | `5,919` unique channels |
<!-- STATS_END -->

## Subscription URLs

### 🌐 Full Clean Playlist (18+ Filtered)
- 🌐 GitHub Raw (M3U): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u`
- 🌐 jsDelivr GCore (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/live.m3u`
- 🌐 GitHub Raw (TXT): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.txt`

### 🇨🇳 Chinese Domestic (Aggregated & Split)
- 🇨🇳 China All-in-One (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn.m3u`
- 🇨🇳 China High-Bitrate HD/4K (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_hq.m3u`
- 🇨🇳 China Pure IPv4 (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_ipv4.m3u`
- 🇨🇳 CCTV / CGTN (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_cctv.m3u`
- 🇨🇳 Provincial & Local TV (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_local.m3u`
- 🇨🇳 Third-Party / HK-MO-TW (M3U): `https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/playlists/cn_third.m3u`

### Multi-Language Playlists (GitHub Hosted)
- 🇨🇳 Chinese (`zh`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/zh.m3u`
- 🇺🇸 English (`en`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/en.m3u`
- 🇯🇵 Japanese (`ja`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ja.m3u`
- 🇰🇷 Korean (`ko`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/ko.m3u`
- 🌐 Other Languages (`multi`): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/playlists/multi.m3u`

### 🔞 18+ Isolated Playlist
- 🔞 Adult Only (M3U): `https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/adult.m3u`
