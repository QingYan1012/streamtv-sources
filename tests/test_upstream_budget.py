import os
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import harvest
import sync
import upstream_budget as budget


class Capacity(unittest.TestCase):
    @patch.dict(os.environ,STREAMTV_SLOT="5000")
    def test_growth_and_pressure(self):
        def plan(limit,demand,seconds=700,left=1500):
            return budget.plan(500,{"upstream_capacity":{"auto_limit":limit}},
                               {"probe_wall":seconds},demand,5000-left)["auto_limit"]
        self.assertEqual(plan(300,330),500)
        self.assertEqual(plan(500,449),500)
        self.assertEqual(plan(500,450),550)
        self.assertEqual(plan(550,510,left=899),550)
        self.assertEqual(plan(800,850),800)
        self.assertEqual(plan(800,790,1500),750)
        self.assertEqual(plan(550,500,left=30),500)
        self.assertEqual(plan(500,600,left=30),500)
        self.assertEqual(budget.plan(1000,{}, {},0)["auto_limit"],800)
        self.assertEqual(budget.plan(100,{}, {},0)["auto_limit"],100)

    def test_counts(self):
        result=budget.metrics({"manual"},["new","new","kept"],{"kept","lost"},
                              {"manual":8,"new":2,"lost":2,"outside":1,"":8},dict(auto_limit=5))
        self.assertEqual((result["active_upstreams"],result["total_upstreams"]),(2,3))
        counts=result["upstream_capacity"]
        self.assertEqual((counts["added"],counts["removed"],counts["outside"]),(1,1,2))
        self.assertEqual(counts["utilization_pct"],50)
        self.assertEqual(budget.metrics(set(),[],set(),{},dict(auto_limit=0))["upstream_capacity"]["utilization_pct"],0)

    def test_retention(self):
        urls=["copy","hd","only","v6","other"]
        def entry(name,src,height=0):
            return SimpleNamespace(name=name,source_url=src,source_urls=None,height=height,is_adult=False)
        passed=[entry("news","hd",1080),entry("news","copy"),entry("news","other"),
                entry("unique","only"),entry("news","v6")]
        batch=SimpleNamespace(scores={harvest.KEY(u):.7 for u in urls},copies={"copy"},
                              family_results={6:([],[passed[-1]])},skipped=set(),unmeasured=set(),times={})
        with patch.object(harvest.insights,"rotate"):
            kept,_=harvest.choose(sync,batch,urls,set(),set(),{u:1 for u in urls},{},3,{},passed)
        self.assertEqual(set(kept),{"only","hd","v6"})
        self.assertGreater(batch.rank_source("other"),batch.rank_source("copy"))

    def test_legacy_metrics_do_not_count_all_contributors_as_retained(self):
        manual=set(range(1,31))
        auto=set(range(31,331))
        result=budget.metrics(manual,auto,auto,{n:1 for n in range(3,335)},dict(auto_limit=500))
        self.assertEqual(result["active_upstreams"],328)
        self.assertEqual(result["total_upstreams"],330)
        self.assertEqual(result["upstream_capacity"]["total_limit"],530)
        self.assertEqual(result["upstream_capacity"]["outside"],4)
