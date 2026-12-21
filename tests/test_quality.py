import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import regional as r
import readme_stats as cards


class QualityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "playlists").mkdir()
        self.rows = [["News", "https://tv.example/news.ts", "News", "", ""]]
        self.data = dict(checked=[0], hits=[[0,100,5000,1080,25]], time=10000000)

    def test_rolling_windows(self):
        for n in range(3):
            self.data["time"] += 3600
            good, stats = r.track(self.root, "domestic", self.rows, self.data, {0})
            self.assertEqual(bool(good),n == 2)
        self.data["time"] += 8*86400
        good, stats = r.track(self.root, "domestic", self.rows, self.data, {0})
        self.assertFalse(good)
        self.assertEqual(stats["7"]["checked"], 1)
        self.assertEqual(stats["30"]["checked"], 4)
        self.data["time"] += 31*86400
        for _ in range(2):
            _, stats = r.track(self.root, "domestic", self.rows, self.data, {0})
            self.assertEqual(stats["30"]["checked"], 1)

    def test_quarantine_skips_unmeasured_slots(self):
        self.assertTrue(r.quarantined(0b110101, 0b100000))
        self.assertFalse(r.quarantined(0b110101, 0b100))
        self.assertFalse(r.quarantined(0b101, 0))

    def test_stable_packs_and_stale(self):
        path = self.root/"status.json"
        old = {}
        for n in range(4):
            self.data["time"] += 3600
            path.write_text(json.dumps(dict(subscription_url="https://tv.example/live.m3u",categories={})))
            r.combine(self.root,old,self.rows,self.data,self.data if n<3 else None)
            old = json.loads(path.read_bytes())
            for key in r.STABLE:
                self.assertEqual(old["categories"][key]["streams"], int(n>=2))
                self.assertEqual(self.rows[0][1] in (self.root/"playlists"/(key+".m3u")).read_text(encoding="utf8"),n>=2)
        self.assertEqual(old["regions"]["global"]["state"],"stale")
        self.assertEqual(old["domestic_alert"],"no_result")

    def test_slot_budget(self):
        with patch.dict(os.environ, STREAMTV_SLOT="1500"), patch.object(r.time,"time",return_value=1000), patch.object(r.time,"monotonic",return_value=5):
            self.assertEqual(r.deadline(2340,110),395)
            self.assertEqual(r.deadline(60,110),65)
            self.assertEqual(r.deadline(60,510),5)

    def test_readme_retest_and_retention(self):
        data = dict(published_streams=15,changes=dict(added=6,removed=1), retest=dict(checked=10,passed=7))
        for i in range(4):
            out = " ".join(cards.quality(data,lambda x:x.split("|")[i]))
            for value in ("70.0%","90.00%","⚠"):
                self.assertIn(value,out)
