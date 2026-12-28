import asyncio
import json
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch, AsyncMock

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import harvest
import ip_families as fam
import sync
import smart
import readme_stats

V6="2409:8087:2001::10"


def channel(name,host=V6,group="央视频道"):
    addr=f"[{host}]" if ":" in host else host
    return sync.ChannelEntry(name,f"https://{addr}/ipv6/{name}.m3u8",group,height=1080)


class FamilyTests(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root=Path(folder.name)
        self.b=harvest.Harvest(self.root,[],[])
        self.cats={}
        self.stats={}

    def write(self):
        fam.publish(sync,self.b,self.cats,smart.REPO,"main","https://example.org/epg",self.stats)
        (self.root/"status.json").write_text(json.dumps(dict(updated_at="now",categories=self.cats)))

    def test_normalize_and_isolate(self):
        a=channel("CCTV1")
        b=channel("CCTV1","2409:8087:2001:0:0:0:0:10")
        self.assertEqual(list(fam.unique([a,b])),[a])
        self.assertFalse(fam.literal(channel("CCTV1","foo.example").url))
        self.assertFalse(fam.literal(channel("CCTV1","::ffff:8.8.8.8").url))
        self.assertTrue(fam.literal(a.url))

    def test_unavailable_not_failure(self):
        a=channel("CCTV1")
        with patch.object(sync,"_can_connect_v6",return_value=False):
            fam.initial(self.b,sync,[a,channel("private","::1")])
        self.b.family_results=asyncio.run(fam.run(sync,self.b,time.monotonic()+1))
        self.write()
        self.assertEqual(self.cats["cn_ipv6"]["streams"],1)
        self.assertIsNone(self.stats["families"]["6"]["pct"])
        for key in fam.KEYS:
            self.assertEqual(self.cats[key]["streams"],0)
        self.assertEqual(self.stats["families"]["6"]["state"],"unsupported")
        status=dict(updated_at="2026-12-28T07:37:00+00:00",categories=self.cats,performance=self.stats)
        for i in range(4):
            doc=readme_stats.render(self.root,status,i)
            self.assertIn("**IPv6**",doc)

    def test_family_only_pool(self):
        async def run():
            for version,expected in [(4,["8.8.8.8"]),(6,[V6])]:
                pool=fam.pool_for(sync,version)
                try:
                    with patch.object(sync.AsyncHttpPool,"_resolve",AsyncMock(return_value=["8.8.8.8",V6])):
                        self.assertEqual(await pool._resolve("a.example",443),expected)
                    with self.assertRaises(PermissionError):
                        await pool._resolve("::1",443)
                    with self.assertRaises(OSError):
                        await pool._resolve(V6 if version==4 else "8.8.8.8",443)
                finally:
                    await pool.close()
        asyncio.run(run())

    def test_categories_and_fixed_feeds(self):
        v4=[channel("CCTV1","8.8.8.8")]
        good=[channel("CCTV1"),channel("湖南卫视",group="卫视频道"),
              channel("广州综合",group="地方频道"),channel("BBC World",group="English")]
        fail=channel("CCTV2")
        with patch.object(sync,"_can_connect_v6",return_value=True):
            fam.initial(self.b,sync,[*v4,*good,fail])
        self.b.family_results={4:(v4,v4),6:([*good,fail],good)}
        self.write()
        self.assertEqual(self.stats["families"]["6"]["pct"],80)
        self.assertEqual(self.stats["families"]["4"]["pct"],100)
        manifest=smart.build(self.root,self.root/"public")
        for k in fam.KEYS:
            self.assertGreater(self.cats[k]["streams"],0,k)
            for ext in ("m3u","txt"):
                name=f"playlists/{k}.{ext}"
                self.assertIn(name,manifest["files"])
                self.assertNotIn(fail.url,(self.root/name).read_text(encoding="utf8"))
        self.assertEqual(self.cats["dualstack_best"]["streams"],5)
        self.assertEqual(self.cats["overseas_ipv6"]["streams"],1)

    def test_hostname_requires_public_aaaa_and_media(self):
        a=channel("CCTV1","a.example")
        b=channel("CCTV2","b.example")
        c=channel("CCTV3","c.example")
        async def fake_dns(self,host,port):
            return ["8.8.8.8"] if host=="a.example" else [V6,"8.8.8.8"]
        async def fake_media(entries,*,pool,budget,**kwargs):
            for e in entries:
                self.assertTrue(budget.start())
                self.assertEqual(e.height,0)
                self.assertEqual(await pool._resolve("b.example",443),[V6])
            return entries[:1]
        with patch.object(sync.AsyncHttpPool,"_resolve",fake_dns), patch.object(sync,"probe_streams_async",fake_media):
            tested,good=asyncio.run(fam.check(sync,[a,b,c],6,time.monotonic()+5))
        self.assertEqual(tested,[b,c])
        self.assertEqual(good,[b])

    def test_budget_and_history(self):
        a=channel("CCTV1")
        a.source_url="https://example.org/one"
        with patch.object(sync,"_can_connect_v6",return_value=True):
            fam.initial(self.b,sync,[a])
        self.assertEqual(asyncio.run(fam.check(sync,[a],6,0)),([],[]))
        self.b.family_results={4:([],[]),6:([a],[a])}
        for _ in range(9):
            stats,_=fam.measure(self.b)
            self.b.family_history=json.loads(self.b.family_path.read_bytes())
            self.b.epoch+=1
        self.assertEqual(len(stats["trend"]),7)
        self.assertEqual(stats["6"]["stable"],1)
        self.assertNotIn("example.org",self.b.family_path.read_text())
