import datetime as dt
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import release_slot as slot


class ReleaseTests(unittest.TestCase):
    def test_beijing_schedule(self):
        tz = dt.timezone(dt.timedelta(hours=8))
        for hour in (3, 9, 15, 21):
            t = int(dt.datetime(2026, 12, 21, hour, 37, tzinfo=tz).timestamp())
            self.assertEqual(slot.target(t - 6301), t - 21600)
            self.assertEqual(slot.target(t - 6300), t)
            self.assertEqual(slot.target(t), t)
            self.assertEqual(slot.target(t + 9000), t)

    def test_late_and_duplicate(self):
        old = {"updated_at": "2026-12-20T19:39:00+00:00"}
        t = int(dt.datetime.fromisoformat("2026-12-21T01:37:00+00:00").timestamp())
        self.assertEqual(slot.due(t - 6300, old), t)
        with self.assertRaises(ValueError):
            slot.publish_time(t, t - 1, old)
        with self.assertRaises(ValueError):
            slot.publish_time(t, t + 15300, old)
        self.assertEqual(slot.publish_time(t, t, old), "2026-12-21T01:37:00+00:00")
        published = {"updated_at": slot.publish_time(t, t + 600, old)}
        self.assertIsNone(slot.due(t + 900, published))
        with self.assertRaises(ValueError):
            slot.publish_time(t, t + 1800, published)

    def test_separate_jobs_and_lease(self):
        wf = (Path(__file__).resolve().parents[1] / ".github/workflows/sync-sources.yml").read_text(encoding="utf8")
        prep, publish = wf.split("\n  publish:\n")
        self.assertIn("timeout-minutes: 45", prep)
        self.assertIn("actions/upload-artifact", prep)
        self.assertNotIn("git push", prep)
        self.assertIn("needs: prepare", publish)
        self.assertIn("actions/download-artifact", publish)
        self.assertLess(publish.index("release_slot.py wait"), publish.index("git push"))
        self.assertIn('--force-with-lease="refs/heads/$GITHUB_REF_NAME:$BASE"', publish)
