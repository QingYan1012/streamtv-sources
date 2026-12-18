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

> Last Updated: `2026-12-18 20:46 UTC` (`2026-12-19 04:46 UTC+8`) | Active Sources: `318/327` | Collected: `743,928` | Scanned: `78,000` | Healthy: `31,347` | High-Bitrate: `16,398` (CCTV HQ `1,937`)

| Category | File | Streams | Notes |
| :--- | :--- | ---: | :--- |
| 🌐 Full Clean Playlist | `live.m3u` / `live.txt` | **25,795** | `14,488` unique channels (High-bitrate prioritized, 18+ filtered) |
| ⚡ TV-Box Lite Curated | `playlists/cn_lite.m3u` / `cn_lite.txt` | **1,299** | Template-ordered flagship CCTV & 34 satellite TVs |
| 🇨🇳 Chinese / China All-in-One | `playlists/zh.m3u` / `cn.m3u` | **20,025** | CCTV + Local + 31 provincial sub-playlists |
| 🇨🇳 China High-Bitrate HD/4K | `playlists/cn_hq.m3u` / `cn_hq.txt` | **10,744** | 4K / 1080P / 50fps / >=2.5Mbps (SPS verified) |
| 🇨🇳 China Pure IPv4 | `playlists/cn_ipv4.m3u` / `cn_ipv4.txt` | **20,024** | IPv4-only & CN-accessible |
| 🚀 China Pure IPv6 | `playlists/cn_ipv6.m3u` / `cn_ipv6.txt` | **1,591** | Native IPv6 high-speed backbone streams |
| 🇨🇳 CCTV / CGTN | `playlists/cn_cctv.m3u` | **2,873** | CCTV 1-17, 4K/8K & CGTN (`1,937` HQ prioritized) |
| 🇨🇳 Provincial & Local TV | `playlists/cn_local.m3u` | **3,352** | Satellite & local channels |
| 🇨🇳 Chinese Third-Party | `playlists/cn_third.m3u` | **13,799** | HK/MO/TW, movies, music, digital |
| 🇺🇸 English | `playlists/en.m3u` | **1,013** | English channels |
| 🇯🇵 Japanese | `playlists/ja.m3u` | **127** | Japanese channels |
| 🇰🇷 Korean | `playlists/ko.m3u` | **202** | Korean channels |
| 🌐 Other Languages | `playlists/multi.m3u` | **4,428** | Multilingual & international |
| 📅 EPG TV Guide | `epg.xml.gz` / `epg_upstream.txt` | **110,000** | `43` active EPG feeds · `1,248` channels |
| 🔞 18+ Isolated | `adult.m3u` / `adult.txt` | **3,267** | `3,234` unique channels |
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
