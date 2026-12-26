"""Generate fixed public main-branch QR assets offline with segno 1.6.6.
Only needed when the subscription addresses change. No service handles the URL.
"""
from pathlib import Path
import smart

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://gcore.jsdelivr.net/gh/QingYan1012/streamtv-sources@main/"
PACKS = ("live", "cn_lite", "domestic", "overseas", "global", "domestic_hq", "overseas_hq", "domestic_stable", "overseas_stable", "global_stable", "hongkong", "hongkong_hq", "hongkong_stable", "hongkong_global")


def targets():
    return {key: BASE + ("" if key == "live" else "playlists/") + key + ".m3u" for key in PACKS}


def variants():
    for key,url in targets().items():
        for provider,host in smart.bases().items():
            stem = key if provider=="gcore" else provider+"/"+key
            yield stem,url.replace(BASE,host+"/")


def build():
    import segno
    folder = ROOT / "docs" / "qr"
    folder.mkdir(exist_ok=True)
    for key, url in variants():
        (folder/key).parent.mkdir(exist_ok=True)
        code = segno.make_qr(url, error="m")
        code.save(str(folder / (key + ".png")), scale=10, border=4, dark="#06182d", light="white")


if __name__ == "__main__":
    build()
