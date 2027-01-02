import json
from pathlib import Path
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import channel_guard
import domestic_guard as guard
import probe_tuning
import quality_probe
import regional
import sync
import v4_engine as engine


class DomesticGuardTests(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root=Path(folder.name)
        (self.root/"playlists").mkdir()
        channel_guard.load(self.root)
        self.entries=[sync.ChannelEntry(f"Station {i}",f"https://tv{i}.example.org/news","news") for i in range(6)]
        self.request={"items":[[e.name,e.url,e.group] for e in self.entries],
                      "recovery":{"indices":{"domestic":[0,1,2],"domestic_stable":[0]},
                                  "before":{"domestic":3,"domestic_stable":1}}}

    def test_boundary(self):
        self.assertEqual(guard.shrinking({"domestic":100},{"domestic":81}),[])
        self.assertEqual(guard.shrinking({"domestic":100},{"domestic":80}),["domestic"])
        self.assertEqual(guard.shrinking({},{}),[])

    def test_restore_only_fresh_success(self):
        items=list(self.entries)
        def first(entries,*a,**kw):
            del entries[2:]
            return [entries[1]],{"probe_failures":{},"probe_tuning":{}}
        async def second(queue,*,budget,**kw):
            budget.dispatched.extend(e.url for e in queue)
            return [self.entries[2]]
        with patch.object(engine,"run_probes",side_effect=first),patch.object(sync,"probe_streams_async",second):
            ok,stats=guard.run(self.request,items,600,64,sync)
        self.assertEqual({e.url for e in ok},{self.entries[i].url for i in (1,2)})
        self.assertEqual(len(items),6)
        self.assertEqual(stats["probe_tuning"]["rescue"]["recovered"],1)
        result=regional.measure(self.request["items"],items,ok,sync.is_adult_entry)
        self.assertEqual(set(regional.validate(result,self.request["items"])),{1,2})

    def test_no_shrink_continues_remaining_candidates(self):
        trigger,rescue,regular=guard.plan(self.request,self.entries,self.entries[:3],self.entries[:3],sync)
        self.assertFalse(trigger or rescue)
        self.assertEqual(regular,self.entries[3:])

    def test_missing_history_filtered_and_deferred_indices_kept(self):
        path=self.root/"playlists/domestic.m3u"
        path.write_text("#EXTM3U\n#EXTINF:-1,News\nhttps://a.example.org/stream\n"
                        "#EXTINF:-1,购物\nhttps://b.example.org/shop\n"
                        "#EXTINF:-1,Private\nhttp://127.0.0.1/live\n",encoding="utf8")
        rows=[x+["",""] for x in self.request["items"]]
        policy={"scheduled":4}
        data=guard.prior_candidates(self.root,rows,policy,sync)
        self.assertEqual(data["before"]["domestic"],1)
        self.assertEqual(policy["scheduled"],5)
        self.assertEqual(rows[-1][1],self.entries[-1].url)
        self.assertEqual(rows[data["indices"]["domestic"][0]][1],"https://a.example.org/stream")

    def test_transport_classification_and_host_thinning(self):
        b=engine.ProbeBudget(time.monotonic()+10)
        b.mainland=True
        for _ in range(12):
            engine.failed_probe(self.entries[0],ConnectionRefusedError(111,"refused"),b)
        self.assertEqual(b.network_detail["refused"],12)
        self.assertEqual(b.losses["tv0.example.org"],12)
        self.assertFalse(probe_tuning.defer_host(30,0,"test"))
        flags={probe_tuning.defer_host(12,1,str(i)) for i in range(100)}
        self.assertEqual(flags,{False,True})
        engine.failed_probe(self.entries[1],OSError("dead host"),b)
        self.assertIn(self.entries[1].url,b.unreached)

    def test_private_result_sanitized(self):
        data=probe_tuning.public_tuning({"rescue":{"checked":10,"recovered":-1,"hidden":"secret"}})
        self.assertEqual(data["rescue"],{"checked":10})

    def test_new_recheck_only_drops_attempted_failures(self):
        async def verify(items,*,budget,**kwargs):
            budget.dispatched.extend(e.url for e in items[:2])
            return items[:1]
        batch=SimpleNamespace(hosts={"old":{"host"}},summary={})
        with patch.dict("os.environ",STREAMTV_STAGE="test"),patch.object(sync,"probe_streams_async",verify):
            result=quality_probe.recheck_new(sync,batch,self.entries,time.monotonic()+90)
        self.assertEqual(len(result),5)
        self.assertEqual(batch.summary["new_recheck"]["withheld"],1)

    def test_trend_only_once_per_job(self):
        old={"categories":{"domestic":{"streams":100}}}
        current={"domestic_receipt":{"job":"1-1","accepted":True},"categories":{"domestic":{"streams":70}}}
        for _ in range(2):
            guard.audit(self.root,current,old)
        self.assertEqual(current["domestic_guard"]["below"],["domestic"])
        self.assertEqual(len(json.loads((self.root/"playlists/.domestic-trend.json").read_bytes())),1)
