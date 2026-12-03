"""Sample palette from Gene's book cover (regions in v2/regions.json, fractions of the cover) and crop the portrait + prohibition circle.
Usage: python3 v2/sample.py COVER.jpg"""
import sys, json, colorsys, pathlib
import numpy as np
from PIL import Image, ImageOps
here = pathlib.Path(__file__).parent
im = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB"); W, H = im.size
reg = json.loads((here / "regions.json").read_text())
a = np.asarray(im.resize((W // 6, H // 6))).astype(float); h, w, _ = a.shape
def px(b): return a[int(b[1]*h):int(b[3]*h), int(b[0]*w):int(b[2]*w)].reshape(-1, 3)
def hx(v): return "".join(f"{int(round(c)):02X}" for c in v)
def hsv(p): return np.array([colorsys.rgb_to_hsv(*(q / 255)) for q in p])
out = {}
out["dark0"] = hx(np.median(px(reg["dark"]), 0))                 # cover background charcoal
out["dark1"] = hx(np.median(px(reg["dark1"]), 0))                # warmer charcoal lower right
j = px(reg["jacket"]); jl = j.mean(1)
out["jacket"] = hx(np.median(j, 0))                              # jacket mid tone
out["jacket_shadow"] = hx(np.median(j[jl < np.percentile(jl, 20)], 0))
out["jacket_light"] = hx(np.median(j[jl > np.percentile(jl, 85)], 0))
b = px(reg["band"]); bh = hsv(b)
out["maroon"] = hx(np.median(b[(bh[:, 2] < 0.5)], 0))            # author band
out["gold"] = hx(np.median(b[(bh[:, 0] > 0.09) & (bh[:, 0] < 0.17) & (bh[:, 1] > 0.4) & (bh[:, 2] > 0.6)], 0))
r = px(reg["red"]); rh = hsv(r)
out["red"] = hx(np.median(r[((rh[:, 0] > 0.94) | (rh[:, 0] < 0.04)) & (rh[:, 1] > 0.55) & (rh[:, 2] > 0.6)], 0))
def mixh(x, y, t):
    X = [int(x[i:i+2], 16) for i in (0, 2, 4)]; Y = [int(y[i:i+2], 16) for i in (0, 2, 4)]
    return "".join(f"{round(p + (q - p) * t):02X}" for p, q in zip(X, Y))
out["brown"] = mixh(out["jacket"], "000000", 0.55)              # deeper brown: jacket tone darkened
out["tan"] = mixh(out["jacket_light"], "FFFFFF", 0.42)           # light tan: jacket highlight, lightened for a readable background
out["ink"] = mixh(out["jacket_shadow"], "000000", 0.45)          # dark brown text
out["_status"] = "SAMPLED with PIL from v2/ref/cover.jpg (regions.json). dark0, dark1, jacket*, maroon, gold, red sampled; brown, tan, ink derived."
(here / "palette.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
x0, y0, x1, y1 = [v * d for v, d in zip(reg["crop"], (W, H, W, H))]
t = reg.get("aspect", 6.333 / 7.5); cw, ch = x1 - x0, y1 - y0
if cw / ch < t: d = (ch * t - cw) / 2; x0 -= d; x1 += d
else: d = (cw / t - ch) / 2; y0 -= d; y1 += d
x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1)), min(H, int(y1))
crop = im.crop((x0, y0, x1, y1)); crop = crop.resize((1600, int(1600 * crop.height / crop.width)))
(here / "assets").mkdir(exist_ok=True); crop.save(here / "assets/cover-portrait.jpg", quality=90)
print("crop px", (x0, y0, x1, y1), crop.size)
