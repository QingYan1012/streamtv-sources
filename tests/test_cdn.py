import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import delivery
import mirror_health as mh
import smart


class CDNTests(unittest.TestCase):
    args = ({"live.txt":b"new"},"a/b","main","a"*40,"2026-12-28T01:37:00Z")

    def test_http(self):
        with patch("subprocess.check_output",return_value=b"a\nb\n200 12"):
            self.assertEqual(mh.read_url("test"),(b"a\nb",12))
        with patch("subprocess.check_output",return_value=b"body\n200"):
            self.assertEqual(delivery.request("test"),b"body")
        with patch("subprocess.check_output",return_value=b"body\n429"):
            with self.assertRaises(mh.HTTPFailure):
                delivery.request("test")

    def test_stale_and_pinned(self):
        def fetch(url):
            if "fastly." in url and "@main/" in url:
                return b"old",31000
            if "gcore." in url:
                raise mh.HTTPFailure(503)
            return b"new",0
        previous={"hashes":{"live.txt":mh.digest(b"old")}}
        r=mh.scan(*self.args,previous,fetch=fetch)
        mh.rank(r,[])
        self.assertEqual(r["health"]["fastly"]["max_lag"],1)
        self.assertEqual(r["health"]["fastly"]["changed_pct"],0)
        self.assertEqual(r["health"]["gcore"]["errors_by_type"],{"http_503":1})
        self.assertEqual(smart.order(r,"live.txt"),["raw","cdn","fastly_sha","smart"])
        self.assertIn("fastly.jsdelivr.net/gh/a/b@"+"a"*40,smart.bases("a/b","main","a"*40)["fastly_sha"])
        r["revision"]="main"
        self.assertNotIn("fastly_sha",smart.order(r,"live.txt"))

    def test_throttle_then_quick_confirmation(self):
        first=mh.scan(*self.args,{},fetch=lambda u:(b"old",4),
                      purge=lambda u:(_ for _ in ()).throw(mh.HTTPFailure(429)))
        self.assertEqual(first["purge"]["live.txt"],"throttled")
        with patch("time.sleep") as sleep:
            r=mh.scan(*self.args,first,retry=True,fetch=lambda u:(b"new",0),confirm_after=60,
                      purge=lambda u:b'{"status":"finished","paths":{"p":{}}}')
            self.assertTrue(59<sleep.call_args_list[0].args[0]<=60)
        self.assertEqual(r["purge_attempts"]["live.txt"],2)
        self.assertEqual(r["quick_checks"],6)
        self.assertEqual(r["health"]["fastly_sha"]["eligible_pct"],100)
        self.assertEqual(r["health"]["gcore"]["changed_pct"],100)

    def test_no_cross_release_confirmation(self):
        first=mh.scan(*self.args,{},fetch=lambda u:(b"old",0))
        good=lambda u:(b"new",0)
        one=mh.scan(*self.args,first,retry=True,fetch=good)
        two=mh.scan(*self.args[:3],"b"*40,"next",one,fetch=good)
        self.assertEqual(two["health"]["fastly"]["confirming"],1)
        self.assertEqual(two["health"]["fastly"]["eligible_pct"],0)
        self.assertEqual(two["health"]["fastly"]["match_pct"],100)
        self.assertIsNone(two["health"]["fastly"]["changed_pct"])
