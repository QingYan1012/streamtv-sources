"""Offline regressions for repository attribution and observation retries."""
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import harvest
import source_watch as sw
import source_tables
import sync


class WatchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.urls = [sw.catalog.BASE+"hebei/"+k+".txt" for k in ("mobile","telecom","unicom","broadent")]
        self.u = self.urls[0]
        self.watch = sw.Watch(self.root, 100, self.urls)

    def test_templates_and_protocols(self):
        w = self.watch
        for u, body, reason in zip(self.urls, ("CCTV1,", "News,rtsp://example.org/live", "<html>"),
                                   ("empty","rtsp","format")):
            self.assertFalse(w.inspect(u, body))
            self.assertEqual(w.rows[u]["reason"], reason)
        self.assertEqual(w.rows[self.u]["due"],128)
        self.assertTrue(w.inspect(self.urls[-1], "News,https://example.org/test"))

    def test_failure_recovery_across_releases(self):
        epoch = 100
        for delay in (1,1,4,4,4,4,28):
            w = sw.Watch(self.root, epoch, self.urls)
            self.assertTrue(w.available(self.u))
            w.inspect(self.u, "News,https://example.org/test")
            w.record(self.u, 0, 12)
            w.record(self.u, 0, 12)
            w.record(self.u, 0, 0)
            self.assertFalse(w.available(self.u))
            self.assertEqual(w.rows[self.u]["due"],epoch+delay)
            w.save()
            epoch += delay
        w = sw.Watch(self.root, epoch, self.urls)
        w.record(self.u, 8, 12)
        self.assertEqual(w.rows[self.u]["zeros"],0)
        self.assertTrue(w.available(self.u))
        self.assertNotIn("example.org",w.path.read_text())

    def test_inventory_missing_changed_restored_and_outage(self):
        w = self.watch
        inventory = {u:"old" for u in self.urls[1:]}
        plan = lambda tree: w.plan(self.urls,tree,2,set(),set())
        self.assertNotIn(self.u,plan(inventory))
        self.assertNotIn(self.u,plan(None))
        inventory[self.u] = "first"
        self.assertIn(self.u,plan(inventory))
        w.hold(self.u,"empty",28)
        self.assertNotIn(self.u,plan(inventory))
        inventory[self.u] = "second"
        self.assertIn(self.u,plan(inventory))
        api = SimpleNamespace(fetch_text=lambda *a,**k: json.dumps({"truncated":True,"tree":[]}))
        self.assertIsNone(sw.tree(api))

    def test_capacity_and_qualification(self):
        for u in self.urls[:3]:
            self.watch.rows[u]["due"]=99
        self.assertEqual(self.watch.plan(self.urls,None,2,{self.urls[2]},set()),self.urls[2:])
        batch = harvest.Harvest(self.root, [], [])
        self.assertFalse(batch.qualify(self.u, 9, 12))
        batch.trials = batch.results.copy()
        batch.epoch += 1
        self.assertTrue(batch.qualify(self.u, 9, 12))

    def test_shared_file_ownership_and_ranking(self):
        batch = harvest.Harvest(self.root, [], [])
        batch.watch = self.urls
        entries = []
        for i in range(25):
            e = sync.ChannelEntry("News"+str(i),"https://example.org/"+str(i),"News")
            e.source_urls = [f"https://raw.githubusercontent.com/a/b{i}/main/index.txt"]
            entries.append(e)
        entries[0].source_urls = self.urls[:2]
        entries[1].source_urls.append(self.u)
        batch.contributions(sync,entries,{})
        r = batch.summary["source_report"]
        name = sw.repository(self.u)
        for rank in r["rank"].values():
            self.assertEqual(len(rank),20)
        self.assertEqual(r["stats"][name]["exclusive"],1)
        self.assertEqual(r["stats"][name]["published"],2)
        self.assertEqual(batch.summary["7d"][0]["new"],2)
        self.assertNotIn("example.org",str(r))

    def test_legacy_does_not_sum_overlapping_files(self):
        gain = {"sources":{u:{"published":1} for u in self.urls}}
        report = source_tables.legacy(gain)
        self.assertEqual(len(report["observed"]),1)
        self.assertFalse(report["rank"]["published"])
