"""Offline regression tests for evidence reuse and non-prefix dispatch."""
import asyncio
import json
import os
from pathlib import Path
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import regional
import sync
import v4_engine as engine


def route(i, tier=1):
    return sync.ChannelEntry("News", f"https://feed{i}.example/live", "News", _probe_tier=tier)


class ProbePolicyTests(unittest.TestCase):
    def test_weighted_borrowing(self):
        lanes = engine.ProbeLanes([route(i, i//8) for i in range(24)])
        first = [lanes.take(i)._probe_tier for i in range(8)]
        self.assertEqual([first.count(i) for i in range(3)], [4,3,1])
        lanes = engine.ProbeLanes([route(i, 2) for i in range(8)])
        self.assertEqual(len({lanes.take(i).url for i in range(8)}), 8)

    def test_partial_dispatch_is_not_prefix_and_history_is_not_a_pass(self):
        items = [route(0,2), route(1,1), route(2,0)]
        async def reject(entry, pool, timeout, budget):
            budget.deadline = 0
            return entry, False
        with patch.object(sync, "_probe_one_async", reject):
            passed, stats = engine.run_probes(items, sync.probe_streams_async, 3, 16, time.monotonic()+60)
        self.assertEqual(passed, [])
        self.assertEqual([e.url for e in items],[route(2).url])
        self.assertEqual(stats["probe_deferred"],2)
        self.assertEqual(stats["probe_tiers"]["checked"],{"priority":1})

    def test_concurrency_bound(self):
        active = peak = 0
        async def accept(entry, *args):
            nonlocal active, peak
            active += 1
            peak = max(active,peak)
            await asyncio.sleep(0)
            active -= 1
            return entry, True
        items = [route(i,i%3) for i in range(32)]
        result = asyncio.run(engine.scan_lanes(items,None,accept,3,4,None,False))
        self.assertEqual((peak,len(result)),(4,32))

    def ordered(self, phase, alternate=True, gap=False, stale=False, review=False):
        weak, strong = route(1), route(2)
        uid = regional.route_id(weak.url)
        epoch = 80000 + (phase-int(uid,16))%4
        stamp = epoch*21600
        batch = SimpleNamespace(summary={}, gaps={"News"} if gap else set(), hosts={},
                                review_routes={engine.url_stability_id(weak.url)} if review else set())
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, STREAMTV_SLOT=str(stamp)):
            root = Path(folder)
            (root/"playlists").mkdir()
            data = dict(times=[stamp-(i+1)*21600-(800000 if stale else 0) for i in range(6)],
                        routes={uid:[63,4],regional.route_id(strong.url):[63,63]})
            (root/"playlists/.quality-overseas.json").write_text(json.dumps(data))
            entries = [weak,strong] if alternate else [weak]
            result = list(regional.order(root, entries, {}, lambda e:0, str, lambda e:"", batch))
            return {e.url:e._probe_tier for e in result},batch.summary["probe_policy"]

    def test_redundant_rotation_and_recovery(self):
        rows, counts = self.ordered(1)
        self.assertEqual(rows,{route(2).url:0})
        self.assertEqual(counts["redundant_skipped"],1)
        rows, counts = self.ordered(0)
        self.assertEqual(rows[route(1).url],2)
        self.assertEqual(counts["redundant_rechecks"],1)

    def test_protection_and_expiry(self):
        for opts in (dict(alternate=False),dict(gap=True),dict(review=True),dict(stale=True)):
            rows, counts = self.ordered(1,**opts)
            self.assertIn(route(1).url,rows)
            self.assertEqual(counts["redundant_skipped"],0)
