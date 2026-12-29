import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import sync
import channel_guard as g
import ip_families
import readme_stats
import smart


class AutomaticFiltering(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.addCleanup(g.load,self.root/"empty")
        g.load(self.root)
        self.url="https://station.example/live/a?token=old"
        self.entry=sync.ChannelEntry("CCTV1",self.url,"央视")

    def test_sources(self):
        data=('#EXTM3U\n#EXTINF:-1 tvg-name="扫&#30721;进群",News\n'+self.url+
              '\n#EXTINF:-1 group-title="成人频道",Other\nhttps://station.example/live/b')
        self.assertEqual(g.audit(sync,data),dict(total=2,blocked=1,adult=1))
        g.save(self.root)
        g.load(self.root)
        self.assertTrue(g.blocked(self.url.replace("old","new")))
        self.assertTrue(g.adult("Other","https://station.example/live/b"))
        self.assertFalse(g.blocked("https://station.example/live/c"))
        self.assertEqual(g.audit(sync,"购物,#genre#\n新闻,http://a.example/a#http://a.example/b")["blocked"],2)

    def test_conflict(self):
        (self.root/"live.m3u").write_text("#EXTINF:-1,CCTV1\n"+self.url)
        g.begin(self.root,sync.v4_engine)
        g.observe("扫码进群",self.url)
        self.assertTrue(g.blocked(self.url))
        self.assertFalse(g.known(self.url))

    def test_review(self):
        budget=SimpleNamespace(review_routes={})
        clip=b"#EXTM3U\n#EXTINF:10,\na.ts\n#EXT-X-ENDLIST\n"
        loop=b"#EXTM3U\n"+b"#EXTINF:10,\na.ts\n#EXTINF:10,\nb.ts\n"*3
        def check(data):
            return g.inspect_response(self.entry,budget,self.url,data,sync)
        with patch.object(g,"slot",return_value=30):
            self.assertFalse(check(loop+b"#EXT-X-BYTERANGE:8\n"))
            self.assertFalse(check(clip.split(b"#EXT-X-ENDLIST")[0]))
            for data in (clip,loop):
                self.assertTrue(check(data))
                g.load(self.root)
            self.assertTrue(g.media_ad(self.entry,budget,"CCTV5",sync._is_ad_str))
            self.assertEqual(budget.review_routes[g.fingerprint(self.url)],"identity")
            g.merge_review(budget.review_routes)
            g.save(self.root)
        for slot,blocked in [(31,True),(32,False)]:
            with patch.object(g,"slot",return_value=slot):
                g.load(self.root)
                self.assertEqual(g.blocked(self.url),blocked)

    def test_pair(self):
        entries=[self.entry]
        m3u=sync.render_m3u(entries,"https://example.org/list.m3u")
        ip_families.check_pair("cn_ipv6_best",entries,m3u,sync.render_txt(entries))
        with self.assertRaises(ValueError):
            ip_families.check_pair("cn_ipv6_best",entries,m3u,"")

    def test_six_packs(self):
        cats={k:dict(streams=0) for k in ip_families.KEYS if "ipv6" in k}
        self.assertEqual(len(cats),6)
        status=dict(updated_at="2026-12-29T15:37:00+08:00",categories=cats,
                    performance=dict(families={"4":{"tested":0},"6":{"tested":0},"trend":[]}))
        (self.root/"status.json").write_text(json.dumps(status))
        (self.root/"playlists").mkdir()
        for k in cats:
            for ext in ["m3u","txt"]:
                (self.root/f"playlists/{k}.{ext}").write_text("#EXTM3U\n" if ext=="m3u" else "")
        manifest=smart.build(self.root,self.root/"site")
        for i in range(4):
            rendered=readme_stats.render(self.root,status,i)
            for k in cats:
                for ext in ["m3u","txt"]:
                    name=f"playlists/{k}.{ext}"
                    self.assertIn(name,manifest["files"])
                    self.assertIn("/smart/"+name,rendered)
