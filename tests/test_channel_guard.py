import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import sync
import channel_guard as guard
import v4_engine as engine


class GuardTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.root=Path(tmp.name)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(guard.load,self.root)
        self.addCleanup(lambda: (self.root/"playlists/.channel-memory.json").unlink(missing_ok=True))
        guard.load(self.root)

    def test_names(self):
        for n in ["官\u200b網地址","打赏长久使用","免費訂閲:請勿販賣","購物","ＱＶＣ２",
                  "订 阅 我 就 发 财","九屏测试","测-试8","HSN","Gem Shopping Network","公告栏"]:
            self.assertTrue(sync.is_ad_entry(sync.ChannelEntry(n,"https://example.org/live","新闻")),n)
        for n in ["北京欢迎你","东方卫视","CGTN","第一财经","本港台","测试工程师访谈","CCTV5+体育 -测试","加勒比海盗系列"]:
            e=sync.ChannelEntry(n,"https://example.org/live","新闻")
            self.assertFalse(sync.is_ad_entry(e) or sync.is_adult_entry(e),n)

    def test_memory_across_alias_token_and_restarts(self):
        url="https://example.org/watch?id=23&token=sensitive"
        other="https://example.org/watch?id=24&token=sensitive"
        by_url={}
        text=f"#EXTM3U\n#EXTINF:-1,CCTV1\n{url}\n#EXTINF:-1,分享更新\n{url}\n#EXTINF:-1,CCTV2\n{other}\n"
        sync.ingest_playlist(text,by_url,seen_chunks={})
        old={engine.url_stability_id(url):[255,5]}
        guard.prune(self.root,by_url,old,engine)
        self.assertFalse(old)
        self.assertEqual(set(by_url),{other})
        saved=(self.root/"playlists/.channel-memory.json").read_text()
        self.assertNotIn("sensitive",saved)
        self.assertNotIn("example.org",saved)
        guard.load(self.root)
        self.assertTrue(guard.blocked(url.replace("sensitive","rotated")))
        self.assertFalse(guard.blocked(other))
        sync.ingest_playlist(text,by_url,seen_chunks={})
        guard.prune(self.root,by_url,old,engine)
        self.assertEqual(set(by_url),{other})

    def test_txt_and_credit(self):
        db={}
        sync.ingest_playlist("公告栏,https://example.org/a\nRTV Noord Extra - github.com/Free-IPTV,https://example.org/b\n",db)
        guard.prune(self.root,db,{},engine)
        self.assertEqual([e.name for e in db.values()],["RTV Noord Extra"])
        self.assertTrue(guard.blocked("https://example.org/a"))

    def test_adult_alias_never_enters_public(self):
        url="https://example.org/series/123"
        db={}
        sync.ingest_playlist(f"News,{url}\nFC2PPV-1234567,{url}\n",db)
        guard.prune(self.root,db,{},engine)
        self.assertTrue(sync.is_adult_entry(db[url]))
        self.assertFalse(sync.is_adult_entry(sync.ChannelEntry("News","https://example.org/series/234","news")))

    def test_worker_evidence_survives_rename(self):
        import time
        url="https://example.org/disguised"
        e=sync.ChannelEntry("News",url,"news")
        async def fake(entries,*,budget,**kwargs):
            budget.start()
            self.assertTrue(guard.media_ad(entries[0],budget,"官方旗舰店",sync._is_ad_str))
            guard.load(self.root)
            return []
        engine.run_probes([e],fake,3,16,time.monotonic()+60)
        self.assertTrue(guard.blocked(url))
        self.assertFalse(guard.blocked("https://example.org/other"))
        guard.verified([],self.root,{},sync)
        guard.load(self.root)
        self.assertTrue(sync.is_ad_entry(e))

    def test_paused_pack_and_final_gate(self):
        folder=self.root/"playlists"
        folder.mkdir()
        m3u=folder/"domestic.m3u"
        txt=m3u.with_suffix(".txt")
        m3u.write_text("#EXTM3U\n#EXTINF:-1,测试1\nhttps://example.org/a\n#EXTINF:-1,CCTV2\nhttps://example.org/b\n",encoding="utf8")
        txt.write_text("测试1,https://example.org/a\nCCTV2,https://example.org/b\n",encoding="utf8")
        with self.assertRaises(ValueError):
            guard.final_check(self.root,engine)
        status={"categories":{}}
        guard.clean_retained(self.root,status,["domestic"],sync,engine)
        guard.final_check(self.root,engine)
        self.assertEqual(status["regional_removed"],1)
        for p in (m3u,txt):
            self.assertNotIn("测试1",p.read_text(encoding="utf8"))
            self.assertIn("CCTV2",p.read_text(encoding="utf8"))
