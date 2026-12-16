# streamtv-sources

🌐 **Language**: [🇨🇳 简体中文](README.md) | [🇺🇸 English](README.en.md) | [🇯🇵 日本語](README.ja.md) | [🇰🇷 한국어](README.ko.md)

Automated 24/7 IPTV source aggregator (every 6 hours) that searches **GitHub, GitLab, Codeberg, Public Gists, Web Search & Open Index Pages** for public repositories and playlists, verifies streams via 2-hop segment probing, deduplicates, filters 18+ content, and packages playlists by **language and Chinese domestic categories**.

> [!IMPORTANT]
> **Disclaimer & Open-Source License**:
> - All playlists and channel links are collected from public internet resources for educational, research, and testing purposes only. Commercial use is strictly prohibited.
> - This repository does not host or store any media streams. For copyright or takedown requests, please contact **chuxinbengui@gmail.com** and we will remove the content promptly.
> - Open-sourced under the **MIT License**.

<!-- STATS_START -->
## Available Streams Summary

> Last Updated: `2026-12-16 20:12 UTC` (`2026-12-17 04:12 UTC+8`) | Active Sources: `319/327` | Collected: `706,446` | Scanned: `78,000` | Healthy: `29,045` | High-Bitrate: `15,072` (CCTV HQ `1,254`)

| Category | File | Streams | Notes |
| :--- | :--- | ---: | :--- |
| 🌐 Full Clean Playlist | `live.m3u` / `live.txt` | **22,630** | `14,173` unique channels (High-bitrate prioritized, 18+ filtered) |
| ⚡ TV-Box Lite Curated | `playlists/cn_lite.m3u` / `cn_lite.txt` | **1,282** | Template-ordered flagship CCTV & 34 satellite TVs |
| 🇨🇳 Chinese / China All-in-One | `playlists/zh.m3u` / `cn.m3u` | **17,014** | CCTV + Local + 31 provincial sub-playlists |
| 🇨🇳 China High-Bitrate HD/4K | `playlists/cn_hq.m3u` / `cn_hq.txt` | **9,547** | 4K / 1080P / 50fps / >=2.5Mbps (SPS verified) |
| 🇨🇳 China Pure IPv4 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **17,014** | IPv4-only & CN-accessible |
| 🚀 China Pure IPv6 | `playlists/cn_ipv6.m3u` / `cn_ipv6.txt` | **1,533** | Native IPv6 high-speed backbone streams |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **1,508** | CCTV 1-17, 4K/8K & CGTN (`1,254` HQ prioritized) |
| 🇨🇳 Provincial & Local TV | `playlists/cn_local.m3u` | **3,048** | Satellite & local channels |
| 🇨🇳 Chinese Third-Party | `playlists/cn_third.m3u` | **12,458** | HK/MO/TW, movies, music, digital |
| 🇺🇸 English | `playlists/en.m3u` | **1,004** | English channels |
| 🇯🇵 Japanese | `playlists/ja.m3u` | **120** | Japanese channels |
| 🇰🇷 Korean | `playlists/ko.m3u` | **122** | Korean channels |
| 🌐 Other Languages | `playlists/multi.m3u` | **4,370** | Multilingual & international |
| 📅 EPG TV Guide | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | `42` active EPG feeds · `1,172` channels |
| 🔞 18+ Isolated | `adult.m3u` / `adult.txt` | **5,072** | `5,049` unique channels |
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
