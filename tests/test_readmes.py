import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import readme_stats
import sync


class ReadmeTests(unittest.TestCase):
    def test_regional_states(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "playlists"
            folder.mkdir()
            for name in readme_stats.LANGS:
                (root / name).write_text("A\n<!-- STATS_START -->\n<!-- STATS_END -->\nB", encoding="utf8")
            (folder / "domestic.m3u").touch()
            status = {
                "categories": {"domestic": {"streams": 8}},
                "regions": {"domestic": {"state": "stale", "checked": 11, "passed": 8,
                                         "checked_at": "2026-12-20T23:00:00+00:00",
                                         "sample": {"attempts": 6, "decoded": 0}}},
            }
            sync._update_readmes(root, status)
            for name in readme_stats.LANGS:
                self.assertNotIn("domestic.m3u", (root / name).read_text(encoding="utf8"))
            (folder / "domestic.txt").touch()
            sync._update_readmes(root, status)
            before = [(root / name).read_text(encoding="utf8") for name in readme_stats.LANGS]
            sync._update_readmes(root, status)
            for name, text in zip(readme_stats.LANGS, before):
                self.assertEqual(text, (root / name).read_text(encoding="utf8"))
                self.assertTrue(text.startswith("A\n") and text.endswith("\nB"))
                for token in ("🟡", "72.73%", "2026-12-21 07:00", "0 / 6", "domestic.m3u", "domestic.txt"):
                    self.assertIn(token, text)
                self.assertNotIn("overseas.m3u", text)
            status["regions"]["domestic"].update(state="ready", sample={"attempts": 0, "decoded": 0})
            updated = readme_stats.render(root, status, 0)
            self.assertIn("🟢", updated)
            self.assertNotIn("0 / 0", updated)

    def test_document_links_and_markers(self):
        status = json.loads((ROOT / "status.json").read_text(encoding="utf8"))
        for index, name in enumerate(readme_stats.LANGS):
            text = (ROOT / name).read_text(encoding="utf8")
            self.assertEqual(text.count("<!-- STATS_START -->"), 1)
            self.assertEqual(text.count("<!-- STATS_END -->"), 1)
            self.assertEqual(text.count("<details>"), text.count("</details>"))
            self.assertEqual(text.count("```") % 2, 0)
            self.assertIn("21:37", text)
            self.assertIn("chuxinbengui@gmail.com", text)
            for anchor in re.findall(r"\]\(#([a-z]+)\)", text):
                self.assertIn(f'name="{anchor}"', text)
            block = readme_stats.render(ROOT, status, index)
            for match in re.findall(r"\]\(([^)]+)\)", block):
                for prefix in (readme_stats.CDN, readme_stats.FAST, readme_stats.RAW):
                    if match.startswith(prefix + "/"):
                        self.assertTrue((ROOT / match[len(prefix) + 1:]).is_file(), match)
