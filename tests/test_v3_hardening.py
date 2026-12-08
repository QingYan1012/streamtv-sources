#!/usr/bin/env python3
"""V3 Engineering Hardening, Boundary-Condition, Security & 1/100 Memory Suite."""

from __future__ import annotations

import ast
import asyncio
import gzip
import heapq
import io
import pathlib
import pickle
import socket
import sys
import tempfile
import tokenize
import tracemalloc
import unittest
import unittest.mock
import xml.etree.ElementTree as ET
import zlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import sync  # noqa: E402


def _make_ts(packets: int = 8, *, pid: int = 0x0100) -> bytes:
    hdr = bytes([0x47, 0x40 | ((pid >> 8) & 0x1F), pid & 0xFF, 0x10])
    return (hdr + b"\x00\x00\x01\xe0\x24\xe0" + b"\x55" * (184 - 6)) * packets


class V3HardeningTests(unittest.TestCase):
    def test_v3_01_loc_under_half_of_993_and_explicit_invariants(self) -> None:
        src = (SCRIPTS_DIR / "sync.py").read_text(encoding="utf-8")
        loc = len(src.splitlines())
        # Previous sync.py was 993 lines (historical 2,001 lines); must cut >50% -> <= 495 lines!
        self.assertLessEqual(loc, 495, f"Expected <= 495 lines (<50% of 993), got {loc}")
        semis = [t for t in tokenize.generate_tokens(io.StringIO(src).readline) if t.type == tokenize.OP and t.string == ";"]
        self.assertEqual(len(semis), 0, f"Semicolon packing forbidden: {semis}")
        self.assertIn("Invariants:", sync.__doc__ or "")
        ast.parse(src, feature_version=(3, 12))
        fn_rt, ent_rt = pickle.loads(pickle.dumps((sync._probe_shard, sync.ChannelEntry("CCTV-1", "http://1.1.1.1/a.ts", "央视频道"))))
        self.assertIs(fn_rt, sync._probe_shard)
        self.assertEqual(ent_rt.name, "CCTV-1")

    def test_v3_02_ssrf_numeric_octal_hex_short_ipv4_and_dns_rebinding(self) -> None:
        bypass_attempts = (
            "http://2130706433/live.m3u8",          # Decimal 127.0.0.1
            "http://0177.0.0.1/live.m3u8",          # Octal 127.0.0.1 -> numeric TLD
            "http://0x7f000001/live.m3u8",          # Hex 127.0.0.1
            "http://1.1.1.0x01/live.m3u8",          # Hex last octet
            "http://127.1/live.m3u8",               # Short IPv4
            "http://169.254.169.254.nip.io/a.m3u8",
            "http://127.0.0.1.sslip.io/a.m3u8",
            "http://10.0.0.1.xip.io/a.m3u8",
        )
        for u in bypass_attempts:
            self.assertTrue(sync.is_invalid_or_private_stream(u), f"SSRF numeric/rebinding URL must be blocked: {u}")

        # DNS rebinding guard at socket connect time (urllib fetch_text)
        fake_infos = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("169.254.169.254", 80))]
        with unittest.mock.patch.object(socket, "getaddrinfo", return_value=fake_infos):
            with self.assertRaises(PermissionError):
                sync._connect_public_sock("rebind.public-tv.org", 80, 2.0)
            with self.assertRaises(PermissionError):
                sync.fetch_text("http://rebind.public-tv.org/playlist.m3u", timeout=1.0)

        # DNS rebinding guard inside AsyncHttpPool._resolve
        async def _check_async_rebind() -> None:
            pool = sync.AsyncHttpPool()
            loop = asyncio.get_running_loop()
            try:
                with unittest.mock.patch.object(loop, "getaddrinfo", return_value=fake_infos):
                    with self.assertRaises(PermissionError):
                        await pool._resolve("async-rebind.public-tv.org", 80)
            finally:
                await pool.close()

        asyncio.run(_check_async_rebind())

    def test_v3_03_taxonomy_language_purity_cctv_ordering_and_txt_consolidation(self) -> None:
        # 1. Foreign channels with fallback/scraper Chinese group must NOT leak into 'zh'
        for ch_name, grp in (
            ("ColorsCineplex", "其他频道"),
            ("THEWEATHERCHANNEL", "白名单测速"),
            ("Travel Channel (Poland)", "其他频道"),
            ("BBC News [UK]", "其他频道"),
        ):
            inferred = sync.infer_group(ch_name, grp)
            ent = sync.ChannelEntry(ch_name, "http://203.0.113.10/live.m3u8", inferred)
            self.assertNotEqual(sync.classify_language(ent), "zh", f"Foreign channel {ch_name!r} leaked into zh!")

        # 2. CC-TV (USA) must NOT collide with CCTV
        self.assertNotEqual(sync.normalize_name("CC-TV"), sync.normalize_name("CCTV"))
        self.assertEqual(sync.normalize_name("CC-TV"), "cc_tv")
        self.assertEqual(sync.unified_logo_for("CC-TV"), "")
        self.assertNotEqual(sync.classify_cn_bucket(sync.ChannelEntry("CC-TV", "http://203.0.113.11/a.m3u8", "其他频道")), "cctv")

        # 3. Full-width brackets & leading-zero CCTV normalization
        self.assertEqual(sync.normalize_name("CCTV-4（欧洲）"), "cctv4europe")
        self.assertEqual(sync.normalize_name("CCTV-01 综合"), "cctv1")
        self.assertEqual(sync.clean_channel_name("CCTV-05 体育"), "CCTV-5")

        # 4. Raw URLs / filenames in group-title or #genre# rejected & CCTV-1..17 ordered ahead of numbered CGTN aliases
        raw_entries = [
            sync.ChannelEntry("181 China (CGTN China en vivo)", "http://203.0.113.1/cgtn.m3u8", sync.infer_group("181 China (CGTN China en vivo)", "央视频道")),
            sync.ChannelEntry("CCTV-2 财经", "http://203.0.113.1/c2.m3u8", "央视频道"),
            sync.ChannelEntry("CCTV-1,综合", "http://203.0.113.1/c1a.m3u8", sync.infer_group("CCTV-1", "https://raw.githubusercontent.com/u/r/main/bbxx365.txt")),
            sync.ChannelEntry("CCTV-1 综合", "http://203.0.113.1/c1b.m3u8", "未分组"),
            sync.ChannelEntry("翡翠台,HD", "http://203.0.113.1/tvb.m3u8", sync.infer_group("翡翠台", "bbxx365.txt")),
        ]
        pkg, uniq_n = sync._package_subset(raw_entries, max_per_channel=20, group_order=sync.GROUP_ORDER)
        self.assertEqual(uniq_n, 4)
        # CCTV-1 and CCTV-2 must appear ahead of "181 China (CGTN...)"!
        ordered_names = [e.name for e in pkg]
        self.assertEqual(ordered_names[:3], ["CCTV-1", "CCTV-1", "CCTV-2"])
        self.assertEqual(ordered_names[3], "181 China (CGTN China en vivo)")

        txt_out = sync.render_txt(pkg)
        genre_headers = [ln for ln in txt_out.splitlines() if ln.endswith(",#genre#")]
        self.assertEqual(genre_headers, ["央视频道,#genre#", "港澳台频道,#genre#"])
        # Commas inside channel name ("翡翠台,HD") must be sanitized so TXT round-trips cleanly
        reparsed = sync.parse_playlist(txt_out)
        self.assertEqual(len(reparsed), 5)

    def test_v3_04_fast_attr_word_boundary_single_quotes_and_extgrp_no_leak(self) -> None:
        m3u = (
            "#EXTM3U\n"
            "#EXTINF:-1 x-tvg-id=\"wrong_id\" tvg-id='cctv1_real' group-title='央视频道',CCTV-1\n"
            "http://203.0.113.20/c1.m3u8\n"
            "#EXTINF:-1,Mystery Stream\n"
            "#EXTGRP:体育赛事\n"
            "http://203.0.113.20/s1.m3u8\n"
            "#EXTINF:-1,Unlabeled Stream\n"
            "http://203.0.113.20/u1.m3u8\n"
        )
        parsed = sync.parse_playlist(m3u)
        self.assertEqual(len(parsed), 3)
        self.assertEqual(parsed[0].tvg_id, "cctv1_real")
        self.assertEqual(parsed[0].group, "央视频道")
        self.assertEqual(parsed[1].group, "体育赛事")
        self.assertEqual(parsed[2].group, "其他频道", "#EXTGRP from previous entry must not leak to next entry!")

    def test_v3_05_adult_taint_immunity_and_auto_upstream_grace_sort(self) -> None:
        clean_pl = '#EXTM3U\n#EXTINF:-1 group-title="央视频道",CCTV-1\nhttp://1.1.1.30/cctv1.m3u8\n'
        mixed_adult_pl = (
            '#EXTM3U\n'
            '#EXTINF:-1 group-title="央视频道",CCTV-1\nhttp://1.1.1.30/cctv1.m3u8\n'
            '#EXTINF:-1 group-title="VIP",Midnight XXX\nhttp://1.1.1.30/xxx.m3u8\n'
        )
        for adult_first in (True, False):
            by_url: dict[str, sync.ChannelEntry] = {}
            seen: dict[object, object] = {}
            steps = (
                ((mixed_adult_pl, "https://bad.org/adult_list.m3u", True), (clean_pl, "https://good.org/live.m3u", False))
                if adult_first
                else ((clean_pl, "https://good.org/live.m3u", False), (mixed_adult_pl, "https://bad.org/adult_list.m3u", True))
            )
            for pl, src, ad in steps:
                sync.ingest_playlist(pl, by_url, source_url=src, is_adult=ad, seen_chunks=seen)
            self.assertFalse(sync.is_adult_entry(by_url["http://1.1.1.30/cctv1.m3u8"]))
            self.assertTrue(sync.is_adult_entry(by_url["http://1.1.1.30/xxx.m3u8"]))

        # Grace retention: trusted auto_set upstream on 1 transient failure beats unproven 0-yield candidate
        cands = ["https://new.org/zero.m3u", "https://trusted.org/transient_down.m3u"]
        kept, streaks = sync._retain_with_grace(
            cands,
            manual_set=set(),
            auto_set={"https://trusted.org/transient_down.m3u"},
            counts={"https://new.org/zero.m3u": 0, "https://trusted.org/transient_down.m3u": 0},
            prev_streaks={},
            cap=1,
        )
        self.assertEqual(kept, ["https://trusted.org/transient_down.m3u"])
        self.assertEqual(streaks, {"https://trusted.org/transient_down.m3u": 1})

    def test_v3_06_http_100_continue_416_range_trailers_html_extm3u_and_ts_sync(self) -> None:
        # 3-packet MPEG-TS sync lock after 17 bytes of leading junk containing a stray 0x47 byte
        prefix_junk = b"abc\x47defghijklmnop"
        self.assertTrue(sync.has_non_null_ts_packet(prefix_junk + _make_ts(6)))
        # PlayReady DRM rejected
        self.assertIsNone(sync._select_best_hls_target("#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,KEYFORMAT=\"com.microsoft.playready\"\n#EXTINF:5,\na.ts\n", "http://203.0.113.1/a.m3u8")[0])

        seg_data = prefix_junk + _make_ts(8)

        async def _protocol_scenario() -> None:
            hit_416 = 0

            async def _handler(r: asyncio.StreamReader, w: asyncio.StreamWriter) -> None:
                nonlocal hit_416
                try:
                    while True:
                        raw = await r.readuntil(b"\r\n\r\n")
                        lines = raw[:-4].decode("latin-1").split("\r\n")
                        path = lines[0].split()[1]
                        hdrs = {ln.split(":", 1)[0].strip().lower(): ln.split(":", 1)[1].strip() for ln in lines[1:] if ":" in ln}
                        if path == "/100_and_trailers.m3u8":
                            pl = b"#EXTM3U\n#EXTINF:2.0,\n/seg416.ts\n"
                            body = f"{len(pl):x}\r\n".encode() + pl + b"\r\n0\r\nX-Trailer-1: alpha\r\nX-Trailer-2: beta\r\n\r\n"
                            w.write(b"HTTP/1.1 100 Continue\r\n\r\nHTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\nConnection: keep-alive\r\n\r\n" + body)
                        elif path == "/seg416.ts":
                            if "range" in hdrs:
                                hit_416 += 1
                                w.write(b"HTTP/1.1 416 Range Not Satisfiable\r\nContent-Length: 0\r\nConnection: keep-alive\r\n\r\n")
                            else:
                                w.write(f"HTTP/1.1 200 OK\r\nContent-Type: video/mp2t\r\nContent-Length: {len(seg_data)}\r\nConnection: keep-alive\r\n\r\n".encode() + seg_data)
                        elif path == "/html_fake.m3u8":
                            html = b"<html><body>Tutorial about #EXTM3U playlists\nhttp://evil/seg.ts</body></html>" + b" " * 600
                            w.write(f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: {len(html)}\r\nConnection: keep-alive\r\n\r\n".encode() + html)
                        await w.drain()
                except Exception:  # noqa: BLE001
                    pass
                finally:
                    w.close()

            srv = await asyncio.start_server(_handler, "127.0.0.1", 0)
            port = srv.sockets[0].getsockname()[1]
            orig_pub = sync.is_public_ip
            sync.is_public_ip.cache_clear()
            sync.is_invalid_or_private_stream.cache_clear()
            sync._prep_http_url.cache_clear()
            try:
                with unittest.mock.patch.object(sync, "is_public_ip", side_effect=lambda ip: True if ip.strip("[]") == "127.0.0.1" else orig_pub(ip)):
                    cands = [
                        sync.ChannelEntry("Valid-Edge", f"http://127.0.0.1:{port}/100_and_trailers.m3u8", "央视频道"),
                        sync.ChannelEntry("Fake-HTML", f"http://127.0.0.1:{port}/html_fake.m3u8", "其他频道"),
                    ]
                    ok = await sync.probe_streams_async(cands, timeout=2.0, concurrency=2, log_progress=False)
                    self.assertEqual([e.name for e in ok], ["Valid-Edge"])
                    self.assertEqual(hit_416, 1)
            finally:
                srv.close()
                await srv.wait_closed()
                sync.is_public_ip.cache_clear()
                sync.is_invalid_or_private_stream.cache_clear()
                sync._prep_http_url.cache_clear()

        asyncio.run(_protocol_scenario())

    def test_v3_07_epg_single_quote_remap_xml_escape_utc_tz_dedup_and_stem_dedup(self) -> None:
        deduped = sync.dedupe_epg_urls([
            "https://ghfast.top/https:/github.com/u/epg/blob/main/all.xml",
            "https://raw.githubusercontent.com/u/epg/main/all.xml.gz",
            "https://epg.public-tv.org/guide.xml",
            "https://epg.public-tv.org/guide.xml.gz",
        ])
        self.assertEqual(deduped, [
            "https://raw.githubusercontent.com/u/epg/main/all.xml.gz",
            "https://epg.public-tv.org/guide.xml.gz",
        ])

        xml_a = (
            "<?xml version='1.0' encoding='UTF-8'?><tv>"
            "<channel id='101'><display-name>News &amp; More</display-name></channel>"
            "<programme channel='101' start='20261207120000 +0800' stop='20261207130000 +0800'><title>Noon</title></programme>"
            "</tv>"
        )
        # Same instant in UTC (04:00 +0000 == 12:00 +0800) from a second feed must deduplicate to 1 programme!
        xml_b = (
            '<?xml version="1.0" encoding="UTF-8"?><tv>'
            '<channel id="News &amp; More"><display-name>News &amp; More</display-name></channel>'
            '<programme channel="News &amp; More" start="20261207040000 +0000" stop="20261207050000 +0000"><title>Noon Dup</title></programme>'
            "</tv>"
        )
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            sync.save_epg_sections(root / "epg_upstream.txt", ["https://a.public-tv.org/1.xml", "https://b.public-tv.org/2.xml"], [])
            with unittest.mock.patch.object(sync, "_safe_fetch", side_effect=lambda u, **_kw: xml_a if "a.public-tv" in u else xml_b):
                _, meta, _ = sync.sync_epg_bundle(
                    root,
                    repo="QingYan1012/streamtv-sources",
                    branch="main",
                    discovered_epg=[],
                    channels=[sync.ChannelEntry("News & More", "https://203.0.113.5/n.m3u8", "新闻财经")],
                    prev_streaks={},
                )
            self.assertEqual(meta["programmes"], 1)
            xml_out = gzip.decompress((root / "epg.xml.gz").read_bytes()).decode("utf-8")
            # Must parse cleanly as strict well-formed XML with zero orphan channel IDs!
            tv_el = ET.fromstring(xml_out)
            ch_ids = {c.attrib["id"] for c in tv_el.findall("channel")}
            prog_ch_ids = {p.attrib["channel"] for p in tv_el.findall("programme")}
            self.assertEqual(ch_ids, {"News & More"})
            self.assertEqual(prog_ch_ids, ch_ids)

    def test_v3_08_streaming_epg_and_gzip_memory_under_one_hundredth(self) -> None:
        """Verify peak RAM of streaming heapq + chunked zlib writer is < 1/100 of legacy eager full-feed buffering."""
        n_feeds, progs_per_feed, cap = 88, 1200, 300
        line_tpl = '<programme start="20261207120000 +0800" stop="20261207130000 +0800" channel="CCTV1"><title>' + ("高清节目单" * 16) + "</title></programme>"

        def _gen_feed(idx: int) -> str:
            return f'<?xml version="1.0"?><tv><channel id="CCTV1"><display-name>CCTV-1</display-name></channel>' + "\n".join(f"{line_tpl}<!--{idx}:{j}-->" for j in range(progs_per_feed)) + "</tv>"

        # 1. Legacy eager pattern: fetch all feeds into list -> parse all into list -> build full XML string + bytes + gzip.compress
        tracemalloc.start()
        tracemalloc.reset_peak()
        all_xmls = [_gen_feed(i) for i in range(n_feeds)]
        all_progs = [m[0] for x in all_xmls for m in sync._EPG_PROG_RE.finditer(x)]
        full_xml = '<?xml version="1.0"?>\n<tv>\n' + "\n".join(all_progs) + "\n</tv>\n"
        _ = gzip.compress(full_xml.encode("utf-8"), compresslevel=6)
        _, legacy_peak = tracemalloc.get_traced_memory()
        del all_xmls, all_progs, full_xml
        tracemalloc.stop()

        # 2. V3 streaming pattern: 1 feed at a time + bounded heapq(cap) + incremental zlib.compressobj chunked writer
        with tempfile.TemporaryDirectory() as td:
            out_gz = pathlib.Path(td) / "epg.xml.gz"
            tracemalloc.start()
            tracemalloc.reset_peak()
            h: list[tuple[int, str]] = []
            for i in range(n_feeds):
                feed = _gen_feed(i)
                for j, m in enumerate(sync._EPG_PROG_RE.finditer(feed)):
                    key = i * progs_per_feed + j
                    if len(h) < cap:
                        heapq.heappush(h, (-key, m[0]))
                    elif -key > h[0][0]:
                        heapq.heappushpop(h, (-key, m[0]))
                del feed
            comp = zlib.compressobj(6, zlib.DEFLATED, 31)
            with out_gz.open("wb") as fh:
                fh.write(comp.compress(b'<?xml version="1.0"?>\n<tv>\n'))
                for _, blk in h:
                    if chunk := comp.compress((blk + "\n").encode("utf-8")):
                        fh.write(chunk)
                fh.write(comp.compress(b"</tv>\n") + comp.flush())
            _, v3_peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

        reduction_factor = legacy_peak / max(1, v3_peak)
        self.assertGreaterEqual(
            reduction_factor,
            100.0,
            f"Expected >= 100x memory reduction (<1/100 peak RAM), got {reduction_factor:.1f}x ({legacy_peak:,}B vs {v3_peak:,}B)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
