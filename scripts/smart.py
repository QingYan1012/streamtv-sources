"""Per-file mirror recommendations and static feeds for players without JavaScript."""
import hashlib
import json
import os
import re
from pathlib import Path

REPO = "QingYan1012/streamtv-sources"
NAMES = {"cdn":"jsDelivr","pinned":"Gcore SHA","fastly_sha":"Fastly SHA","gcore":"Gcore","fastly":"Fastly","raw":"GitHub Raw","smart":"Pages"}


def bases(repo=REPO, branch="main", revision=None):
    owner, project = repo.split("/")
    extra = {}
    if revision and re.fullmatch("[0-9a-f]{40}", revision):
        extra["fastly_sha"] = f"https://fastly.jsdelivr.net/gh/{repo}@{revision}"
        extra["pinned"] = f"https://gcore.jsdelivr.net/gh/{repo}@{revision}"
    return {**extra, "cdn": f"https://cdn.jsdelivr.net/gh/{repo}@{branch}",
            "gcore": f"https://gcore.jsdelivr.net/gh/{repo}@{branch}",
            "fastly": f"https://fastly.jsdelivr.net/gh/{repo}@{branch}",
            "raw": f"https://raw.githubusercontent.com/{repo}/{branch}",
            "smart": f"https://{owner.lower()}.github.io/{project}/smart"}


def current(root, status):
    path = root / "docs/dashboard/delivery.json"
    if path.is_file():
        data = json.loads(path.read_bytes())
        if data.get("release") and data["release"] == status.get("updated_at"):
            return data
    return {}


def order(data, name):
    # A new release never inherits the previous release's green status.
    if not data:
        return ["raw","smart"]
    if data.get("schema")==2:
        choices = data.get("measurements",{}).get(name,{})
        ranking = data.get("ranking") or ("gcore","raw","fastly","cdn","pinned","fastly_sha")
        available = [key for key in ranking if key in ("gcore","raw","cdn","fastly","pinned","fastly_sha")
                if choices.get(key,{}).get("state")=="ok"
                and (key not in ("pinned","fastly_sha") or key in bases(revision=data.get("revision")))]
        if data.get("dynamic_sha"):
            available=[k for k in available if k not in ("pinned","fastly_sha") or choices[k].get("matches",0)>=2]
            stable=[k for k in available if k in ("pinned","fastly_sha") and choices[k].get("matches",0)>=2]
            if stable:
                preferred = data.get("sha_preference",{}).get(name,{}).get("preferred")
                if preferred in stable:
                    stable.remove(preferred)
                    stable.insert(0, preferred)
                first=stable[0]
                available=[first]+[k for k in ("raw",*stable[1:]) if k in available]+[
                    k for k in available if k not in stable and k!="raw"]
            elif "raw" in available:
                available=["raw"]+[k for k in available if k!="raw"]
        return available+["smart"]
    alternatives = data.get("alternatives",{}).get(name,{})
    options = [] if name in data.get("failures",{}) else ["gcore"]
    if not options and alternatives.get("raw") is not False:
        options.append("raw")
    if alternatives.get("fastly"):
        options.append("fastly")
    if "raw" not in options and alternatives.get("raw") is not False:
        options.append("raw")
    return options + ["smart"]


def build(root, site, repo=REPO):
    import delivery
    status = json.loads((root/"status.json").read_bytes())
    report = current(root,status)
    urls = bases(repo)
    manifest = {"check_schedule":report.get("check_schedule",{}),"checkpoints":report.get("checkpoints",[]),"ranking":report.get("ranking",[]),"recent_pct":report.get("recent_pct",{}),"revision":report.get("revision"),"health":report.get("health",{}),"preferred":report.get("preferred",{}),"release":status["updated_at"],"checked_at":report.get("checked_at"),"files":{}}
    for name in delivery.files(root):
        if name not in ("epg.xml.gz","status.json") and not (
                (name.startswith("playlists/") or name.startswith(("live.","adult.")))
                and name.endswith((".m3u",".txt"))):
            continue
        source = (root/name).read_bytes()
        data = source
        if name.endswith(".m3u"):
            # Only change the generated header, never playback URLs or channel metadata.
            parts = source.split(b"\n",2)
            for i in range(min(2,len(parts))):
                if parts[i].startswith((b"#EXTM3U",b"#EXT-X-SUB-URL=")):
                    for key in ("gcore","fastly","raw"):
                        parts[i] = parts[i].replace((urls[key]+"/epg.xml.gz").encode(),
                                                     (urls["smart"]+"/epg.xml.gz").encode())
                    if parts[i].startswith(b"#EXT-X-SUB-URL="):
                        parts[i] = ('#EXT-X-SUB-URL="'+urls["smart"]+'/'+name+'"').encode()
            data = b"\n".join(parts)
        dest = site/"smart"/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(data)
        manifest["files"][name] = dict(order=order(report,name),
            sha256=hashlib.sha256(source).hexdigest(), smart=hashlib.sha256(data).hexdigest())
    (site/"routes.json").write_text(json.dumps(manifest,indent=2)+chr(10),encoding="utf8")
    return manifest


if __name__ == "__main__":
    print("Fixed feeds:",len(build(Path("."),Path("_site"),os.getenv("GITHUB_REPOSITORY",REPO))["files"]))
