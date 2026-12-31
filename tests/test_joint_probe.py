"""Offline checks for dual-node scheduling, feedback and verified delivery."""
from collections import Counter
from pathlib import Path
import sys
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import joint_probe as joint
import mirror_health as mh
import regional
import smart
import sync
import v4_engine as engine


class JointTests(unittest.TestCase):
    def test_delayed_pickup_never_extends_deadline(self):
        with patch.object(regional,"receive",side_effect=[None,{"id":"ok"}]) as receive, \
                patch.object(regional,"relay",return_value=1), patch("time.monotonic", return_value=70):
            data, n = regional.receive_domestic("a/b",Path("."),[],65,900,0)
            self.assertEqual((data,n),({"id":"ok"},1))
            self.assertEqual([c.args[-1] for c in receive.call_args_list],[65,900])

    def test_no_download_on_final_attempt(self):
        with patch.object(regional,"receive",return_value=None) as receive, \
                patch.object(regional,"relay",return_value=0), patch("time.monotonic",return_value=70):
            self.assertEqual(regional.receive_domestic("",Path("."),[],65,900,0),(None,0))
            receive.assert_called_once()

    def test_untested_is_not_exclusive(self):
        self.assertEqual(joint.compare({1:1,2:1,3:1},{2:1},{2,3,4}),
                         dict(shared=1,exclusive=1,peer_unchecked=1))

    def test_stale_receipt(self):
        s = dict(regions={"domestic":{"state":"stale","checked_at":"2026-12-31T00:00:00+00:00"}},
                 categories={"domestic":{"streams":300}})
        joint.receipt(s,{"job":"1-1","slot":1798761600},None,{},None)
        self.assertFalse(s["domestic_receipt"]["accepted"])
        self.assertEqual(s["domestic_receipt"]["subscriptions"]["domestic"],300)

    def test_priority_and_index_mapping(self):
        entries = [sync.ChannelEntry(str(i),f"https://a.example/{i}","news") for i in range(6)]
        rows = list(joint.request_order(entries,{entries[4].url},str,
                                        lambda e:"local" if e.name=="3" else "",str))
        self.assertEqual([e.name for e in rows[:2]],["4","3"])
        self.assertEqual(len({e.url for e in rows}),len(entries))
        table = [[e.name,e.url] for e in rows]
        self.assertEqual(regional.measure(table,entries,[entries[4]],lambda e:False)["hits"][0][0],0)
        votes = joint.regional_votes(table,{0:1,1:1},{rows[0].url},
                                     {rows[0].url:1,rows[1].url:2},str)
        self.assertGreater(votes[rows[0].url], votes[rows[1].url])

    def test_transport_feedback(self):
        def tune(**errors):
            return engine.adapt_probe(64,64,3,3,100,5,Counter(errors),500)
        self.assertLess(tune(dns=30)[0],64)
        self.assertGreater(tune(timeout=40)[1],3)
        self.assertEqual(tune(http=88)[:2],(64,3))
        self.assertEqual(engine.adapt_probe(64,32,3,3.4,100,50,Counter(),50)[:2],(40,3))

    def test_accepted_but_lagging_purge_is_bounded(self):
        paths = [str(i) for i in range(30)]
        old = dict(release="2026-01-01T00:00:00+00:00",dynamic_sha=True,
                   purge={p:"accepted" for p in paths},purge_attempts={"0":2},
                   measurements={p:{"fastly":dict(state="mismatch",lag=2,errors=3)} for p in paths})
        self.assertFalse(mh.refresh_backlog(old,paths,1767225600+300))
        self.assertEqual(mh.refresh_backlog(old,paths,1767225600+900),paths[1:13])

    def test_two_wins_and_immediate_failure(self):
        rows = {k:dict(state="ok",matches=2,ms=v) for k,v in
                [("pinned",550),("fastly_sha",120),("raw",130)]}
        report = dict(schema=2,revision="a"*40,dynamic_sha=True,measurements={"x":rows})
        mh.snapshot_preference(report,{})
        self.assertEqual(smart.order(report,"x")[0],"pinned")
        mh.snapshot_preference(report,report["sha_preference"])
        self.assertEqual(smart.order(report,"x")[:2],["fastly_sha","raw"])
        rows["fastly_sha"]["state"]="mismatch"
        self.assertEqual(smart.order(report,"x")[0],"pinned")
        rows["pinned"]["state"]="confirming"
        self.assertEqual(smart.order(report,"x")[0],"raw")
