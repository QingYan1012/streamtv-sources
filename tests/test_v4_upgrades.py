#!/usr/bin/env python3
"""V4 Upgrades Test Suite: Zero-FFmpeg TS PAT/PMT/SDT/SPS Parser, Aliases, Blacklist, Stability EWMA, Lite/IPv6/31-Provinces & Portal."""

from __future__ import annotations

import asyncio
import io
import json
import pathlib
import sys
import tempfile
import tokenize
import unittest
import unittest.mock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import sync  # noqa: E402
import v4_engine  # noqa: E402


class _BitWriter:
    def __init__(self) -> None:
        self.bits: list[int] = []

    def u(self, val: int, k: int) -> None:
        for i in range(k - 1, -1, -1):
            self.bits.append((val >> i) & 1)

    def ue(self, val: int) -> None:
        v = val + 1
        bl = v.bit_length() - 1
        for _ in range(bl):
            self.bits.append(0)
        self.u(v, bl + 1)

    def to_rbsp_escaped(self) -> bytes:
        while len(self.bits) % 8 != 0:
            self.bits.append(0)
        raw = bytearray()
        for i in range(0, len(self.bits), 8):
            b = 0
            for bit in self.bits[i : i + 8]:
                b = (b << 1) | bit
            if len(raw) >= 2 and raw[-2] == 0 and raw[-1] == 0 and b <= 3:
                raw.append(3)
            raw.append(b)
        return bytes(raw)


def _build_h264_sps_1080p50() -> bytes:
    """Build spec-compliant ITU-T H.264 High Profile 1920x1080@50fps SPS NAL unit (with frame cropping 1088->1080 & RBSP 0x000003 escape)."""
    bw = _BitWriter()
    bw.u(100, 8)   # profile_idc = 100 (High)
    bw.u(0, 8)     # constraints (triggers 0x00 bytes to test RBSP emulation prevention!)
    bw.u(42, 8)    # level_idc = 4.2
    bw.ue(0)       # seq_parameter_set_id
    bw.ue(1)       # chroma_format_idc = 1 (4:2:0)
    bw.ue(0)       # bit_depth_luma_minus8
    bw.ue(0)       # bit_depth_chroma_minus8
    bw.u(0, 1)     # qpprime_y_zero_transform_bypass_flag
    bw.u(0, 1)     # seq_scaling_matrix_present_flag
    bw.ue(0)       # log2_max_frame_num_minus4
    bw.ue(0)       # pic_order_cnt_type = 0
    bw.ue(0)       # log2_max_pic_order_cnt_lsb_minus4
    bw.ue(4)       # max_num_ref_frames
    bw.u(0, 1)     # gaps_in_frame_num_value_allowed_flag
    bw.ue(119)     # pic_width_in_mbs_minus1 -> 120 * 16 = 1920
    bw.ue(67)      # pic_height_in_map_units_minus1 -> 68 * 16 = 1088
    bw.u(1, 1)     # frame_mbs_only_flag = 1
    bw.u(1, 1)     # direct_8x8_inference_flag
    bw.u(1, 1)     # frame_cropping_flag = 1
    bw.ue(0)       # crop_left
    bw.ue(0)       # crop_right
    bw.ue(0)       # crop_top
    bw.ue(4)       # crop_bottom = 4 -> 1088 - 2*4 = 1080
    bw.u(1, 1)     # vui_parameters_present_flag = 1
    bw.u(0, 1)     # aspect_ratio_info_present_flag
    bw.u(0, 1)     # overscan_info_present_flag
    bw.u(0, 1)     # video_signal_type_present_flag
    bw.u(0, 1)     # chroma_loc_info_present_flag
    bw.u(1, 1)     # timing_info_present_flag = 1
    bw.u(1000, 32) # num_units_in_tick = 1000
    bw.u(100000, 32)  # time_scale = 100000 -> 100000 / (2 * 1000) = 50 fps
    return b"\x00\x00\x00\x01\x67" + bw.to_rbsp_escaped()


