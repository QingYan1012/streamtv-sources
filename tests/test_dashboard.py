import json
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import dashboard
import readme_stats


class DashboardTests(unittest.TestCase):
    def test_published_history(self):
        status = {"updated_at": "2026-12-20T10:20:00+00:00", "total_scanned": 10, "healthy_streams": 4}
        old = [{"time": "2026-11-20T15:50:00+00:00", "healthy": 1, "scanned": 3},
               {"time": "2026-11-20T16:01:00+00:00", "healthy": 2, "scanned": 3}]
        points = dashboard.history(old, status)
        self.assertEqual(len(points), 2)
        self.assertEqual(points, dashboard.history(points, status))
        self.assertEqual(points[0], old[1])
        self.assertNotIn(" pp", dashboard.trends(points, dashboard.dt(status["updated_at"]), 0).split("30 天")[0])

    def test_svg_and_refresh(self):
        status = json.loads((ROOT / "status.json").read_text(encoding="utf8"))
        status["regions"] = {"domestic": {"state":"stale", "passed":3, "checked":4, "checked_at":status["updated_at"]}}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "docs/dashboard"
            dashboard.build(Path(tmp), status)
            dashboard.build(Path(tmp), status)
            self.assertEqual(len(json.loads((folder/"history.json").read_text())), 1)
            for lang in dashboard.LANGS:
                for kind in ("nodes", "overview", "trends"):
                    svg = folder / f"{kind}-{lang}.svg"
                    self.assertTrue(ElementTree.parse(svg).getroot().tag.endswith("svg"))
                self.assertIn("75.00%", (folder / f"nodes-{lang}.svg").read_text(encoding="utf8"))
            ElementTree.parse(ROOT/"docs/dashboard/banner.svg")

    def test_region_directory(self):
        slugs = [name for _, region in readme_stats.AREAS for name in region.split()]
        self.assertEqual(len(slugs), 31)
        self.assertEqual(len(set(slugs)), 31)
        self.assertEqual(set(slugs), {f.stem for f in (ROOT/"playlists/provinces").glob("*.m3u")})
