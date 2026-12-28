"""Offline source admission and contribution checks."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import harvest
import sync
import readme_stats


class PriorityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root/"sources").mkdir()
        self.url = "https://raw.githubusercontent.com/example/test/main/new.m3u"
        (self.root/"sources/observation.txt").write_text(self.url+"\n")
        self.items = [sync.ChannelEntry("News"+str(i),f"https://media.example.org/{i}.ts","News")
                      for i in range(12)]

    def test_configuration(self):
        first = harvest.configured(ROOT,"priority")
        watch = harvest.configured(ROOT,"observation")
        manual,auto = harvest.inputs(sync,ROOT,ROOT/"upstream.txt")
        self.assertEqual(len(set(first)),3)
        self.assertEqual(len(set(watch)),2)
        self.assertEqual(manual[:3],first)
        self.assertFalse(set(first)&set(auto))
        self.assertFalse(set(watch)&set(manual))

    def round(self,epoch,hits):
        with patch.dict(os.environ,STREAMTV_SLOT=str(epoch*21600)):
            b = harvest.Harvest(self.root,[],[])
        table,valid = {},set()
        groups = {"body":([self.url],self.items)}
        with patch.object(sync,"probe_streams_async",return_value=self.items[:hits]):
            harvest.merge_candidates(sync,groups,table,valid,b)
        b.finish([],[],valid)
        return len(table),valid,b.summary["promoted"]

    def test_two_consecutive_slots_only(self):
        self.assertEqual(self.round(100,6),(0,set(),0))
        self.assertEqual(self.round(100,6),(0,set(),0))
        self.assertEqual(self.round(102,6),(0,set(),0))
        self.assertEqual(self.round(103,5),(0,set(),0))
        self.assertEqual(self.round(104,8),(0,set(),0))
        self.assertEqual(self.round(105,6),(12,{self.url},1))
        self.assertNotIn(self.url,harvest.Harvest(self.root,[],[self.url]).waiting)

    def test_missing_observation_resets(self):
        self.round(100,12)
        with patch.dict(os.environ,STREAMTV_SLOT=str(101*21600)):
            b = harvest.Harvest(self.root,[],[])
            b.finish([],[],[])
        self.assertEqual(self.round(102,12)[0],0)

    def test_reject_duplicate_of_known_feed(self):
        b = harvest.Harvest(self.root,[],[])
        b.known_bodies.add(harvest.digest(b"duplicate"))
        groups = {}
        harvest.candidate(sync,b,self.url,"duplicate",groups)
        self.assertEqual((groups,b.duplicates),({},1))

    def test_public_rows_and_distinct_sample(self):
        b = harvest.Harvest(self.root,[],[])
        items = self.items[:8]*3+[sync.ChannelEntry("Demo","http://127.0.0.1/media","News")]
        groups = {}
        with patch.object(sync,"parse_playlist",return_value=items):
            harvest.candidate(sync,b,self.url,"new",groups)
        self.assertEqual(list(groups.values()),[None])

    def test_metrics_keep_shared_routes_distinct(self):
        b = harvest.Harvest(self.root,[],[])
        b.priority = ["https://raw.githubusercontent.com/test/source/main/live.m3u"]
        item = self.items[0]
        item.source_urls = {self.url,*b.priority}
        (self.root/"live.m3u").write_text("#EXTM3U\n#EXTINF:-1,News0\nhttps://old.example.org/a.ts\n")
        b.contributions(sync,[item],{harvest.KEY(item.url):[15,20]})
        self.assertEqual(b.summary["new_routes"],1)
        self.assertEqual(b.summary["new_channels"],0)
        self.assertEqual(b.summary["new_hosts"],1)
        self.assertEqual(b.summary["stable"],1)
        self.assertEqual(sum(v["published"] for v in b.summary["sources"].values()),2)
        (self.root/"docs/dashboard").mkdir(parents=True)
        (self.root/"docs/dashboard/history.json").write_text("[]")
        for i in range(4):
            output = readme_stats.quality({"performance":{"contributions":b.summary}},
                                          lambda text:text.split("|")[i],self.root)
            self.assertIn("example/test","\n".join(output))

    def test_end_to_end_priority_then_observation(self):
        primary = "https://raw.githubusercontent.com/example/channel/main/live.m3u"
        (self.root/"sources/priority.txt").write_text(primary+"\n")
        def fetch(url,**kw):
            if url not in (primary,self.url):
                return ""
            label = "Primary" if url==primary else "Observed"
            return "#EXTM3U\n"+"".join(f"#EXTINF:-1,{label}{i}\nhttps://media.example.org/{label}/{i}.ts\n" for i in range(60))
        def complete(entries,*args):
            return entries,{"probe_queued":len(entries),"probe_deferred":0}
        async def sample(entries,**kw):
            return entries[:6]
        for epoch in (100,101):
            with (patch.dict(os.environ,STREAMTV_SLOT=str(epoch*21600)),
                  patch.object(sys,"argv",["sync.py","--root",str(self.root)]),
                  patch.object(sync,"load_unified_logo_index",return_value={}),
                  patch.object(sync,"fetch_text",side_effect=fetch),
                  patch.object(sync,"_can_connect_v6",return_value=False),
                  patch.object(sync,"probe_streams_async",side_effect=sample),
                  patch.object(sync.regional,"snapshot",side_effect=complete),
                  patch.object(sync,"sync_epg_bundle",return_value=("",{},{}))):
                self.assertEqual(sync.main(),0)
            manual,auto = sync.load_upstream_sections(self.root/"upstream.txt")
            self.assertIn(primary,manual)
            self.assertEqual(self.url in auto,epoch==101)
            summary = json.loads((self.root/"status.json").read_bytes())["performance"]["contributions"]
            self.assertEqual(summary["sources"][primary]["published"],60)
            self.assertEqual(summary["sources"][self.url]["published"],0 if epoch==100 else 60)
