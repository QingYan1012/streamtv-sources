import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import delivery
import harvest
import mirror_health as mh


class ReleaseMetrics(unittest.TestCase):
    def test_rolling_timings(self):
        previous={}
        for n in range(9):
            status={"updated_at":str(n),"performance":{"seconds":{"active":42}}}
            rows=delivery.timing_history(previous,status,{"WAIT_MS":"9000","PUSH_MS":"1523"})
            previous=dict(release=str(n),timings=rows)
            self.assertEqual(delivery.timing_history(previous,status,{}),rows)
        self.assertEqual(len(rows),7)
        self.assertEqual((rows[0]["release"],rows[-1]["push"],rows[-1]["wait"]),("2",1.523,9))

    def test_lag_and_pinned(self):
        name="live.txt"
        older={name:mh.digest(b"old")}
        prior={"hashes":{name:mh.digest(b"last")},"past_hashes":[older]}
        args=({name:b"good"},"a/b","main","b"*40,"2026-12-27T00:00:00Z")
        def get(url):
            return (b"old" if "gcore." in url and "@main" in url else b"good"),0
        first=mh.scan(*args,prior,fetch=get)
        retry=mh.scan(*args,first,fetch=get,retry=True)
        mh.rank(retry,[])
        self.assertEqual(retry["stale_files"][0]["lag"],2)
        self.assertGreater(retry["branch_penalty"]["gcore"],0)
        for k in ("pinned","fastly_sha"):
            self.assertEqual(first["health"][k]["all_ready_s"],retry["health"][k]["core_ready_s"])
            self.assertIsNotNone(retry["health"][k]["first_match_s"])

    def test_observation_and_rotation(self):
        self.assertEqual(harvest.interval(dict(score=.7,runs=3,low_yield=2)),4)
        with tempfile.TemporaryDirectory() as temp:
            b=harvest.Harvest(Path(temp),[],[])
            b.watch=["test"]
            for passed,ok in [(0,False),(5,False),(5,False),(8,True)]:
                self.assertEqual(b.qualify("test",passed,10),ok)
                b.trials=b.results
                b.results={}
                b.epoch+=1
