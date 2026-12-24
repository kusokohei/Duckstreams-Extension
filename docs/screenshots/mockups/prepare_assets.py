from PIL import Image
import os, urllib.request, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
UP = os.path.join(ROOT, "uploads")
ASSETS = os.path.join(HERE, "assets")
os.makedirs(ASSETS, exist_ok=True)

def ensure_download(url, out):
    dest = os.path.join(ASSETS, out)
    if os.path.exists(dest):
        return
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        open(dest, "wb").write(r.read())
    print("downloaded", out)

# Official Frieren key art (AniList) + Figtree font files
ensure_download("https://s4.anilist.co/file/anilistcdn/media/anime/cover/large/bx154587-qQTzQnEJJ3oB.jpg", "poster.jpg")
ensure_download("https://s4.anilist.co/file/anilistcdn/media/anime/banner/154587-ivXNJ23SM1xB.jpg", "banner.jpg")
ensure_download("https://fonts.gstatic.com/s/figtree/v9/_Xms-HUzqDCFdgfMm4S9DQ.woff2", "figtree-latin.woff2")
ensure_download("https://fonts.gstatic.com/s/figtree/v9/_Xms-HUzqDCFdgfMm4q9DbZs.woff2", "figtree-latin-ext.woff2")

def crop(name, box, out):
    im = Image.open(os.path.join(UP, name)).convert("RGB")
    c = im.crop(box)
    c.save(os.path.join(ASSETS, out), quality=96)
    print(out, c.size)

s28 = "Screenshot_2026_1224_155036.webp"
s10 = "Screenshot_2026_1224_155112.webp"
s27 = "Screenshot_2026_1224_155056.webp"

crop(s28, (47, 970, 329, 1160), "ep1_s1.jpg")
crop(s27, (47, 967, 329, 1136), "ep1_special.jpg")
crop(s10, (44, 1010, 94, 1070), "season1_icon.jpg")
crop(s10, (44, 1105, 94, 1163), "season2_icon.jpg")
crop(s10, (44, 1197, 94, 1253), "specials_icon.jpg")
shutil.copyfile(os.path.join(ROOT, "src/all/duckstreams/res/mipmap-xxxhdpi/ic_launcher.png"), os.path.join(ASSETS, "app_icon.png"))

# clean "next episode" still derived from the official banner (cropped to 282x190 @3x)
banner = Image.open(os.path.join(ASSETS, "banner.jpg")).convert("RGB")
bw, bh = banner.size
cw = int(bh * 282 / 190)
start_x = int(bw * 0.19)
box = (start_x, 0, start_x + cw, bh)
banner.crop(box).resize((846, 570), Image.LANCZOS).save(os.path.join(ASSETS, "ep_peek.jpg"), quality=95)
print("ep_peek.jpg")

# clean up debug/temp assets
for f in os.listdir(ASSETS):
    if f.startswith("_") or f in ("ext_icon.jpg", "poster_crop.jpg", "ep2_s1.jpg", "ep2_special.jpg"):
        os.remove(os.path.join(ASSETS, f))

print("assets:", sorted(os.listdir(ASSETS)))
