import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import harvest
import ip_families
import mirror_health as mirrors
import source_insights
import sync
import v4_engine as engine


class FollowupTests(unittest.TestCase):
    def test_selective_snapshot_retry(self):
        calls=[]
        def fetch(url):
            calls.append(url)
            failed="fastly." in url and "@main" not in url and calls.count(url)==1
            return (b"old" if failed else b"new"),0
        release=dt.datetime.now(dt.timezone.utc).isoformat()
        args=({"live.txt":b"new"},"a/b","main","a"*40,release)
        with patch("time.sleep") as sleep:
            report=mirrors.scan(*args,{},fetch=fetch,confirm_after=60,snapshot_after=90)
            self.assertEqual(report["snapshot_rechecks"],1)
            self.assertEqual(report["quick_checks"],1)
            self.assertEqual(len(calls),8)
            self.assertEqual(report["health"]["fastly_sha"]["ok"],1)
            self.assertTrue(85<sleep.call_args_list[0].args[0]<=90)
        with patch("time.sleep") as sleep:
            mirrors.scan(*args,{},fetch=lambda u:(b"new",0),snapshot_after=90)
            sleep.assert_not_called()

    def test_three_rounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry=sync.ChannelEntry("News","https://a.example/news","News")
            for i in range(3):
                with patch.dict("os.environ",STREAMTV_SLOT=str((500+i)*21600)):
                    batch=harvest.Harvest(Path(tmp),[],[])
                    source_insights.review_channels(batch,sync,[entry],set() if not i else {"news"})
                    self.assertEqual(batch.summary["channel_review"]["confirmed"],int(i==2))
                    self.assertNotIn("a.example",batch.review_path.read_text())

    def test_prefer_independent_backup(self):
        def e(host,num):
            return sync.ChannelEntry("News",f"https://{host}.example/{num}","News")
        same=e("a",2)
        other=e("b",1)
        selected=engine.select_backup_probe_entries([e("a",1)],{"news":[same,other]},
                 name_fn=str.lower,adult_fn=lambda _:False,stability_map={},cap=1)
        self.assertEqual(selected,[other])

    def test_connectivity_diagnostics(self):
        import errno
        log=[]
        with patch("socket.create_connection",side_effect=[OSError(errno.ENETUNREACH,"route"),TimeoutError()]):
            self.assertFalse(ip_families.connectivity(log))
        self.assertEqual(log,["no_route","timeout"])

    def test_provider_labels(self):
        rows=[sync.ChannelEntry("News","https://a.example/news",g) for g in ("移动","联通电信","电视")]
        self.assertEqual(ip_families.provider_hints(rows),{"mobile":1,"unknown":2})

    def test_probe_windows(self):
        self.assertEqual(engine.probe_window(1024,16),512)
        self.assertEqual(engine.probe_window(30000,64),3072)
