import datetime as dt
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import harvest
import mirror_health as mh
import readme_stats
import regional
import smart
import source_insights as si
import sync


class Insights(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = "https://raw.githubusercontent.com/news/demo/main/test.m3u"

    def test_target_missing_single_unstable(self):
        (self.root/"sources").mkdir()
        (self.root/"sources/template_cn_lite.txt").write_text("CCTV-1\nCCTV-2\nCCTV-3\n",encoding="utf8")
        (self.root/"live.m3u").write_text("#EXTM3U\n#EXTINF:-1,CCTV-1\nhttps://a.example.com/1.ts\n"
            "#EXTINF:-1,CCTV-2\nhttps://a.example.com/2.ts\n#EXTINF:-1,CCTV-2\nhttps://b.example.com/1.ts\n")
        queries,gaps,hosts = si.target_queries(self.root,sync,123)
        self.assertEqual(len(gaps),3)
        self.assertEqual(len(queries),3)
        self.assertEqual(len(hosts[sync.normalize_name("CCTV-2")]),2)

    def test_near_duplicates_and_small_feeds(self):
        entries = []
        for i in range(50):
            e = sync.ChannelEntry("News",f"https://example.org/{i}","News")
            e.source_urls = {"a","b"} if i<47 else {"a","c"}
            entries.append(e)
        self.assertEqual(si.similar(entries),{"b"})

    def test_pool_expiry_readmission_and_private_queries(self):
        b = harvest.Harvest(self.root,[],[])
        b.scores = {si.engine.url_stability_id(self.src):.85}
        other = self.src.replace("test","alternate")
        si.rotate(b,[self.src,other,self.src+"?token=ignore"],[],{self.src:3})
        self.assertEqual(b.summary["pools"],{"reserve":1,"recovery":1})
        self.assertNotIn("token",b.reserve_path.read_text())
        with patch.dict(os.environ,STREAMTV_SLOT=str((b.epoch+2)*21600)):
            promoted = harvest.Harvest(self.root,[],[])
        self.assertEqual(promoted.waiting,[self.src])
        promoted.scores = {}
        si.rotate(promoted,[],[self.src],{})
        self.assertNotIn(self.src,si.read(b.reserve_path,{}))

    def test_ranking_window_and_dedup(self):
        b = harvest.Harvest(self.root,[],[])
        e = sync.ChannelEntry("News","https://example.org/1","News")
        e.source_url = self.src
        for day in [0,0,9]:
            b.epoch = 100+4*day
            si.leaderboard(b,sync,[e],set(),{})
        self.assertEqual(b.summary["7d"][0]["new"],1)
        self.assertEqual(b.summary["30d"][0]["new"],2)
        self.assertNotIn("https",str(b.summary))

    def test_sample_flags_and_focus(self):
        black = bytes(32*18*8)
        self.assertIn("black",regional.frame_flags(black,b"Audio: aac")[1])
        self.assertIn("static",regional.frame_flags(bytes([100])*len(black),b"Audio: aac")[1])
        self.assertEqual(regional.frame_flags(b"",b"Audio: aac"),(False,["no_video"]))
        rows = [[f"CCTV-{i}","x","News"] for i in range(500)]
        normal,extra = regional.sample_groups(rows,[(i,) for i in range(500)],True)
        self.assertEqual(len(normal),100)
        self.assertTrue(12<=len(extra)<=60)
        self.assertFalse(set(normal)&set(extra))

    def test_recent_ranking_and_per_file_veto(self):
        feed = {"live.m3u":b"a"}
        report = mh.scan(feed,"a/b","main","f"*40,"new",{},fetch=lambda u:(b"a",3))
        history = [{"release":"old","time":report["checked_at"],"health":{
            k:dict(ok=int(k!="gcore" and k!="fastly"),total=1) for k in mh.KEYS}}]
        mh.rank(report,history)
        self.assertEqual(smart.order(report,"live.m3u")[:2],["raw","cdn"])
        report["measurements"]["live.m3u"]["raw"]["state"]="mismatch"
        self.assertEqual(smart.order(report,"live.m3u")[0],"cdn")
        self.assertEqual(smart.order(report,"live.m3u")[-3:],["pinned","fastly_sha","smart"])

    def test_recovery_confirmations_and_no_double_count(self):
        start = dt.datetime.now(dt.timezone.utc)-dt.timedelta(minutes=15)
        def step(old,state,offset):
            return mh.transition(old,state,(start+dt.timedelta(minutes=offset)).isoformat(),120,None)
        first = step({},"mismatch",0)
        one = step(first,"ok",5)
        self.assertEqual(one["state"],"confirming")
        two = step(one,"ok",15)
        self.assertEqual(two["recovery_seconds"],900)
        two["fresh_recovery"]=True
        args = {"live.m3u":b"a"},"a/b","main","f"*40,"same"
        good = lambda u:(b"a",0)
        report = mh.scan(*args,{},fetch=good)
        report["measurements"]["live.m3u"]["gcore"]=two
        mh.rank(report,[])
        history = mh.history([],report)
        retry = mh.scan(*args,report,fetch=good,retry=True)
        mh.rank(retry,history)
        self.assertEqual(retry["health"]["gcore"]["recovery_count"],1)
        self.assertEqual(retry["health"]["gcore"]["recovery_median"],900)
        (self.root/"docs/dashboard").mkdir(parents=True)
        (self.root/"docs/dashboard/delivery.json").write_text(json.dumps(retry))
        for i in range(4):
            self.assertIn("900s",str(readme_stats.delivery(self.root,{"updated_at":"same"},lambda t:t.split("|")[i],"test")))