def _build_hevc_sps_4k() -> bytes:
    """Build spec-compliant ITU-T H.265 Main10 3840x2160 SPS NAL unit."""
    bw = _BitWriter()
    bw.u(0, 4)     # sps_video_parameter_set_id
    bw.u(0, 3)     # sps_max_sub_layers_minus1 = 0
    bw.u(1, 1)     # sps_temporal_id_nesting_flag
    bw.u(0, 32)    # profile_tier_level first 32 bits
    bw.u(0, 32)    # next 32 bits
    bw.u(150, 32)  # remaining 32 bits (96 bits total)
    bw.ue(0)       # sps_seq_parameter_set_id
    bw.ue(1)       # chroma_format_idc = 1 (4:2:0)
    bw.ue(3840)    # pic_width_in_luma_samples
    bw.ue(2160)    # pic_height_in_luma_samples
    bw.u(0, 1)     # conformance_window_flag = 0
    return b"\x00\x00\x00\x01\x42\x01" + bw.to_rbsp_escaped()


def _ts_pkt(pid: int, payload: bytes, *, pusi: bool = True, cc: int = 0) -> bytes:
    hdr = bytes([0x47, (0x40 if pusi else 0x00) | ((pid >> 8) & 0x1F), pid & 0xFF, 0x10 | (cc & 0x0F)])
    body = payload[:184]
    return hdr + body + (b"\xff" * (184 - len(body)))


def _make_full_dvb_ts(*, service_name: str, stream_type: int, video_nal: bytes) -> bytes:
    # 1. PAT (PID 0x0000 -> Program 1 -> PMT PID 0x0100)
    pat_sec = bytearray([0x00, 0xB0, 13, 0x00, 0x01, 0xC1, 0x00, 0x00, 0x00, 0x01, 0xE1, 0x00, 0, 0, 0, 0])
    # 2. PMT (PID 0x0100 -> Video Elementary PID 0x0101)
    pmt_sec = bytearray([0x02, 0xB0, 18, 0x00, 0x01, 0xC1, 0x00, 0x00, 0xE1, 0x01, 0xF0, 0x00, stream_type, 0xE1, 0x01, 0xF0, 0x00, 0, 0, 0, 0])
    # 3. SDT (PID 0x0011 -> table_id 0x42 -> service_descriptor 0x48 with UTF-8 prefix 0x15)
    prov_b = b"CNTV"
    name_b = b"\x15" + service_name.encode("utf-8")
    desc = bytes([0x48, 3 + len(prov_b) + len(name_b), 0x01, len(prov_b)]) + prov_b + bytes([len(name_b)]) + name_b
    dlen = len(desc)
    sdt_body = bytes([0x00, 0x01, 0xFF, 0x00, 0x01, 0xFC, 0x80 | ((dlen >> 8) & 0x0F), dlen & 0xFF]) + desc + b"\x00\x00\x00\x00"
    slen = 5 + len(sdt_body)
    sdt_sec = bytes([0x42, 0xF0 | ((slen >> 8) & 0x0F), slen & 0xFF, 0x00, 0x01, 0xC1, 0x00, 0x00]) + sdt_body
    # 4. Video PES on PID 0x0101
    pes = b"\x00\x00\x01\xe0\x00\x00\x80\x80\x05\x21\x00\x01\x00\x01" + video_nal
    return (
        _ts_pkt(0x0000, b"\x00" + bytes(pat_sec))
        + _ts_pkt(0x0100, b"\x00" + bytes(pmt_sec))
        + _ts_pkt(0x0011, b"\x00" + sdt_sec)
        + _ts_pkt(0x0101, pes, pusi=True, cc=1)
        + _ts_pkt(0x0101, b"\xaa" * 184, pusi=False, cc=2) * 4
    )


