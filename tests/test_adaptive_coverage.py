"""Offline policy and cross-round coverage checks."""
import json
from pathlib import Path
import sys
import tempfile
import time
import unittest
from collections import Counter
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import probe_tuning as tune
import joint_probe
import mirror_health
import relay_transport
import source_insights
import source_watch
import sync
import v4_engine


async def accept(items, *, budget, **kwargs):
    return [item for item in items if budget.start()]


class AdaptiveTests(unittest.TestCase):
    def test_deadline(self):
        self.assertEqual(tune.scan_seconds(dict(time=0,return_by=2500,slot=4000),50),2100)
        self.assertEqual(tune.scan_seconds(dict(time=0,return_by=2200,slot=4000),50),1945)
        self.assertLess(tune.scan_seconds(dict(time=0,return_by=2200,slot=190),50),0)

    def test_speed(self):
        self.assertEqual(tune.next_width(16,12,"clear",Counter(),200,150),13)
        self.assertEqual(tune.next_width(16,16,"clear",Counter(),200,150),16)
        self.assertEqual(tune.next_width(16,8,"network",Counter(network=100),200,50),8)

    def test_multiprocess_limits(self):
        entries = [sync.ChannelEntry("a",f"https://e{i%32}.example/{i}","news") for i in range(5000)]
        with patch("os.cpu_count",return_value=4):
            ok,s=v4_engine.run_probes(entries,accept,3,64,time.monotonic()+120,mainland=True)
        self.assertEqual(len(ok),5000)
        self.assertEqual(s["probe_tuning"]["initial"],48)
        self.assertTrue(all(w[1]>w[0] for w in s["probe_tuning"]["workers_by_partition"]))

    def test_host(self):
        h=tune.Hosts()
        for _ in range(6):
            h.observe("slow",0,False,3)
            h.observe("fast",125,True,.2)
        self.assertEqual(h.timeout("slow",4,0),4)
        self.assertLess(h.timeout("slow",4,2),4)
        self.assertLess(h.timeout("fast",4,1),4)
        self.assertEqual(h.timeout("new",4,1),4)

    def test_unseen(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"playlists").mkdir()
            for name,rows in [("domestic",{"a":[1,0]}),("overseas",{"a":[1,1],"b":[1,1],"c":[1,0]})]:
                (root/f"playlists/.quality-{name}.json").write_text(json.dumps(dict(times=[100],routes=rows)))
            self.assertEqual(tune.uncovered(root,110),{"b"})
            self.assertFalse(tune.uncovered(root,1000000))

    def test_strata_and_public_data(self):
        rows = ["A"]*300 + ["B"]*30
        chosen = tune.stratified(rows,[[i] for i in range(330)],str)
        self.assertEqual(len(set(h[0] for h in chosen)),100)
        self.assertEqual(sum(rows[h[0]]=="B" for h in chosen),30)
        self.assertEqual(tune.public_tuning(dict(token="x",initial=48,feedback={"network":"x"})),
                         {"initial":48,"feedback":{}})

    def test_external_owners_and_recovery(self):
        u = "https://iptv-org.github.io/iptv/index.m3u"
        v = "https://raw.githubusercontent.com/iptv-org/iptv/main/a.m3u"
        own = "https://raw.githubusercontent.com/QingYan1012/streamtv-sources/main/live.m3u"
        e = sync.ChannelEntry("News","https://example.org/a","News",source_urls={u,v,own})
        b=SimpleNamespace(revisit={u:"zero"},metrics={u:("downloaded",.1)},
                          watchdog=SimpleNamespace(rows={}),summary={"sources":{}})
        report=source_watch.report(b,[e],lambda rows:dict(published=len(rows),new_channels=1))
        self.assertEqual(report["rank"]["published"],["iptv-org/iptv"])
        self.assertEqual(report["retained_routes"],1)
        self.assertEqual(report["recovery"]["routes"],1)

    def test_return_from_failed_fallback(self):
        import subprocess
        with patch.dict(relay_transport.PATHS,{},clear=True), patch.dict(relay_transport.ERRORS,{},clear=True), \
                patch.dict(relay_transport.os.environ,{"HTTPS_PROXY":"test","REGION_TOKEN":"dummy"},clear=True), \
                patch("time.sleep"), patch("subprocess.check_output",side_effect=[
                    subprocess.TimeoutExpired("gh",22),subprocess.CalledProcessError(1,"gh"),b"ok"]) as call:
            self.assertEqual(relay_transport.run("download",[],time.monotonic()+65),b"ok")
            self.assertEqual(["HTTPS_PROXY" in c.kwargs["env"] for c in call.call_args_list],[True,False,True])

    def test_path_expiry(self):
        with patch.dict(relay_transport.PATHS,{},clear=True):
            relay_transport.remember("download",True,True)
            self.assertTrue(relay_transport.prefer_direct("download"))
            self.assertFalse(relay_transport.prefer_direct("upload"))
            with patch("time.monotonic",return_value=time.monotonic()+1000):
                self.assertFalse(relay_transport.prefer_direct("download"))

    def test_redundant_purge(self):
        data=dict(dynamic_sha=True,release="2026-01-01T00:00:00+00:00",core_files=["x"])
        rows=dict(pinned=dict(state="ok",matches=2),fastly_sha=dict(state="ok",matches=2),
                  gcore=dict(state="mismatch",lag=2,errors=3))
        data["measurements"]={"x":rows,"y":rows}
        self.assertEqual(mirror_health.refresh_backlog(data,["x","y"],1767225600+950),[])
        self.assertEqual(mirror_health.refresh_backlog(data,["x","y"],1767225600+1900),["x"])
