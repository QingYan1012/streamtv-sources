import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import mirror_health as mh
import smart
import readme_stats


class SmartTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = root = Path(tmp.name)
        self.path = "playlists/overseas.m3u"
        self.txt = "playlists/overseas.txt"
        self.meta = dict(updated_at="2026-12-23T00:00:00Z",categories={"overseas":{"streams":1}})
        self.report = dict(total=2, release=self.meta["updated_at"],checked_at=self.meta["updated_at"],
                           failures={self.path:"mismatch"},alternatives={self.path:dict(raw=True,fastly=True)})
        (root/"playlists").mkdir()
        (root/"docs/dashboard").mkdir(parents=True)
        (root/"status.json").write_text(json.dumps(self.meta))
        (root/"docs/dashboard/delivery.json").write_text(json.dumps(self.report))
        base = smart.bases()["gcore"]
        header = f'#EXTM3U x-tvg-url="{base}/epg.xml.gz"\n#EXT-X-SUB-URL="{base}/{self.path}"\n'
        (root/self.path).write_bytes((header+"#EXTINF:-1,Test\nhttps://tv.example/live\n").encode())
        (root/self.txt).write_bytes(b"Test,https://tv.example/live")

    def test_per_file(self):
        self.assertEqual(smart.order(self.report,self.path),["raw","fastly","smart"])
        self.assertEqual(smart.order(self.report,self.txt)[0],"gcore")
        self.report["alternatives"][self.path]["raw"]=False
        self.assertEqual(smart.order(self.report,self.path),["fastly","smart"])
        self.report["alternatives"][self.path]["fastly"]=False
        self.assertEqual(smart.order(self.report,self.path),["smart"])
        self.assertEqual(smart.current(self.root,dict(updated_at="next")),{})
        self.assertEqual(smart.order({},self.path)[0],"raw")

    def test_recovery(self):
        args=({self.path:b"ok"},smart.REPO,"main","f"*40,"now")
        good=lambda url:(b"ok",1)
        data=mh.scan(*args,self.report,fetch=good)
        self.assertEqual(smart.order(data,self.path),["raw","fastly","cdn","pinned","fastly_sha","smart"])
        self.assertTrue(smart.bases(revision=data["revision"])["pinned"].endswith("@"+"f"*40))
        data=mh.scan(*args,data,fetch=good,retry=True)
        self.assertEqual(smart.order(data,self.path)[0],"gcore")
        self.assertFalse(data["failures"])
        data["measurements"][self.path]["gcore"]["state"]="mismatch"
        data["measurements"][self.path]["raw"]["state"]="unavailable"
        data["measurements"][self.path]["fastly"]["state"]="pending"
        self.assertEqual(smart.order(data,self.path),["cdn","pinned","fastly_sha","smart"])

    def test_fixed(self):
        site = self.root/"output"
        manifest = smart.build(self.root,site)
        fixed = site/"smart"
        self.assertEqual((fixed/self.txt).read_bytes(),(self.root/self.txt).read_bytes())
        data = (fixed/self.path).read_text()
        self.assertIn("/smart/epg.xml.gz",data)
        self.assertIn("/smart/"+self.path,data)
        self.assertTrue(data.endswith("https://tv.example/live\n"))
        self.assertEqual(manifest["files"][self.path]["order"][0],"raw")
        self.assertNotEqual(manifest["files"][self.path]["sha256"],manifest["files"][self.path]["smart"])

    def test_all_languages(self):
        for i in range(4):
            result = readme_stats.render(self.root,self.meta,i)
            for mirror,path in [("raw",self.path),("fastly",self.path),("smart",self.path),("gcore",self.txt)]:
                self.assertIn(smart.bases()[mirror]+"/"+path,result)
            self.assertNotIn(smart.bases()["gcore"]+"/"+self.path,result)
