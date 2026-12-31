import asyncio
import gzip
import json
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import channel_catalog as catalog
import channel_guard as guard
import harvest
import quality_packs as packs
import quality_probe
import regional
import smart
import sync


def feed(title,host,ident="",path="stream"):
    return sync.ChannelEntry(title,f"https://{host}/{path}","新闻",tvg_id=ident,
                             source_url="https://upstream.example/news",latency_ms=120)


class Quality(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.addCleanup(guard.load,self.root/"empty")
        guard.load(self.root)
        self.batch=harvest.Harvest(self.root,[],[])
        self.batch.scores={}
        self.batch.previous_names={"previous"}
        self.batch.capacity={"auto_limit":500}
        self.args=SimpleNamespace(repo=smart.REPO,branch="main")
        self.epg="https://example.org/guide.xml"
        self.batch.catalog=catalog.registry([dict(id="Anhui.cn",name="Anhui",alt_names=["安徽卫视"])])
        (self.root/"epg.xml.gz").write_bytes(gzip.compress(b'<tv><channel id="Anhui.cn"><display-name>Anhui</display-name></channel><channel id="X"/><programme channel="Anhui.cn"/></tv>'))

    def test_watch(self):
        files=[str(chr(97+i))+"/telecom.txt" for i in range(24)]+["../invalid"]
        self.assertEqual(catalog.watch(files,0,8),catalog.watch(files,1,8))
        self.assertFalse(set(catalog.watch(files,1,8)) & set(catalog.watch(files,2,8)))
        self.assertEqual(len(catalog.watch(files,4,100)),24)

    def test_metadata_cache(self):
        with patch.object(sync,"fetch_text",return_value='[{"name":"News","id":"News.uk"}]'):
            self.assertIn("News.uk",catalog.download(sync,self.root)[0])
        with patch.object(sync,"fetch_text",side_effect=TimeoutError):
            self.assertIn("News.uk",catalog.download(sync,self.root)[0])
            self.assertEqual(catalog.download(sync),({},{}))

    def test_disambiguation(self):
        db=catalog.registry([dict(id=i,name="News") for i in ["News.uk","News.us"]])
        self.assertFalse(catalog.identify(feed("News","news.example"),db))
        available,labels=catalog.guides(self.root/"epg.xml.gz")
        self.assertNotIn("X",available)
        e=feed("安徽卫视","news.example","Anhui.cn@China")
        self.assertEqual(catalog.match(e,self.batch.catalog,available,labels)[0],"")
        e.tvg_id=""
        self.assertEqual(catalog.match(e,self.batch.catalog,available,labels)[0],"Anhui.cn")

    def test_screen(self):
        self.batch.catalog=catalog.registry([dict(id="X.xx",name="TestAlias",is_nsfw=True)])
        e=feed("TestAlias","a.example")
        blocked=feed("Public","denied.example")
        self.batch.policy["deny_hosts"]=["denied.example"]
        rows={x.url:x for x in [e,blocked]}
        catalog.screen(self.batch,rows,{})
        self.assertTrue(sync.is_adult_entry(e))
        self.assertNotIn(blocked.url,rows)

    def test_scoring(self):
        self.assertEqual(packs.score(feed("x","a.example"),8,
            dict(height=2160,decoded=True,paired=True,flags=[]),True,True,1),100)
        self.assertEqual(packs.grade(95),"S+")
        self.assertEqual(packs.grade(69),"C")

    def test_subscription_evidence(self):
        e=feed("安徽卫视","a.example")
        other=feed("安徽卫视","a.example",path="mirror")
        third=feed("安徽卫视","b.example")
        bad=feed("example","c.example")
        bad.height=2160
        self.batch.media={e.url:dict(decoded=True,paired=True,height=2160,width=3840,
                          codec="hevc",kbps=8000,flags=[]),bad.url:dict(decoded=True,flags=["black"])}
        items=[e,other,third,bad]
        with patch.object(sync,"_STABILITY_MAP",{sync.v4_engine.url_stability_id(e.url):[255,100]}):
            packs.package(sync,self.root,self.batch,items,self.args,[self.epg])
        def count(k):
            return self.batch.extra[k]["streams"]
        self.assertEqual(count("best_one"),1)
        self.assertEqual(count("best_three"),2)
        self.assertEqual(count("multi_host"),2)
        self.assertEqual(count("verified_4k"),1)
        self.assertEqual(count("epg_verified"),3)
        self.assertEqual(count("ultra_stable"),1)
        self.assertEqual(count("tv_compatible"),0)
        self.assertEqual(count("new_verified"),1)
        self.assertIn('x-q="1|',e._m3u)
        self.assertEqual(e._m3u.split('x-q="',1)[1].split('"',1)[0].split('|')[10:12],['hevc','2160'])
        self.assertEqual(len(self.batch.extra),12)
        for k in self.batch.extra:
            path=self.root/"playlists"/k
            self.assertTrue(path.with_suffix(".m3u").exists())
            self.assertNotIn(bad.url,path.with_suffix(".txt").read_text(encoding="utf8"))
        guard.final_check(self.root,sync.v4_engine)

    def test_missing_guide(self):
        (self.root/"epg.xml.gz").write_bytes(b"bad")
        packs.package(sync,self.root,self.batch,[feed("news","news.example")],self.args,[self.epg])
        self.assertEqual(self.batch.summary["quality"]["matched"],0)

    def test_protected(self):
        e=feed("channel","a.example")
        raw=b'#EXTM3U\n#EXT-X-KEY:METHOD=SAMPLE-AES,KEYFORMAT="com.apple.streamingkeydelivery"'
        self.assertTrue(guard.inspect_response(e,None,e.url,raw,sync))
        self.assertTrue(guard.blocked(e.url))
        self.assertEqual(guard.fault(451,b""),"region_or_legal")
        self.assertEqual(guard.fault(401,b""),"access_denied")

    def test_two_samples(self):
        with patch.object(quality_probe,"inspect",return_value={}):
            record=quality_probe.evidence(b"a",b"b",True,["static"],lambda _: (True,["static"]))
            self.assertEqual(record["repeat"],"static")
            clean=quality_probe.evidence(b"a",b"b",True,["static"],lambda _: (True,[]))
            self.assertNotIn("repeat",clean)

    def test_alias_and_plus(self):
        self.assertEqual(catalog.key("中央电视台综合频道"),catalog.key("CCTV-1综合"))
        self.assertNotEqual(catalog.key("CCTV5"),catalog.key("CCTV5+"))

    def test_staged_evidence(self):
        import time
        e=feed("CCTV1","test.example")
        async def sample(rows,hits,until,evidence=None):
            self.assertEqual(len(rows),1)
            evidence[0]=dict(decoded=True,flags=["static"],repeat="static")
            return {"attempts":1,"decoded":1}
        with patch.dict("os.environ",{"STREAMTV_SLOT":"1234","STREAMTV_STAGE":"x"}), patch.object(regional,"decode_sample",sample):
            quality_probe.sample(sync,self.batch,[e],time.monotonic()+45)
            self.assertFalse(guard.blocked(e.url))
            self.batch.epoch+=1
            quality_probe.sample(sync,self.batch,[e],time.monotonic()+45)
            self.assertTrue(guard.blocked(e.url))

    def test_failed_deep_probe_not_advertised(self):
        class Pool:
            async def fetch(self,*args,**kwargs):
                return 403,{},b"",""
            async def close(self):
                pass
        e=feed("CCTV1","a.example")
        details={}
        with patch.object(sync,"AsyncHttpPool",return_value=Pool()),patch("shutil.which",return_value="mock"):
            asyncio.run(regional.decode_sample([[e.name,e.url,e.group]],[[0]],evidence=details))
        self.batch.media[e.url]=details[0]
        packs.package(sync,self.root,self.batch,[e],self.args,[self.epg])
        self.assertEqual(self.batch.extra["best_one"]["streams"],0)

    def test_host_and_codec_filters(self):
        e=feed("Demo HD","live.cgtn.com")
        self.batch.policy["official_hosts"]=["live.cgtn.com"]
        self.batch.media[e.url]=dict(decoded=True,paired=True,flags=[],width=1920,height=1080,
                codec="h264",audio="aac",kbps=1500)
        packs.package(sync,self.root,self.batch,[e],self.args,[self.epg])
        for k in ["low_bandwidth","verified_hd","low_latency","official","tv_compatible"]:
            self.assertEqual(self.batch.extra[k]["streams"],1)
        self.assertEqual(self.batch.extra["verified_4k"]["streams"],0)

    def test_no_budget(self):
        with patch("os.environ",{"STREAMTV_SLOT":"123","STREAMTV_STAGE":"stage"}):
            quality_probe.sample(sync,self.batch,[],0)
            self.assertTrue(self.batch.deep["deferred"])
