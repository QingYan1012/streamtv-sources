import pathlib
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import sync
import v4_engine as engine


def routes(n):
    return [sync.ChannelEntry("News", f"https://tv{i % 16}.example/{i}", "News") for i in range(n)]


async def accept_all(items, *, budget, **kwargs):
    return [item for item in items if budget.start()]


class BudgetTests(unittest.TestCase):
    def test_timeout_recovery(self):
        items = routes(4)
        calls = []

        async def fetch(pool, url, **kwargs):
            calls.append(url)
            if url.endswith("/0") and calls.count(url) == 1:
                raise TimeoutError()
            if url.endswith("/1"):
                raise TimeoutError("dead host")
            if url.endswith("/2"):
                return 404, {}, b"", url
            return 200, {}, b"sample", url

        with patch.object(sync.AsyncHttpPool, "fetch", fetch), patch.object(
                sync, "_inspect_media_chunk", return_value=(True, False, 0, 0, 0, "")):
            passed, stats = engine.run_probes(items, sync.probe_streams_async, 2, 16, time.monotonic() + 60)
        self.assertEqual(len(calls), 5)
        self.assertEqual(len(passed), 2)
        self.assertEqual(stats["probe_retries"], 1)
        self.assertEqual(stats["probe_recovered"], 1)
        self.assertEqual(stats["probe_pass_pct"], 50)

    def test_expired(self):
        items = routes(10)
        ok, stats = engine.run_probes(items, accept_all, 2, 16, time.monotonic())
        self.assertEqual((ok, items, stats["probe_deferred"]), ([], [], 10))
        self.assertTrue(engine.abnormal_result(100, {}, stats))

    def test_circuit_breaker(self):
        stats = {"probe_queued": 120000, "probe_deferred": 42000}
        previous = {"published_streams": 25000}
        self.assertFalse(engine.abnormal_result(24000, previous, stats))
        self.assertTrue(engine.abnormal_result(9000, previous, stats))
        stats["probe_deferred"] += 1
        self.assertTrue(engine.abnormal_result(24000, previous, stats))

    def test_limit(self):
        self.assertEqual(sync.MAX_PROBE_QUEUE, 120000)
        budget = engine.ProbeBudget(time.monotonic() + 5, 2)
        for entry in routes(5):
            engine.failed_probe(entry, TimeoutError(), budget)
        self.assertEqual(len(budget.timeouts), 2)

    def test_partial(self):
        async def stop_after_two(items, *, budget, **kwargs):
            budget.start()
            budget.start()
            return items[:1]

        items = routes(5)
        ok, stats = engine.run_probes(items, stop_after_two, 2, 16, time.monotonic() + 60)
        self.assertEqual((len(items), len(ok), stats["probe_deferred"]), (2, 1, 3))
        self.assertEqual(stats["probe_pass_pct"], 50)

    def test_history(self):
        with tempfile.TemporaryDirectory() as path:
            result = engine.update_and_save_stability(pathlib.Path(path), {"a": [15, 10], "b": [15, 20]},
                                                      {}, checked={"b"})
        self.assertEqual(result, {"a": [15, 10], "b": [30, 20]})

    def test_priority(self):
        items = routes(3)
        items[2].group = "地方频道"
        ordered = list(engine.probe_order(items, {}, lambda e: 0, sync.normalize_name, sync.classify_cn_bucket))
        self.assertIs(ordered[0], items[2])

    def test_processes(self):
        items = routes(1024)
        ok, stats = engine.run_probes(items, accept_all, 2, 32, time.monotonic() + 60)
        self.assertEqual(len(set(e.url for e in ok)), 1024)
        self.assertEqual(stats["probe_pass_pct"], 100)
