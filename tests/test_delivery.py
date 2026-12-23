import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import delivery
import readme_stats
import regional


class DeliveryTests(unittest.TestCase):
    def test_nested_and_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            names = ["live.txt","playlists/provinces/anhui.txt","playlists/global_stable.m3u"]
            for name in names+["playlists/.private.txt","playlists/.history.json"]:
                path = root/name
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(b"current")
            self.assertEqual(delivery.files(root),sorted(names))
            seen = []
            def fetch(url):
                if "purge." in url:
                    return b"ok"
                name = url.split("@main/")[1]
                seen.append(name)
                if name == names[0]:
                    raise OSError()
                if name == names[1] and seen.count(name)==1:
                    return b"old"
                return b"current"
            data = delivery.verify(root,"owner/repo","main",delays=(0,0),fetch=fetch)
            self.assertEqual(data["failures"],{"live.txt":"unavailable"})
            self.assertEqual(seen.count(names[1]),2)
            self.assertEqual(seen.count(names[2]),1)

    def test_stale_report_not_reused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root/"docs/dashboard/delivery.json"
            p.parent.mkdir(parents=True)
            p.write_text(json.dumps(dict(release="old",total=2,failures={"live.txt":"mismatch"},
                                         checked_at="2026-12-23T02:37:00+00:00")))
            for i in range(4):
                def show(tag):
                    return " ".join(readme_stats.delivery(root,{"updated_at":tag},lambda s:s.split("|")[i],"https://example.org"))
                self.assertNotIn("1/2",show("new"))
                self.assertIn("1/2",show("old"))
                self.assertIn("https://example.org/live.txt",show("old"))

    def test_wait_for_active_node(self):
        window = regional.return_window
        self.assertEqual(window(900,1,"stale",True,100),900)
        self.assertEqual(window(900,0,"ready",False,100),165)
        self.assertEqual(window(110,0,"stale",True,100),110)
        self.assertEqual(window(900,None,"ready",False,100),900)