class V4UpgradesTests(unittest.TestCase):
    def test_v4_01_no_semicolons_in_v4_engine_and_self_epg_first(self) -> None:
        src = (SCRIPTS_DIR / "v4_engine.py").read_text(encoding="utf-8")
        semis = [t for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type == tokenize.OP and t.string == ";"]
        self.assertEqual(len(semis), 0)
        self.assertTrue(sync.DEFAULT_EPG_URL.startswith("https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/epg.xml.gz,"))

    def test_v4_02_mpeg_ts_pat_pmt_sdt_and_h264_hevc_sps_bitstream_parser(self) -> None:
        ts_1080p50 = _make_full_dvb_ts(service_name="广东卫视高清", stream_type=0x1B, video_nal=_build_h264_sps_1080p50())
        w, h, fps, codec, sdt_name = v4_engine.inspect_ts_bitstream(ts_1080p50)
        self.assertEqual((w, h, fps, codec, sdt_name), (1920, 1080, 50, "H264", "广东卫视高清"))

        ts_4k_hevc = _make_full_dvb_ts(service_name="CCTV-4K 超高清", stream_type=0x24, video_nal=_build_hevc_sps_4k())
        w2, h2, _, codec2, sdt2 = v4_engine.inspect_ts_bitstream(ts_4k_hevc)
        self.assertEqual((w2, h2, codec2, sdt2), (3840, 2160, "HEVC", "CCTV-4K 超高清"))

        # Live raw TS probe automatically populates exact SPS resolution/FPS & SDT broadcast channel name!
        async def _live_raw_ts_probe() -> None:
            async def _handler(r: asyncio.StreamReader, w_sock: asyncio.StreamWriter) -> None:
                try:
                    await r.readuntil(b"\r\n\r\n")
                    payload = ts_1080p50 * 3
                    w_sock.write(f"HTTP/1.1 200 OK\r\nContent-Type: video/mp2t\r\nContent-Length: {len(payload)}\r\nConnection: close\r\n\r\n".encode() + payload)
                    await w_sock.drain()
                finally:
                    w_sock.close()

            srv = await asyncio.start_server(_handler, "127.0.0.1", 0)
            port = srv.sockets[0].getsockname()[1]
            orig_pub = sync.is_public_ip
            sync.is_public_ip.cache_clear()
            sync.is_invalid_or_private_stream.cache_clear()
            sync._prep_http_url.cache_clear()
            try:
                with unittest.mock.patch.object(sync, "is_public_ip", side_effect=lambda ip: True if ip.strip("[]") == "127.0.0.1" else orig_pub(ip)):
                    ent = sync.ChannelEntry("1001", f"http://127.0.0.1:{port}/udp/239.10.1.1:5000", "其他频道")
                    ok = await sync.probe_streams_async([ent], timeout=2.0, concurrency=2, log_progress=False)
                    self.assertEqual(len(ok), 1)
                    self.assertEqual(ok[0].resolution, "1920x1080")
                    self.assertEqual(ok[0].height, 1080)
                    self.assertEqual(ok[0].fps, 50)
                    self.assertEqual(ok[0].name, "广东卫视")
                    self.assertEqual(ok[0].group, "卫视频道")
            finally:
                srv.close()
                await srv.wait_closed()
                sync.is_public_ip.cache_clear()
                sync.is_invalid_or_private_stream.cache_clear()
                sync._prep_http_url.cache_clear()

        asyncio.run(_live_raw_ts_probe())

    def test_v4_03_aliases_blacklist_and_stability_ewma_ranking(self) -> None:
        self.assertEqual(sync.normalize_name("CCTV5PLUS"), "cctv5+")
        self.assertEqual(sync.clean_channel_name("央视体育赛事"), "CCTV-5+")
        self.assertEqual(sync.normalize_name("TVB翡翠台"), "翡翠台")
        self.assertEqual(sync.clean_channel_name("无线翡翠台"), "翡翠台")
        self.assertEqual(sync.clean_channel_name("凤凰卫视中文台"), "凤凰中文")
        self.assertEqual(sync.clean_channel_name("旅游卫视"), "海南卫视")
        for v4k in ("CCTV4K_1080P", "CCTV4K超高清频道", "CCTV-4K 2160P", "CCTV4K(备)"):
            self.assertEqual(sync.normalize_name(v4k), "cctv4k")
            self.assertEqual(sync.clean_channel_name(v4k), "CCTV-4K")

        # Poison placard / testcard URLs rejected immediately
        self.assertTrue(sync.is_invalid_or_private_stream("http://203.0.113.50/live/placard.ts"))
        self.assertTrue(sync.is_invalid_or_private_stream("http://203.0.113.50/live/testcard.m3u8"))
        self.assertTrue(sync.is_invalid_or_private_stream("http://203.0.113.50/vod/offline.mp4"))
        for ad_nm in ("快乐购", "浙江好易购", "家有购物", "可可昕 - 【购买入口】", "免费订阅：请勿贩卖", "更新日期", "加群防失联"):
            self.assertTrue(sync.is_ad_entry(sync.ChannelEntry(ad_nm, "http://203.0.113.60/a.m3u8", "其他频道")), ad_nm)
        for legit_nm in ("商丘1新闻综合", "东方卫视", "CCTV-2", "第一财经", "意大利 · TG Norba 24"):
            self.assertFalse(sync.is_ad_entry(sync.ChannelEntry(legit_nm, "http://203.0.113.60/b.m3u8", "卫视频道")), legit_nm)
        e_fast = sync.ChannelEntry("CCTV-1", "http://203.0.113.82/fast.m3u8", "央视频道", latency_ms=260, bitrate_kbps=8000, height=1080)
        e_slow = sync.ChannelEntry("CCTV-1", "http://203.0.113.83/slow.m3u8", "央视频道", latency_ms=1950, bitrate_kbps=9500, height=1080)
        self.assertLess(sync._route_priority_key(e_fast), sync._route_priority_key(e_slow))
        e_hq_playable = sync.ChannelEntry("CCTV-1", "http://203.0.113.84/hq.m3u8", "央视频道", latency_ms=520, bitrate_kbps=11200, height=1080)
        e_lq_slightly_faster = sync.ChannelEntry("CCTV-1", "http://203.0.113.85/lq.m3u8", "央视频道", latency_ms=280, bitrate_kbps=5200, height=1080)
        self.assertLess(sync._route_priority_key(e_hq_playable), sync._route_priority_key(e_lq_slightly_faster))
        lite25, _ = v4_engine.build_lite_and_provinces([sync.ChannelEntry("CCTV-1", f"http://203.0.113.90/{i}.m3u8", "央视频道") for i in range(25)], norm_fn=sync.normalize_name)
        self.assertEqual(len(lite25), 20)

        # Stability rolling 8-bit uptime mask + EWMA priority ranking
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            u_stable = "http://203.0.113.80/cctv1_stable.m3u8"
            u_new = "http://203.0.113.81/cctv1_new.m3u8"
            id_stable = v4_engine.url_stability_id(u_stable)
            st: dict[str, list[int]] = {}
            for _ in range(6):
                st = v4_engine.update_and_save_stability(root, st, {id_stable: 180})
            loaded = v4_engine.load_stability_table(root)
            self.assertEqual(loaded[id_stable][0], 0b00111111)
            old_map = sync._STABILITY_MAP
            try:
                sync._STABILITY_MAP = loaded
                e_stable = sync.ChannelEntry("CCTV-1", u_stable, "央视频道", latency_ms=200, bitrate_kbps=4000, height=1080)
                e_new = sync.ChannelEntry("CCTV-1", u_new, "央视频道", latency_ms=150, bitrate_kbps=4000, height=1080)
                # 6-cycle battle-tested stream beats 1-cycle slightly faster newcomer!
                self.assertLess(sync._route_priority_key(e_stable), sync._route_priority_key(e_new))
            finally:
                sync._STABILITY_MAP = old_map

        # Recent consecutive successes rank ahead of a faster/higher-bitrate newcomer.
        self.assertEqual(v4_engine.consecutive_success_count(0b00111111), 6)
        self.assertEqual(v4_engine.consecutive_success_count(0b00111110), 0)
        streak_map = {
            v4_engine.url_stability_id("http://203.0.113.86/steady.m3u8"): [0b00011111, 900],
            v4_engine.url_stability_id("http://203.0.113.87/flashy.m3u8"): [0b00000001, 200],
        }
        routes = [
            sync.ChannelEntry("CCTV-1", "http://203.0.113.87/flashy.m3u8", "央视频道", latency_ms=180, bitrate_kbps=9000, height=1080),
            sync.ChannelEntry("CCTV-1", "http://203.0.113.86/steady.m3u8", "央视频道", latency_ms=860, bitrate_kbps=4000, height=720),
        ]
        promoted = v4_engine.promote_consecutive_success_route(routes, streak_map)
        self.assertEqual(promoted[0].url, "http://203.0.113.86/steady.m3u8")
        same = v4_engine.promote_consecutive_success_route(promoted, streak_map)
        self.assertEqual([e.url for e in same], [e.url for e in promoted])

        healthy_one = [sync.ChannelEntry("SpareTV", "http://203.0.113.10/only.m3u8", "其他频道")]
        leftovers = {
            "sparetv": [
                sync.ChannelEntry("SpareTV", "http://203.0.113.11/bak.m3u8", "其他频道", bitrate_kbps=2000),
                sync.ChannelEntry("SpareTV", "http://203.0.113.12/bak2.m3u8", "其他频道", bitrate_kbps=1800),
            ],
            "cctv1": [sync.ChannelEntry("CCTV-1", "http://203.0.113.13/c1.m3u8", "央视频道")],
        }
        healthy_multi = [
            sync.ChannelEntry("CCTV-1", "http://203.0.113.14/a.m3u8", "央视频道"),
            sync.ChannelEntry("CCTV-1", "http://203.0.113.15/b.m3u8", "央视频道"),
        ]
        picked = v4_engine.select_backup_probe_entries(
            [*healthy_one, *healthy_multi],
            leftovers,
            name_fn=sync.normalize_name,
            adult_fn=sync.is_adult_entry,
            stability_map={},
            prev_single={"sparetv"},
            per_channel=6,
            cap=10,
        )
        self.assertEqual({e.url for e in picked}, {"http://203.0.113.11/bak.m3u8", "http://203.0.113.12/bak2.m3u8"})
        adult_left = {"xxxchannel": [sync.ChannelEntry("XXX Channel", "http://203.0.113.16/x.m3u8", "其他频道", is_adult=True)]}
        self.assertEqual(
            v4_engine.select_backup_probe_entries(
                [sync.ChannelEntry("XXX Channel", "http://203.0.113.17/x0.m3u8", "其他频道", is_adult=True)],
                adult_left,
                name_fn=sync.normalize_name,
                adult_fn=sync.is_adult_entry,
                stability_map={},
            ),
            [],
        )

    def test_v4_04_cn_lite_template_cn_ipv6_and_31_provincial_playlists(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            entries = [
                sync.ChannelEntry("广东卫视", "http://203.0.113.10/gd.m3u8", "卫视频道", bitrate_kbps=4500, height=1080),
                sync.ChannelEntry("广州综合", "http://203.0.113.10/gz.m3u8", "地方频道", bitrate_kbps=2500, height=1080),
                sync.ChannelEntry("湖南卫视", "http://[2409:8087:2001::10]/hn.m3u8", "卫视频道", bitrate_kbps=8000, height=1080),
                sync.ChannelEntry("CCTV-1", "http://203.0.113.10/c1.m3u8", "央视频道", bitrate_kbps=8000, height=1080),
                sync.ChannelEntry("翡翠台", "http://203.0.113.10/tvb.m3u8", "港澳台频道", bitrate_kbps=4000, height=1080),
                sync.ChannelEntry("冷门轮播杂台99", "http://203.0.113.10/misc.m3u8", "影视剧场", bitrate_kbps=1500, height=720),
            ]
            pkg, _ = sync._package_subset(entries, max_per_channel=10, group_order=sync.GROUP_ORDER)
            cats = sync.write_categorized_playlists(root, pkg, repo="QingYan1012/streamtv-sources", branch="main")
            # 1. cn_lite contains only template channels in strict template order (CCTV-1 -> 湖南卫视 -> 广东卫视 -> 翡翠台), excluding misc!
            self.assertEqual(cats["cn_lite"]["streams"], 4)
            lite_parsed = sync.parse_playlist((root / "playlists" / "cn_lite.m3u").read_text(encoding="utf-8"))
            self.assertEqual([e.name for e in lite_parsed], ["CCTV-1", "湖南卫视", "广东卫视", "翡翠台"])
            # 2. cn_ipv6 isolates pure IPv6 stream while cn_ipv4 isolates IPv4 streams
            self.assertEqual(cats["cn_ipv6"]["streams"], 1)
            self.assertEqual(cats["cn_ipv4"]["streams"], 5)
            # 3. Provincial sub-playlists generated under playlists/provinces/
            provs = cats["provinces"]
            self.assertEqual(provs["guangdong"]["streams"], 2)  # 广东卫视 + 广州综合
            self.assertEqual(provs["hunan"]["streams"], 1)      # 湖南卫视
            self.assertTrue((root / "playlists" / "provinces" / "guangdong.m3u").exists())
            self.assertTrue((root / "playlists" / "provinces" / "guangdong.txt").exists())

    def test_v4_05_scheduled_sync_workflow_watchdog_and_conflict_free_invariants(self) -> None:
        wf = (REPO_ROOT / ".github" / "workflows" / "sync-sources.yml").read_text(encoding="utf-8")
        pages_wf = (REPO_ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        # 1. Dual off-peak 6h primary cron + staggered +2.5h self-healing watchdog cron
        self.assertIn("cron: '37 1,7,13,19 * * *'", wf)
        self.assertIn("cron: '07 4,10,16,22 * * *'", wf)
        # 2. Schedule & dispatch never blocked by actor guard; workflow keepalive + reset-author + conflict-free overlay present
        self.assertIn("github.event_name == 'schedule'", wf)
        self.assertIn("actions: write", wf)
        self.assertIn("--reset-author", wf)
        self.assertNotIn("git pull --rebase", wf)
        self.assertIn("workflow_call:", pages_wf)
        self.assertIn("uses: ./.github/workflows/pages.yml", wf)
        self.assertIn("needs.recheck.outputs.changed == 'true'", wf)
        self.assertIn("json.load(response) == expected", pages_wf)

    def test_v4_06_yangshipin_protobuf_epg_decoder_and_xmltv_synthesis(self) -> None:
        def _vi(v: int) -> bytes:
            out = bytearray()
            while v > 0x7F:
                out.append((v & 0x7F) | 0x80)
                v >>= 7
            out.append(v)
            return bytes(out)

        title_b = "新闻联播".encode("utf-8")
        item = b"\x12" + _vi(len(title_b)) + title_b + b"\x18" + _vi(1765533600) + b"\x20" + _vi(1765535400)
        payload = b"\x08\xc8\x01\x12" + _vi(len(item)) + item
        decoded = v4_engine.decode_ysp_epg_protobuf(payload)
        self.assertEqual(decoded, [("新闻联播", 1765533600, 1765535400)])
        xml = v4_engine.render_ysp_xmltv({"CCTV-1": decoded})
        self.assertIn('<channel id="CCTV-1">', xml)
        self.assertIn("<title>新闻联播</title>", xml)

    def test_v4_07_epg_official_hermeticity_and_sub_hour_heartbeat_gate(self) -> None:
        wf = (REPO_ROOT / ".github" / "workflows" / "sync-sources.yml").read_text(encoding="utf-8")
        self.assertIn("cron: '23 * * * *'", wf)
        self.assertIn("cron: '53 * * * *'", wf)
        self.assertIn("ref: ${{ github.ref_name }}", wf)
        self.assertIn("python3 scripts/release_slot.py gate", wf)
        self.assertIn("cron: '37 0,6,12,18 * * *'", wf)

        now_ts = int(sync.time.time())
        ysp_xml = v4_engine.render_ysp_xmltv({"CCTV-1": [("焦点访谈", now_ts, now_ts + 1800)]})
        ext_xml = '<?xml version="1.0"?><tv><channel id="CCTV-2"><display-name>CCTV-2</display-name></channel><programme start="20261213120000 +0800" stop="20261213130000 +0800" channel="CCTV-2"><title>经济半小时</title></programme></tv>'
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            sync.save_epg_sections(root / "epg_upstream.txt", ["https://epg.public-tv.org/feed.xml"], [])
            with (
                unittest.mock.patch.object(sync, "_safe_fetch", return_value=ext_xml),
                unittest.mock.patch.object(v4_engine, "fetch_ysp_official_xmltv", return_value=ysp_xml) as m_ysp,
            ):
                _, meta_hermetic, _ = sync.sync_epg_bundle(
                    root, repo="QingYan1012/streamtv-sources", branch="main",
                    discovered_epg=[], channels=[], prev_streaks={},
                )
                self.assertEqual(m_ysp.call_count, 0)
                self.assertEqual(meta_hermetic["programmes"], 1)

                hdr_epg, meta_prod, _ = sync.sync_epg_bundle(
                    root, repo="QingYan1012/streamtv-sources", branch="main",
                    discovered_epg=[], channels=[], prev_streaks={}, include_official=True,
                )
                self.assertEqual(m_ysp.call_count, 1)
                self.assertEqual(meta_prod["programmes"], 2)
                self.assertNotIn("yangshipin.cn", hdr_epg)

    def test_v4_08_audio_companion_channels_and_routes_ordered_last(self) -> None:
        self.assertTrue(v4_engine.is_audio_stream("安徽卫视伴音", "卫视频道", "http://203.0.113.1/a.m3u8"))
        self.assertTrue(v4_engine.is_audio_stream("青海卫视", "卫视频道", "https://piccpndali.v.myalicdn.com/audio/qinghai_2.m3u8"))
        self.assertFalse(v4_engine.is_audio_stream("广东广播电视台珠江", "地方频道", "http://203.0.113.1/zj.m3u8"))

        entries = [
            sync.ChannelEntry("安徽卫视伴音", "https://piccpndali.v.myalicdn.com/audio/anhui_2.m3u8", "卫视频道", bitrate_kbps=18000, height=2160, latency_ms=40),
            sync.ChannelEntry("青海卫视", "https://piccpndali.v.myalicdn.com/audio/qinghai_2.m3u8", "卫视频道", bitrate_kbps=156, latency_ms=30),
            sync.ChannelEntry("青海卫视", "http://203.0.113.10/live/qinghai.m3u8", "卫视频道", bitrate_kbps=4000, height=1080, latency_ms=520),
            sync.ChannelEntry("延边卫视", "http://satellitepull.cnr.cn/live/wxybws/playlist.m3u8", "卫视频道", bitrate_kbps=192, latency_ms=45),
            sync.ChannelEntry("浙江卫视", "http://203.0.113.10/live/zj.m3u8", "卫视频道", bitrate_kbps=8000, height=1080, latency_ms=180),
        ]
        pkg, _ = sync._package_subset(entries, max_per_channel=20, group_order=sync.GROUP_ORDER)
        # Video channels (青海卫视, 浙江卫视) first; pure-audio & 伴音 channels (安徽卫视伴音, 延边卫视) strictly at the end!
        self.assertEqual([e.name for e in pkg], ["青海卫视", "青海卫视", "浙江卫视", "安徽卫视伴音", "延边卫视"])
        # Inside 青海卫视, video route must come first and /audio/ companion route last!
        self.assertEqual([e.url for e in pkg[:2]], ["http://203.0.113.10/live/qinghai.m3u8", "https://piccpndali.v.myalicdn.com/audio/qinghai_2.m3u8"])
        # Fake 4K audio stream must NOT be marked high-bitrate for cn_hq.m3u
        self.assertFalse(sync.is_high_bitrate_entry(entries[0]))
        # Unified station logo base must use domestic-reachable GCore jsDelivr mirror
        self.assertEqual(sync._UNIFIED_LOGO_BASE, "https://gcore.jsdelivr.net/gh/fanmingming/live@main/tv")
        self.assertEqual(sync.unified_logo_for("CCTV-1"), "https://gcore.jsdelivr.net/gh/fanmingming/live@main/tv/CCTV1.png")

    def test_v4_09_anti_cross_channel_hijacking_sdt_consensus_and_domain_lock(self) -> None:
        v4_engine.reset_vote_state()
        sync.normalize_name.cache_clear()
        sync.clean_channel_name.cache_clear()
        sync._parse_m3u_pair.cache_clear()
        sync._parse_m3u_chunk.cache_clear()

        # 1. Prefix-safe CCTV-4K / CCTV-8K normalization (never collapses into CCTV-4 / CCTV-8 / CCTV)
        self.assertEqual(sync.normalize_name("[HD] CCTV-4K"), "cctv4k")
        self.assertEqual(sync.clean_channel_name("[UHD] CCTV-8K"), "CCTV-8K")
        self.assertEqual(sync.normalize_name("CCTV-1 4K"), "cctv1")

        # 2. URL slug, RTHK relay, Shandong Unicom .89 (天津卫视), and Official Broadcaster Domain Locks
        self.assertTrue(v4_engine.is_mismatched_channel_url("CCTV-1", "http://39.77.159.206:4002/rtp/239.253.254.89:8000"))
        self.assertFalse(v4_engine.is_mismatched_channel_url("天津卫视", "http://39.77.159.206:4002/rtp/239.253.254.89:8000"))
        self.assertTrue(v4_engine.is_mismatched_channel_url("CCTV-1", "http://php.jdshipin.com/TVOD/iptv.php?id=rthk33"))
        self.assertTrue(v4_engine.is_mismatched_channel_url("CCTV-4", "http://192.151.150.154/live/cctv4k.m3u8"))
        self.assertTrue(v4_engine.is_mismatched_channel_url("CCTV-8", "http://198.204.228.26/live/cctv8k.m3u8"))
        self.assertTrue(v4_engine.is_mismatched_channel_url("内蒙古卫视", "https://ali-m-l.cztv.com/channels/lantian/channel007/1080p.m3u8"))
        self.assertTrue(v4_engine.is_mismatched_channel_url("东南卫视", "http://live.zohi.tv/video/s10001-fztv-3/index.m3u8"))
        self.assertFalse(v4_engine.is_mismatched_channel_url("之江纪录", "https://ali-m-l.cztv.com/channels/lantian/channel012/1080p.m3u8"))
        self.assertFalse(v4_engine.is_mismatched_channel_url("东方卫视", "https://live.kankanews.com/dfws/1080p.m3u8"))

        # 3. Live MPEG-TS DVB SDT hardware service-name cross-channel auto-reconciliation
        self.assertEqual(v4_engine.reconcile_sdt_channel("CCTV-1", "Service01"), "")
        self.assertEqual(v4_engine.reconcile_sdt_channel("CCTV-1", "天津卫视"), "天津卫视")
        self.assertEqual(v4_engine.reconcile_sdt_channel("CCTV-1", "CCTV-2财经"), "CCTV-2")

        # 4. Quoted comma in #EXTINF User-Agent + out-of-band duplicate gateway anomaly + multi-upstream consensus
        quoted_m3u = (
            '#EXTM3U\n'
            '#EXTINF:-1 http-user-agent="Mozilla/5.0 (KHTML, like Gecko) Chrome/120.0" group-title="国际频道",BFM Business\n'
            'http://203.0.113.55/bfm.m3u8\n'
        )
        p_q = sync.parse_playlist(quoted_m3u)
        self.assertEqual(len(p_q), 1)
        self.assertEqual(p_q[0].name, "BFM Business")

        anom_txt = (
            "央视频道,#genre#\n"
            "CCTV-1综合,http://203.0.113.99:4002/rtp/239.253.254.77:8000\n"
            "CCTV-2财经,http://203.0.113.99:4002/rtp/239.253.254.232:8000\n"
            "卫视频道,#genre#\n"
            "四川卫视,http://203.0.113.99:4002/rtp/239.253.254.180:8000\n"
            "CCTV-1综合,http://203.0.113.99:4002/rtp/239.253.254.199:8000\n"
            "金鹰卡通,http://203.0.113.99:4002/rtp/239.253.254.117:8000\n"
        )
        p_anom = sync.parse_playlist(anom_txt)
        self.assertEqual([e.url.rsplit(".", 1)[-1] for e in p_anom], ["77:8000", "232:8000", "180:8000", "117:8000"])

        by_u: dict[str, sync.ChannelEntry] = {}
        sync.ingest_playlist("#EXTM3U\n#EXTINF:-1,山西卫视\nhttp://1.1.1.77/bc1.m3u8\n", by_u, source_url="https://bad.org/1.m3u")
        sync.ingest_playlist("#EXTM3U\n#EXTINF:-1,白城新闻综合\nhttp://1.1.1.77/bc1.m3u8\n", by_u, source_url="https://good1.org/1.m3u")
        sync.ingest_playlist("#EXTM3U\n#EXTINF:-1,白城新闻综合\nhttp://1.1.1.77/bc1.m3u8\n", by_u, source_url="https://good2.org/1.m3u")
        self.assertEqual(by_u["http://1.1.1.77/bc1.m3u8"].name, "白城新闻综合")



class ChannelHealthTests(unittest.TestCase):
    def setUp(self):
        self.routes = [sync.ChannelEntry("CCTV1", f"https://a.example/{i}", "央视频道", latency_ms=400)
                       for i in range(5)]
        self.backup = sync.ChannelEntry("CCTV1", "https://b.example/stream", "央视频道", latency_ms=400)
        self.history = {v4_engine.url_stability_id(e.url): [15, 400] for e in self.routes[:4]}

    def test_probe_order(self):
        items = self.routes + [self.backup]
        order = list(v4_engine.probe_order(items, self.history, lambda e: 0, sync.normalize_name))
        self.assertEqual(order, self.routes[:3] + [self.backup] + self.routes[3:])
        self.assertEqual(list(v4_engine.probe_order(items, {}, lambda e: 0, sync.normalize_name)),
                         [items[0], self.backup] + items[1:5])

    def test_history_and_ranking(self):
        self.assertFalse(v4_engine.is_stable(254))
        self.assertFalse(v4_engine.is_stable(7))
        self.assertTrue(v4_engine.is_stable(15))
        self.backup.bitrate_kbps = 20000
        with unittest.mock.patch.object(sync, "_STABILITY_MAP", self.history):
            self.assertLess(sync._route_priority_key(self.routes[0]), sync._route_priority_key(self.backup))

    def test_channel_counts(self):
        summary = v4_engine.channel_health(self.routes, self.history, sync._channel_profile)
        self.assertEqual(summary, dict(channels=1, stable_channels=1, multi_host_channels=0, stable_pct=100, multi_host_pct=0))
        self.assertEqual(v4_engine.channel_health(self.routes + [self.backup], self.history,
                                                  sync._channel_profile)["multi_host_channels"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
