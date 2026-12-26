import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import delivery
import mirror_health as mh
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
                name = url.rsplit("/",1)[-1]
                if url.startswith("https://gcore.") and "@main/" in url:
                    seen.append(name)
                    if name == "live.txt":
                        raise OSError()
                    if name == "anhui.txt" and seen.count(name)==1:
                        return b"old",30
                return b"current",5
            contents = {n:b"current" for n in names}
            args = contents,"owner/repo","main","a"*40,"2026-12-25T00:00:00Z"
            data = mh.scan(*args,{},fetch=fetch)
            self.assertEqual(data["failures"],{names[0]:"unavailable",names[1]:"mismatch"})
            data = mh.scan(*args,data,retry=True,fetch=fetch)
            self.assertEqual(data["failures"][names[1]],"confirming")
            data = mh.scan(*args,data,retry=True,fetch=fetch)
            self.assertEqual(data["failures"],{"live.txt":"unavailable"})
            self.assertEqual(seen.count("anhui.txt"),3)
            self.assertEqual(seen.count("global_stable.m3u"),1)

    def test_changed_only(self):
        purge=[]
        def request(url):
            purge.append(url)
            return b'{"status":"finished","paths":{"/main":{"throttled":true}}}'
        report=mh.scan({"live.m3u":b"same","live.txt":b"new"},"test/repo","main","0"*40,
                       "now",{"hashes":{"live.m3u":mh.digest(b"same")}},
                       fetch=lambda u:(b"new" if u.endswith("txt") else b"same",10),purge=request)
        self.assertEqual(len(purge),1)
        self.assertEqual(report["purge"],{"live.txt":"throttled"})
        self.assertEqual(report["health"]["raw"]["max_age"],10)
        self.assertEqual(report["preferred"],{"gcore":2})
        with self.assertRaises(ValueError):
            mh.scan({},"test/repo","main","0"*40,"now",report,retry=True)

    def test_recheck_schedule(self):
        import datetime as dt
        t=dt.datetime.fromisoformat("2026-12-25T00:00:00+00:00")
        report=dict(schema=2,release=t.isoformat(),health={"raw":dict(ok=1,total=2)})
        for last, due in ((0,5),(5,15),(15,30),(30,60),(60,120)):
            report["checked_at"]=(t+dt.timedelta(minutes=last)).isoformat()
            self.assertFalse(mh.retry_due(report,t.timestamp()+due*60-1))
            self.assertTrue(mh.retry_due(report,t.timestamp()+due*60))
        report["health"]["raw"]["ok"]=2
        self.assertFalse(mh.retry_due(report,t.timestamp()+86400))

    def test_rolling_history(self):
        report=dict(checked_at="2026-12-25T00:00:00Z",release="test",revision="abc",health={},preferred={})
        records=mh.history([dict(time="2026-10-01T00:00:00Z"),dict(time="2026-12-24T00:00:00Z")],report)
        self.assertEqual(len(records),2)
        self.assertEqual(mh.history(records,report),records)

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
