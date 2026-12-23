"""Copy Instagram carousel images from updates/social/ to assets/social/ so posts can use
public image links on the clinic's own site. Not linked from any page. Idempotent."""
import sys, pathlib, shutil
root = pathlib.Path(sys.argv[1])
src = pathlib.Path(__file__).resolve().parent / "social"
dst = root / "assets" / "social"
dst.mkdir(parents=True, exist_ok=True)
n = 0
for f in sorted(src.glob("*.jpg")):
    shutil.copyfile(f, dst / f.name); n += 1
print(f"social images: {n} copied")
