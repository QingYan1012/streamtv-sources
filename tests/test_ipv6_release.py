import asyncio
import datetime as dt
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import channel_guard
import harvest
import ip_families as fam
import mirror_health as mh
import smart
import sync
import v6_policy as policy


def entry(i=1):
    return sync.ChannelEntry("CCTV1",f"http://[2409:8087:2001::{i}]:6610/a","央视频道")


class IPv6Release(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root=Path(folder.name)
        self.batch=harvest.Harvest(self.root,[],[])
        self.batch.v6_online=False
        self.batch.v6_diagnostics=["timeout","timeout"]
        self.addCleanup(channel_guard.load,self.root/"empty")

    def test_real_candidate_unlocks(self):
        with patch.object(policy,"parallel",return_value=["ok"]) as probe:
            self.assertTrue(fam.initial(self.batch,sync,[entry(),entry()]))
            self.assertEqual(probe.call_args.args[0],[("2409:8087:2001::1",6610)])
            self.assertEqual(len(self.batch.family_inputs[6]),1)

    def test_independent_hook(self):
        async def test(api,entries,version,until,stats):
            return entries,entries
        self.batch.v6_adapter=test
        with patch.object(policy,"parallel",return_value=["no_route"]):
            fam.initial(self.batch,sync,[entry()])
        result=asyncio.run(fam.run(sync,self.batch,time.monotonic()+5))
        self.assertEqual(len(result[6][1]),1)
        self.assertTrue(self.batch.v6_online)

    def test_stale_expiry_and_filter(self):
        e=entry()
        key="cn_ipv6_best"
        (self.root/"playlists").mkdir(exist_ok=True)
        (self.root/"playlists"/(key+".m3u")).write_text(sync.render_m3u([e],"https://example.org/list"),encoding="utf8")
        verified="2026-12-28T00:00:00+00:00"
        old=dict(categories={key:dict(streams=1,state="stale",verified_at=verified)})
        (self.root/"status.json").write_text(json.dumps(old))
        def keep(age):
            lists={key:[]}
            with patch.dict(os.environ,STREAMTV_SLOT=str(int(dt.datetime.fromisoformat(verified).timestamp())+age)):
                record=policy.retain(sync,self.root,lists,dict(state="unsupported"),lambda x: not sync.is_ad_entry(x))
            return record[key],lists[key]
        row,entries=keep(86399)
        self.assertEqual(row["verified_at"],verified)
        self.assertEqual(row["state"],"stale")
        self.assertEqual(len(entries),1)
        self.assertEqual(keep(86400)[0]["state"],"expired")
        channel_guard.observe("扫码进群",e.url)
        self.assertFalse(keep(60)[1])

    def test_aaaa_retry(self):
        async def fake(entries,*,budget,**kw):
            self.assertTrue(budget.start())
            if budget.retry_limit:
                budget.timeouts.append(entries[0].url)
                return []
            return entries
        diagnostics={}
        with patch.object(sync,"probe_streams_async",fake):
            tested,good=asyncio.run(fam.check(sync,[entry()],6,time.monotonic()+20,diagnostics))
        self.assertEqual(len(tested),len(good))
        self.assertEqual(diagnostics["recovered"],1)


class Snapshots(unittest.TestCase):
    def test_prefer_failover_recover(self):
        name="live.m3u"
        start=dt.datetime.now(dt.timezone.utc)-dt.timedelta(minutes=16)
        def scan(previous,bad=False):
            def fetch(url):
                return (b"stale" if bad and "@main" not in url and "jsdelivr" in url else b"new"),0
            r=mh.scan({name:b"new"},smart.REPO,"main","f"*40,start.isoformat(),previous,
                      retry=bool(previous),fetch=fetch,dynamic_sha=True)
            mh.rank(r,[])
            mh.checkpoint(r,previous,bool(previous),"test")
            return r
        first=scan({})
        self.assertEqual(first["routes"][name][0],"raw")
        verified=scan(first)
        self.assertEqual(verified["routes"][name][:2],["pinned","raw"])
        self.assertEqual(verified["checkpoints"][-1]["merged"],[5])
        self.assertEqual(verified["checkpoints"][-1]["minute"],15)
        failure=scan(verified,True)
        self.assertEqual(failure["routes"][name][0],"raw")
        self.assertEqual(failure["checkpoints"][-1]["switches"],{"pinned->raw":1})
        waiting=scan(failure)
        self.assertEqual(waiting["routes"][name][0],"raw")
        self.assertEqual(scan(waiting)["routes"][name][0],"pinned")
