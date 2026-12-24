import os, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.dirname(HERE)
HTML = os.path.join(HERE, "screens.html")
RAW = os.path.join(HERE, "raw.png")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

W, H = 751, 1571
N = 4
OUT_W, OUT_H = 2160, 4518  # full-resolution portrait (2160 px wide, 2.876x)
scale = OUT_W / W

url = "file:///" + HTML.replace("\\", "/")
cmd = [
    CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
    f"--force-device-scale-factor={scale:.6f}",
    f"--window-size={W},{H * N}",
    f"--screenshot={RAW}",
    "--virtual-time-budget=4000",
    url,
]
print("rendering at scale", round(scale, 4))
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

im = Image.open(RAW).convert("RGB")
print("raw", im.size)
names = [
    "01-season-1-episodes.png",
    "02-season-selector.png",
    "03-specials-episodes.png",
    "04-stream-servers.png",
]
thumbs = []
for i, name in enumerate(names):
    y0 = round(i * im.size[1] / N)
    y1 = round((i + 1) * im.size[1] / N)
    crop = im.crop((0, y0, im.size[0], y1))
    if crop.size != (OUT_W, OUT_H):
        crop = crop.resize((OUT_W, OUT_H), Image.LANCZOS)
    dest = os.path.join(OUT_DIR, name)
    crop.save(dest, optimize=True)
    print("saved", dest, crop.size, f"{os.path.getsize(dest)//1024} KB")
    thumbs.append(crop)

# 4-up preview sheet (2160 x 1129)
pw, ph = 540, 1129
sheet = Image.new("RGB", (pw * 4, ph), (15, 14, 11))
for i, img in enumerate(thumbs):
    sheet.paste(img.resize((pw, ph), Image.LANCZOS), (i * pw, 0))
sheet.save(os.path.join(OUT_DIR, "preview-sheet.png"), optimize=True)
print("saved preview-sheet.png")
os.remove(RAW)
