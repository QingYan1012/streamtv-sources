import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import channel_guard as guard
import joint_probe
import probe_tuning
import regional
import source_watch
import sync
import v4_engine


class RepairTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.root = Path(tmp.name)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(guard.load,self.root/"empty")
        guard.load(self.root)
        (self.root/"playlists").mkdir()

    def pack(self,stem,bad="购物",count=12):
        entries = [(f"News {i}",f"https://example.org/{i}") for i in range(count)]
        entries.append((bad,"https://example.org/watch?id=23&token=secret"))
        stem.with_suffix(".m3u").write_text("#EXTM3U\n"+"".join(
            f"#EXTINF:-1,{name}\n{url}\n" for name,url in entries),encoding="utf8")
        stem.with_suffix(".txt").write_text("".join(f"{name},{url}\n" for name,url in entries),encoding="utf8")

    def test_cross_pack_repair(self):
        self.pack(self.root/"live")
        self.pack(self.root/"playlists/domestic","News")
        status={}
        guard.finish(self.root,status,sync,v4_engine)
        self.assertEqual(status["published_streams"],12)
        self.assertEqual(status["categories"]["domestic"]["streams"],12)
        self.assertNotIn("secret",str(status))
        for file in self.root.rglob("*"):
            if file.suffix in (".txt",".m3u"):
                self.assertNotIn("secret",file.read_text(encoding="utf8"))
        guard.load(self.root)
        self.assertTrue(guard.blocked("https://example.org/watch?id=23&token=new"))
        guard.final_check(self.root,v4_engine)

    def test_mass_drop_blocks_release(self):
        self.pack(self.root/"live",count=1)
        with self.assertRaisesRegex(ValueError,"Excessive"):
            guard.finish(self.root,{},sync,v4_engine)

    def test_second_check_cannot_be_bypassed(self):
        self.pack(self.root/"live")
        with patch.object(guard,"repair"),self.assertRaisesRegex(ValueError,"Blocked"):
            guard.finish(self.root,{},sync,v4_engine)

    def test_restricted_separation(self):
        self.pack(self.root/"live","XXX")
        self.pack(self.root/"adult","XXX")
        guard._memory[guard.fingerprint("https://example.org/watch?id=23&token=secret")]="adult"
        guard.finish(self.root,{},sync,v4_engine)
        self.assertNotIn("secret",(self.root/"live.txt").read_text(encoding="utf8"))
        self.assertIn("secret",(self.root/"adult.txt").read_text(encoding="utf8"))

    def test_real_concurrency(self):
        self.assertEqual(probe_tuning.activity_stats([(4,-1),(0,1),(3,-1),(1,1)]),
                         {"peak":2,"mean_x100":150})
        self.assertEqual(probe_tuning.public_tuning({"peak":128,"exit":"secret","mean_x100":5000}),{"mean_x100":5000})

    def test_channel_first(self):
        entries=[sync.ChannelEntry(n,"https://example.org/"+str(i),"news") for i,n in enumerate(["a","a","b","c"])]
        out=list(joint_probe.request_order(entries,set(),str,lambda e:"",str,uncovered={e.url for e in entries}))
        self.assertEqual(len({e.name for e in out[:3]}),3)

    def test_checkpoint(self):
        self.pack(self.root/"live")
        def combine(path,*args,**kwargs):
            file=path/"live.txt"
            if path.name=="assembly-0":
                file.write_text("incomplete")
                raise OSError()
            self.assertIn("News",file.read_text(encoding="utf8"))
        with patch.object(regional,"combine",side_effect=combine) as call:
            regional.assemble(self.root,self.root,{},[],{},None,{},None)
            self.assertEqual(call.call_count,2)

    def test_recovery_counts_only_adjacent(self):
        batch=SimpleNamespace(root=self.root,summary={},revisit={"a":"zero"})
        with patch.object(source_watch.insights,"source_set",return_value=["a"]):
            for i in range(3):
                batch.epoch=i
                source_watch.follow_recovery(batch,[1])
                batch.revisit={}
                self.assertEqual(batch.summary["recovery_rounds"][i],1)
            batch.epoch=5
            source_watch.follow_recovery(batch,[1])
            self.assertEqual(sum(batch.summary["recovery_rounds"]),0)
