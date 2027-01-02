"""File-level observation, bounded retries and repository-level attribution."""
from collections import defaultdict
import hashlib
import json
import re
import time

import channel_catalog as catalog
import source_insights as insights


def key(url):
    return hashlib.sha256(url.encode()).hexdigest()


repository = insights.repository


def tree(api):
    try:
        doc = json.loads(api.fetch_text(
            "https://api.github.com/repos/xisohi/CHINA-IPTV/git/trees/main?recursive=1", timeout=5))
        if doc.get("truncated") is False:
            files = {catalog.BASE + f["path"][8:]: f["sha"] for f in doc["tree"]
                     if f["type"] == "blob" and f["path"].startswith("Unicast/")}
            return files or None
    except Exception:
        pass  # A failed inventory is never evidence that files were removed.
    return None


class Watch:
    def __init__(self, root, epoch, urls):
        self.path = root/"playlists"/".source-watch.json"
        self.epoch = epoch
        old = insights.read(self.path, {})
        self.rows = {u: old.get(key(u), {}) for u in urls}
        self.candidates = {}

    def available(self, u):
        return self.rows.get(u, {}).get("due", 0) <= self.epoch

    def plan(self, paths, inventory, limit, carry, known):
        # Only configured files are eligible, even when the tree contains other paths.
        ordered = list(dict.fromkeys(paths))
        for u in ordered:
            row = self.rows[u]
            if inventory is None or u in known:
                continue
            blob = inventory.get(u)
            if not blob:
                if self.available(u) or row.get("reason") != "missing":
                    row.clear()
                    row.update(reason="missing", due=self.epoch+28)
            else:
                if (row.get("reason") == "missing" and "blob" not in row) or row.get("blob", blob) != blob:
                    row.clear()
                    row.update(reason="changed", due=self.epoch)
                row["blob"] = blob

        preferred = set(ordered[:limit])

        def order(u):
            r = self.rows[u]
            return (0 if u in carry else 1 if "due" in r else 2,
                    r.get("due", self.epoch), u not in preferred, not bool(r.get("http")))

        active = [u for u in ordered if u not in known and self.available(u)]
        ranked = sorted(active, key=order)
        # Reserve room for fresh provinces even during a prolonged regional outage.
        retries = [u for u in ranked if u in carry or "due" in self.rows[u]]
        fresh = [u for u in ranked if u not in retries]
        n = max(len(set(retries) & carry), (limit+1)//2)
        return (retries[:n]+fresh+retries[n:])[:limit]

    def hold(self, u, reason, delay):
        r = self.rows[u]
        blob = r.get("blob")
        r.clear()
        if blob:
            r["blob"] = blob
        r.update(reason=reason, due=self.epoch+delay, checked=self.epoch)

    def inspect(self, u, text):
        if u not in self.rows:
            return True
        r = self.rows[u]
        if not re.search(r"https?://", text, re.I):
            rtsp = len(set(re.findall(r"rtsps?://[^\s,]+", text, re.I)))
            template = not text.strip() or re.search(r"[,，]\s*$", text, re.M)
            self.hold(u, "rtsp" if rtsp else "empty" if template else "format", 28 if rtsp or template else 4)
            r.update(rtsp=rtsp, http=0)
            return False
        body = key(text)
        if body != r.get("body"):
            r.pop("zeros", None)
        r.pop("due", None)
        r.update(body=body, checked=self.epoch, reason="pending", sampled=0, passed=0,
                 rtsp=len(set(re.findall(r"rtsps?://[^\s,]+", text, re.I))))
        for field in ("http", "https"):
            r.pop(field, None)
        return True

    def parsed(self, u, entries):
        if u in self.rows:
            self.candidates[u] = {e.url for e in entries}
            self.rows[u].update(http=len(entries), https=sum(e.url.startswith("https:") for e in entries))
            if len(entries) < 10:
                self.rows[u].update(reason="small", due=self.epoch+4)

    def record(self, u, passed, total):
        if not total or u not in self.rows:
            return
        r = self.rows[u]
        zeros = 0 if passed else r.get("zeros", 0) + int(r.get("sample_epoch") != self.epoch)
        r.update(zeros=zeros, sampled=total, passed=passed, sample_epoch=self.epoch,
                 reason="sample" if passed else "zero")
        r.pop("due", None)
        if zeros:
            r["due"] = self.epoch + (28 if zeros >= 7 else 4 if zeros >= 3 else 1)

    def save(self):
        if self.rows:
            insights.save(self.path, {key(u): r for u, r in self.rows.items() if r})

    @staticmethod
    def details(u, stat, r=None):
        r = r or {}
        due = r.get("due")
        reason = r.get("reason", "unknown")
        if stat.get("fetch_state") == "not_fetched" and due is None:
            reason = "pending"
        if stat.get("published"):
            reason = "published"
        elif stat.get("sampled"):
            reason = "sample" if stat.get("passed") else "zero"
        elif stat.get("fetch_state") == "failed" and reason != "missing":
            reason = "failed"
        return dict(file=u[len(catalog.BASE):] if u.startswith(catalog.BASE) else key(u)[:8],
                    reason=reason, http=r.get("http"), https=r.get("https"), rtsp=r.get("rtsp"),
                    passed=stat.get("passed", 0), sampled=stat.get("sampled", 0),
                    seconds=stat.get("fetch_seconds"), published=stat.get("published", 0),
                    due=time.strftime("%m-%d %H:%M", time.gmtime(due*21600+5820+28800)) if due else None)


def follow_recovery(batch, selected):
    path = batch.root/"playlists"/".recovery-follow.json"
    previous = insights.read(path,{})
    current = {key(u) for e in selected for u in insights.source_set(e)}
    revived = {key(u) for u in getattr(batch,"revisit",{})} & current
    rounds = {k:n+1 for k,n in previous.get("rounds",{}).items()
              if k in current and previous.get("epoch")==batch.epoch-1 and 1<=n<3}
    for k in revived:
        rounds.setdefault(k,1)
    insights.save(path,dict(epoch=batch.epoch,rounds=rounds))
    batch.summary["recovery_rounds"] = [sum(n==i for n in rounds.values()) for i in (1,2,3)]


def report(batch, selected, counts):
    routes = defaultdict(dict)
    exclusive = defaultdict(int)
    files = defaultdict(set)
    ownership = defaultdict(set)
    revisit = {u:reason for u,reason in getattr(batch,"revisit",{}).items()
               if u in batch.metrics and batch.metrics[u][0] not in ("rotated","quarantined")}
    recovered = defaultdict(set)
    own = set()
    for entry in selected:
        owners = ownership[entry.url]
        for u in insights.source_set(entry):
            name = repository(u)
            if u in revisit:
                recovered[u].add(entry.url)
            if name == insights.OWN:
                own.add(entry.url)
                continue
            owners.add(name)
            files[name].add(u)
            routes[name][entry.url] = entry
    for owners in ownership.values():
        if len(owners) == 1:
            exclusive[next(iter(owners))] += 1
    stats = {name: dict(counts(items.values()), exclusive=exclusive[name], files=len(files[name]))
             for name, items in routes.items()}
    best = {}
    for field in ("published", "exclusive", "new_channels"):
        rows = [k for k in stats if stats[k][field]]
        best[field] = sorted(rows, key=lambda k: (-stats[k][field], k))[:20]
    watch = batch.watchdog
    observed = defaultdict(list)
    unique = defaultdict(set)
    raw = batch.summary["sources"]
    for u in sorted(set(raw) | {u for u, r in watch.rows.items() if "due" in r}):
        name = repository(u)
        observed[name].append(watch.details(u, raw.get(u, {}), watch.rows.get(u)))
        if u in watch.candidates:
            unique[name].update(watch.candidates[u])
    keep = set(observed).union(*best.values())
    recovery = dict(checked=len(revisit), published=len(recovered),
                    routes=len(set().union(*recovered.values())),
                    rate=round(100*len(recovered)/len(revisit),2) if revisit else None,
                    files=[dict(source=repository(u),file=key(u)[:8],reason=revisit[u],
                                published=len(recovered.get(u,())),passed=raw.get(u,{}).get("passed",
                                    getattr(batch,"results",{}).get(key(u),{}).get("passed")))
                           for u in sorted(revisit)])
    return dict(rank=best, retained_routes=len(own), recovery=recovery, stats={k: stats[k] for k in sorted(keep & stats.keys())},
                observed=observed, candidates={k: len(v) for k, v in unique.items()})
