import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import regional as r
import sync


class RegionalTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root/"playlists"
        self.folder.mkdir()
        self.rows = [["News", f"https://tv{i}.example/live.ts", "News", "", ""] for i in range(4)]
        self.base = {"subscription_url":"https://example.org/live.m3u", "categories":{}}
        self.status = self.root/"status.json"
        self.status.write_text(json.dumps(self.base), encoding="utf8")
        self.cn = self.data(0, 1, 2)
        self.os = self.data(1, 0, 3)

    def data(self, *ids):
        return {"time": int(time.time()), "checked": list(range(4)),
                "hits": [[i, 100 + 1700*j, 5000 if i < 2 else 400, 1080 if i < 2 else 0, 25]
                         for j,i in enumerate(ids)]}

    def urls(self, key):
        return [u for u in (self.folder/(key+".m3u")).read_text(encoding="utf8").splitlines()
                if u.startswith("http")]

    def test_hongkong_isolated_and_retained(self):
        r.combine(self.root, {}, self.rows, self.os, hongkong=self.data(2,3))
        old = json.loads(self.status.read_bytes())
        self.assertEqual(self.urls("hongkong_global"), [self.rows[3][1]])
        self.assertEqual(old["regions"]["hongkong"]["cross_passed"], 1)
        self.assertEqual(old["regions"]["domestic"]["state"], "unavailable")
        self.assertNotIn("global", old["categories"])
        self.assertTrue((self.folder/".history-hongkong.json").exists())
        r.combine(self.root, old, self.rows, self.os, self.cn)
        self.assertEqual(json.loads(self.status.read_bytes())["regions"]["hongkong"]["state"], "stale")
        self.assertEqual(self.urls("hongkong_global"), [self.rows[3][1]])

    def test_three_regions(self):
        r.combine(self.root, {}, self.rows, self.os, self.cn, hongkong=self.data(3,0))
        self.assertEqual(set(self.urls("hongkong_global")), {self.rows[i][1] for i in [0,3]})
        self.assertEqual(set(self.urls("global")), {self.rows[i][1] for i in [0,1]})
        for key in r.HK_PACKS:
            self.assertTrue((self.folder/(key+".txt")).is_file())

    def test_hk_disabled(self):
        r.save(self.root/r.REQUEST, {"id":"1-1"})
        with patch.object(r, "relay", return_value=42), patch.object(r, "candidates") as probe:
            self.assertEqual(r.node_once("x/y", 16, None, self.root, "hongkong"), 42)
            probe.assert_not_called()

    def test_rank_and_intersection(self):
        r.combine(self.root, {}, self.rows, self.os, self.cn)
        for key in r.PACKS:
            self.assertTrue((self.folder/(key+".txt")).is_file())
        self.assertEqual(self.urls("domestic")[0], self.rows[0][1])
        self.assertEqual(self.urls("overseas")[0], self.rows[1][1])
        self.assertEqual(set(self.urls("global")), {row[1] for row in self.rows[:2]})
        self.assertEqual(len(self.urls("domestic_hq")), 2)
        self.assertEqual(len(self.urls("overseas_hq")), 2)

    def test_stale(self):
        r.combine(self.root, {}, self.rows, self.os, self.cn)
        old = json.loads(self.status.read_text(encoding="utf8"))
        self.status.write_text(json.dumps(self.base), encoding="utf8")
        before = self.urls("domestic"), self.urls("global")
        r.combine(self.root, old, self.rows, self.os)
        status = json.loads(self.status.read_text(encoding="utf8"))
        self.assertEqual(before, (self.urls("domestic"), self.urls("global")))
        for key in ("global", "domestic"):
            self.assertEqual(status["regions"][key]["state"], "stale")
        self.assertEqual(status["regions"]["overseas"]["state"], "ready")

    def test_first_run_without_home(self):
        r.combine(self.root, {}, self.rows, self.os)
        self.assertFalse((self.folder/"domestic.m3u").exists())
        self.assertEqual(len(self.urls("overseas")), 3)

    def test_out_of_bounds_or_duplicate(self):
        for data in (self.data(-1), self.data(4), self.data(1,1)):
            with self.assertRaises(ValueError):
                r.validate(data, self.rows)

    def test_reject_private(self):
        self.assertEqual([], r.candidates({"items":[["A","http://127.0.0.1/x","TV"],
                                                   ["B","file:///example","TV"]]}))

    def test_bind_job_and_hash(self):
        r.save(self.root/r.REQUEST, {"id":"33-1"})
        digest = hashlib.sha256((self.root/r.REQUEST).read_bytes()).hexdigest()
        with patch.dict(os.environ, STREAMTV_JOB="33-1"), patch.object(r, "relay"):
            for job, stamp, accept in [("32-1", digest, False), ("33-1","wrong",False), ("33-1",digest,True)]:
                r.save(self.root/r.RESPONSE, dict(self.cn, id=job, digest=stamp, sample=dict(decoded=1, attempts=2)))
                result = r.receive("test/relay", self.root, self.rows, time.monotonic()+0.05)
                self.assertEqual(result is not None, accept)

    def test_snapshot_before_filter(self):
        items = [sync.ChannelEntry(*row[:3]) for row in self.rows]
        with patch.dict(os.environ, STREAMTV_STAGE=str(self.root), STREAMTV_JOB="22-1"), patch.object(
                r.engine, "run_probes", return_value=(items[:1], {})):
            r.snapshot(items, None, 3, 16, 0, lambda e: e.url==self.rows[3][1])
        self.assertEqual(len(r.load(self.root/r.REQUEST)["items"]), 3)
        self.assertEqual(len(r.load(self.root/"overseas.gz")["hits"]), 1)
