"""Offline checks for the production collection, schedule and cache paths."""
import contextlib
import datetime as dt
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import harvest
import mirror_health
import regional
import release_slot
import sync
import readme_stats
import v4_engine


class Reply(io.BytesIO):
    def __init__(self,url,text):
        super().__init__(text.encode())
        self.url = url
        self.headers = {"ETag":'"v1"', "Last-Modified":"Sun, 27 Dec 2026 19:37:00 GMT"}

    def geturl(self):
        return self.url


class HarvestTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.url = "https://tv.example.org/list.m3u"
        self.body = "#EXTM3U\n#EXTINF:-1,Demo\nhttps://video.example.org/test.ts\n"
        self.env = patch.dict(os.environ, STREAMTV_HTTP_CACHE=temp.name)
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_conditional_download_and_damaged_body(self):
        batch = harvest.Harvest(self.root,[self.url],[])
        with patch.object(sync._SAFE_OPENER,"open",return_value=Reply(self.url,self.body)):
            self.assertEqual(batch.fetch(sync,self.url)[0],self.body)
        def unchanged(req, **kw):
            self.assertEqual(req.get_header("If-none-match"),'"v1"')
            self.assertIn("If-modified-since",req.headers)
            raise urllib.error.HTTPError(self.url,304,"Not Modified",{},None)
        with patch.object(sync._SAFE_OPENER,"open",side_effect=unchanged):
            self.assertEqual(batch.fetch(sync,self.url)[:2],(self.body,"unchanged"))
        path = next(batch.cache.iterdir())
        path.write_bytes(b"bad cache")
        with patch.object(sync._SAFE_OPENER,"open",return_value=Reply(self.url,"updated")) as call:
            self.assertEqual(batch.fetch(sync,self.url)[0],"updated")
            self.assertNotIn("If-none-match",call.call_args.args[0].headers)

    def test_manual_sources_always_checked_rotated_sources_keep_history(self):
        b = harvest.Harvest(self.root,[],[self.url])
        b.old[harvest.KEY(self.url)] = {"score":.3,"runs":5}
        key = int(harvest.digest(self.url.encode())[:8],16)
        b.epoch = 8000-key%8
        with patch.object(sync._SAFE_OPENER,"open",return_value=Reply(self.url,self.body)):
            b.fetch(sync,self.url)
        b.epoch += 1
        with patch.object(sync._SAFE_OPENER,"open",side_effect=OSError()) as call:
            self.assertEqual(b.fetch(sync,self.url)[1],"rotated")
            b.old[harvest.KEY(self.url)]["score"] = .1
            self.assertEqual(b.fetch(sync,self.url)[1],"quarantined")
            call.assert_not_called()
            b.manual.add(self.url)
            self.assertEqual(b.fetch(sync,self.url)[1],"failed")
            call.assert_called_once()
        b.skipped.add(self.url)
        b.unmeasured = set()
        kept,failures = harvest.retain(sync._retain_with_grace,b,[self.url],set(),{self.url},{},{self.url:1},10)
        self.assertEqual((kept,failures),([self.url],{self.url:1}))

    def test_discovery_fanout_and_known_downloads_overlap(self):
        gate = threading.Barrier(5,timeout=5)
        def web(**kw):
            gate.wait()
            return [],[],["example/news"]
        def index(pages,**kw):
            if pages:
                gate.wait()
            return [],[]
        def forge(deferred,**kw):
            gate.wait()
            self.assertEqual(deferred(),["example/news"])
            return [self.url,"new"]
        def fetch(api,url):
            if url==self.url:
                gate.wait()
            return "list","downloaded",.01
        api = SimpleNamespace(_can_connect_v6=lambda results:False,discover_web_sources=web,discover_external_index_pages=index,
            discover_public_forges=forge,discover_github_playlists=forge,
            dedupe_upstream_urls=lambda urls:list(dict.fromkeys(urls)))
        b = harvest.Harvest(self.root,[self.url],[])
        with patch.object(b,"fetch",side_effect=fetch):
            items = list(b.stream(api,SimpleNamespace(discover=True,repo="x/y"),["page"],{},[],[],[]))
        self.assertCountEqual(items,[(self.url,"list"),("new","list")])
        self.assertIsNone(harvest.discovery_end)

    def test_duplicate_content_one_parse_two_attributions(self):
        b = harvest.Harvest(self.root,[],[])
        sources = [self.url,"https://example.net/abc.m3u"]
        entries = [sync.ChannelEntry("News",f"https://public.example.org/{i}.ts","News") for i in range(10)]
        seen, merged, valid = {},{},set()
        with patch.object(sync,"parse_playlist",return_value=entries) as parse, patch.object(sync,"probe_streams_async",return_value=entries[:2]):
            for url in sources:
                harvest.candidate(sync,b,url,self.body,seen)
            self.assertEqual(harvest.merge_candidates(sync,seen,merged,valid),(20,2))
            parse.assert_called_once()
        self.assertEqual(len(merged),10)
        self.assertEqual(next(iter(merged.values())).source_urls,set(sources))

    def test_scores_grade_and_cooldown(self):
        self.assertEqual(harvest.score(100,100,50,1,1,0),1)
        self.assertEqual(harvest.score(100,100,0,0,0,12),.3)
        self.assertEqual([harvest.interval(dict(score=x,runs=3)) for x in (1,.6,.4,.2,.1)],[1,1,2,4,8])
        self.assertEqual([regional.cooldown((1<<n)-1,0) for n in (2,3,5,8)],[1,2,4,8])
        self.assertEqual(regional.cooldown(255,1),1)

    def test_cache_not_reused_for_a_different_mirror(self):
        meta = {"origin":harvest.digest(b"https://different.example"),"etag":'"v0"'}
        with patch.object(sync._SAFE_OPENER,"open",return_value=Reply(self.url,"new")) as call:
            self.assertEqual(sync.fetch_text(self.url,cache_info=(meta,"old",{})),"new")
            self.assertNotIn("If-none-match",call.call_args.args[0].headers)

    def test_purge_and_raw_run_in_parallel(self):
        raw = threading.Event()
        purged = threading.Event()
        def purge(url):
            if not raw.wait(3):
                raise AssertionError("Raw waited on unrelated purge")
            purged.set()
            return b'{"status":"finished","paths":{"ok":{}}}'
        def fetch(url):
            if "raw.githubusercontent.com" in url:
                raw.set()
            if "gcore." in url and "@main" in url:
                self.assertTrue(purged.is_set())
            return b"ok",0
        report = mirror_health.scan({"live.m3u":b"ok"},"a/b","main","a"*40,"release",{},fetch=fetch,purge=purge)
        self.assertEqual(report["preferred"],{"gcore":1})

    def test_artifact_requires_exact_trusted_main_and_freshness(self):
        now = time.time()
        artifact = dict(name="bundle",expired=False,created_at=dt.datetime.now(dt.timezone.utc).isoformat(),
                        workflow_run=dict(id=2,head_branch="main",head_sha="base",repository_id=1,head_repository_id=1))
        def find(t=now+1):
            return release_slot.reusable([artifact],"bundle","base",t,"3")
        self.assertEqual(find(),"2")
        self.assertEqual(find(now+6500),"")
        for key,value in (("head_branch","test"),("head_sha","old"),("head_repository_id",2),("id",3)):
            with patch.dict(artifact["workflow_run"],{key:value}):
                self.assertEqual(find(),"")

    def test_pre_render_never_advances_release_and_late_history_once(self):
        slot = int(dt.datetime.fromisoformat("2026-12-28T01:37:00+00:00").timestamp())
        with contextlib.chdir(self.root):
            Path("previous.json").write_text('{"updated_at":"2026-12-27T19:37:00+00:00"}')
            Path("live.m3u").write_text("#EXTM3U\n")
            perf = dict(seconds=dict(ready=600,collection=90,queue=30,probe=440))
            Path("status.json").write_text(json.dumps(dict(updated_at="2026-12-28T01:15:00+00:00",
                total_scanned=10,healthy_streams=5,published_streams=4,unique_channels=3,performance=perf)))
            def run(mode,t):
                with patch.object(sys,"argv",["release_slot.py",mode,str(slot),"previous.json"]), patch.object(release_slot.time,"time",return_value=t):
                    release_slot.main()
            run("stage",slot-300)
            with self.assertRaises(ValueError):
                run("stamp",slot-1)
            run("stamp",slot+3)
            points = json.loads(Path("docs/dashboard/history.json").read_bytes())
            self.assertEqual(len(points),1)
            self.assertEqual(points[0]["delay"],3)
            self.assertEqual(points[0]["performance"],perf)
            for index in range(4):
                lines = readme_stats.quality({},lambda s:s.split("|")[index],Path("."))
                self.assertIn("600.0","\n".join(lines))

    def test_production_pipeline_entirely_mocked(self):
        # Exercise the job-only paths. Forbid any real network access in this test.
        text = "#EXTM3U\n"+"".join(f"#EXTINF:-1,Demo{i}\nhttps://example.org/{i}.ts\n" for i in range(70))
        (self.root/"upstream.txt").write_text(self.url+"\n")
        (self.root/"epg_upstream.txt").write_text("https://epg.example.org/guide.xml\n")
        xml = '<tv><channel id="demo"><display-name>Demo</display-name></channel><programme start="20261227000000 +0000" stop="20261227010000 +0000" channel="demo"><title>News</title></programme></tv>'
        gate = threading.Barrier(2,timeout=4)
        def probe(entries,*args):
            gate.wait()
            return list(entries),dict(probe_queued=len(entries),probe_deferred=0)
        def guide():
            gate.wait()
            return ""
        def fetch(url,**kw):
            return xml if url.endswith(".xml") else text
        with (contextlib.chdir(self.root),
              patch.dict(os.environ,STREAMTV_STAGE=str(self.root),STREAMTV_JOB="123-1",STREAMTV_SLOT="0"),
              patch.object(sys,"argv",["sync.py","--root","."]),
              patch.object(sync,"_can_connect_v6",return_value=False),
              patch.object(harvest.ip_families,"probe",return_value={4:([],[]),6:([],[])}),
              patch.object(sync,"load_unified_logo_index",return_value={}),
              patch.object(sync,"fetch_text",side_effect=fetch),
              patch.object(v4_engine,"run_probes",side_effect=probe),
              patch.object(v4_engine,"fetch_ysp_official_xmltv",side_effect=guide),
              patch("socket.socket.connect",side_effect=AssertionError("offline only"))):
            self.assertEqual(sync.main(),0)
            result = json.loads(Path("status.json").read_bytes())
            self.assertEqual(result["performance"]["fetch"],{"downloaded":1})
            self.assertEqual(result["published_streams"],70)
            self.assertTrue(Path("playlists/.source-health.json").is_file())
            self.assertEqual(result["epg"]["active_sources"],1)

    def test_shared_candidate_limit_and_threshold(self):
        import asyncio
        entries = [sync.ChannelEntry("News",f"https://public.example.org/{i}.ts","News") for i in range(30)]
        groups = {i:([str(i)],entries) for i in range(9)}
        calls = []
        active = peak = 0
        async def probe(sample,**kwargs):
            nonlocal active,peak
            calls.append((len(sample),id(kwargs["pool"])))
            active += 1
            peak = max(peak,active)
            await asyncio.sleep(0)
            active -= 1
            return sample[:1]
        with patch.object(sync,"probe_streams_async",side_effect=probe):
            self.assertEqual(asyncio.run(harvest.curate(sync,groups)),[None]*9)
        self.assertEqual(peak,4)
        self.assertEqual(len(set(calls)),1)
        self.assertEqual(calls[0][0],12)

    def test_host_spread_keeps_priority_windows_and_order(self):
        items = [sync.ChannelEntry("News",f"https://{h}.example/{i}","News")
                 for h in ("a","b","c","d") for i in range(16)]
        old = items[:]
        v4_engine.spread_hosts(items,32)
        self.assertEqual(items[:4],[old[0],old[16],old[1],old[17]])
        self.assertEqual(items[32:36],[old[32],old[48],old[33],old[49]])

    def test_retries_batched_and_counted_once(self):
        routes = [sync.ChannelEntry("News",f"https://demo.example/{i}","News") for i in range(1024)]
        retries = []
        async def probe(items,timeout,budget,**kw):
            for item in items:
                budget.start()
            if timeout==6:
                retries.append(len(items))
                return items
            v4_engine.failed_probe(items[0],TimeoutError(),budget)
            return items[1:]
        good,stats = v4_engine.run_probes(routes,probe,3,16,time.monotonic()+180)
        self.assertEqual(retries,[2])
        self.assertEqual(len(good),1024)
        self.assertEqual(stats["probe_recovered"],2)
