"""Download the chosen Pexels stock photos (and the V2 hero clip) and convert them for the mockups.

    python tools/fetch_images.py

Raw downloads go to temp/stock/full/ (git-ignored). WebP copies are written to
designs/v1/images/ and designs/v2/images/ so each direction stays self-contained.
The hero clip is only written to designs/v2/images/ (needs ffmpeg on PATH).

Every photo here is stock, to be replaced by the client's own photos.
The Pexels IDs are also listed in designs/README.md.
"""
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "temp" / "stock" / "full"
TARGETS = [ROOT / "designs" / "v1" / "images", ROOT / "designs" / "v2" / "images"]

# name: (pexels photo id, output width in px)
PHOTOS = {
    "hero-warm": (35021550, 1920),
    "hero-dark": (6903160, 1920),
    "kitchen-wood": (30857234, 1100),
    "kitchen-aluminium": (32177980, 1400),
    "wardrobe": (37797447, 1100),
    "skylight": (20111726, 1100),
    "lighting": (7166945, 1100),
    "factory-cnc": (7480234, 1400),
    "samples-laminates": (6568684, 1100),
    "samples-wall": (7505560, 1100),
    "centre-walkthrough": (35443238, 1400),
    "project-wood-kitchen": (14615701, 1400),
    "project-alu-grey": (32177985, 1100),
    "project-alu-white": (7515855, 1100),
    "project-wardrobe": (35189675, 1100),
    "project-crockery": (32178151, 1100),
    "project-lighting": (26886878, 1100),
}

# V2 hero clip: Pexels video 29466032 (3.2 s), played forward then backward for a smooth loop.
VIDEO_ID = 29466032
VIDEO_URL = "https://videos.pexels.com/video-files/29466032/12684261_1920_1080_60fps.mp4"


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())


def fetch_photo(pid):
    dest = RAW / f"{pid}.img"
    if dest.exists():
        return dest
    last = None
    for ext in ("jpeg", "png", "jpg"):
        url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.{ext}?auto=compress&cs=tinysrgb&w=2400"
        try:
            download(url, dest)
            return dest
        except Exception as e:  # try the next extension
            last = e
    raise RuntimeError(f"Pexels photo {pid} could not be downloaded: {last}")


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    for t in TARGETS:
        t.mkdir(parents=True, exist_ok=True)

    total = 0
    for name, (pid, width) in PHOTOS.items():
        src = fetch_photo(pid)
        im = Image.open(src).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        out = TARGETS[0] / f"{name}.webp"
        im.save(out, "WEBP", quality=78, method=6)
        for t in TARGETS[1:]:
            shutil.copy2(out, t / out.name)
        total += out.stat().st_size
        print(f"{name:22} {pid:>9}  {im.width}x{im.height}  {out.stat().st_size // 1024} KB")
    print(f"photos: {total // 1024} KB per direction")

    if not shutil.which("ffmpeg"):
        print("ffmpeg not found: skipped the V2 hero clip")
        return 0
    raw_clip = RAW / f"video-{VIDEO_ID}.mp4"
    if not raw_clip.exists():
        download(VIDEO_URL, raw_clip)
    out_dir = TARGETS[1]
    clip = out_dir / "hero-loop.mp4"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", str(raw_clip),
        "-filter_complex",
        "[0:v]fps=30,scale=1280:-2,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "27",
        "-movflags", "+faststart", str(clip),
    ], check=True)
    poster = out_dir / "hero-loop-poster.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw_clip), "-frames:v", "1",
                    "-vf", "scale=1280:-2", str(poster)], check=True)
    Image.open(poster).convert("RGB").save(out_dir / "hero-loop-poster.webp", "WEBP", quality=78)
    poster.unlink()
    print(f"hero-loop.mp4 {clip.stat().st_size // 1024} KB (V2 only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
