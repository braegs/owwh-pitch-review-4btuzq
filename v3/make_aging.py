"""Progressive paper-aging edge overlays (transparent centre). Level 0 = nearly new, level 9 = visibly worn.
Writes v3/assets/aging-0.png .. aging-9.png at 1600x900."""
import numpy as np, pathlib
from PIL import Image, ImageFilter, ImageDraw
out = pathlib.Path(__file__).parent / "assets"; out.mkdir(exist_ok=True)
W, H = 1600, 900
yy, xx = np.mgrid[0:H, 0:W].astype(float)
def vnoise(rng, cells, oct=3):
    acc = np.zeros((H, W)); amp = 1; tot = 0
    for o in range(oct):
        g = rng.random((cells * 2**o // 2 + 2, cells * 2**o + 2))
        im = Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        acc += amp * (np.asarray(im) / 255 - 0.5); tot += amp; amp *= 0.5
    return acc / tot
def hexrgb(h): return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)
DARK, AMBER, FOX, BACK = hexrgb("2B1A0E"), hexrgb("7A4E22"), hexrgb("8A5A2B"), hexrgb("1A1410")
for lvl in range(10):
    t = lvl / 9; rng = np.random.default_rng(100 + lvl)
    rgb = np.zeros((H, W, 3)); a = np.zeros((H, W))
    def over(col, al):
        global rgb, a
        al = np.clip(al, 0, 1); na = al + a * (1 - al)
        rgb = np.where(na[..., None] > 0, (col * al[..., None] + rgb * (a * (1 - al))[..., None]) / np.maximum(na, 1e-6)[..., None], rgb); a = na
    n1 = vnoise(rng, 10); n2 = vnoise(rng, 40, 2)
    dl, dr, dt, db = xx, W - 1 - xx, yy, H - 1 - yy
    Wb = 10 + 46 * t
    d = np.minimum(np.minimum(dl, dr), np.minimum(dt, db * 1.8)) + n1 * (6 + 30 * t)
    # general toning near the edges
    tone = np.clip(1 - d / (90 + 60 * t), 0, 1) ** 2 * (0.05 + 0.16 * t)
    over(FOX, tone)
    # edge burn / darkening
    burn = np.clip(1 - d / Wb, 0, 1) ** 1.6 * (0.10 + 0.70 * t)
    mixc = np.clip(1 - d / (Wb * 0.55), 0, 1)[..., None]
    col = AMBER * (1 - mixc) + DARK * mixc
    al = np.clip(burn, 0, 1); na = al + a * (1 - al)
    rgb = (col * al[..., None] + rgb * (a * (1 - al))[..., None]) / np.maximum(na, 1e-6)[..., None]; a = na
    # foxing spots, mostly in the outer band
    fox = Image.new("L", (W, H), 0); dr_ = ImageDraw.Draw(fox)
    for _ in range(int(6 + 110 * t)):
        side = rng.integers(4); depth = abs(rng.normal(0, 26 + 20 * t))
        if rng.random() < 0.12: depth = rng.uniform(0, 75)
        if side == 0: x, y = depth, rng.uniform(0, H)
        elif side == 1: x, y = W - depth, rng.uniform(0, H)
        elif side == 2: x, y = rng.uniform(0, W), depth
        else: x, y = rng.uniform(0, W), H - depth * 0.6
        r = rng.uniform(1.2, 3 + 8 * t); v = int(255 * rng.uniform(0.15, 0.55))
        dr_.ellipse([x - r, y - r, x + r, y + r], fill=v)
    fox = np.asarray(fox.filter(ImageFilter.GaussianBlur(1.6 + 1.5 * t))) / 255 * (0.25 + 0.6 * t)
    over(FOX, fox)
    # corner dog-ear creases and short edge creases
    if t > 0.3:
        cr = Image.new("L", (W, H), 0); cd = ImageDraw.Draw(cr); lt = Image.new("L", (W, H), 0); ld = ImageDraw.Draw(lt)
        corners = [(0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1)]
        for k in rng.choice(4, size=1 + int(t * 3), replace=False):
            cx, cy, sx, sy = corners[k]; L = rng.uniform(50, 70 + 90 * t)
            p0 = (cx + sx * L, cy); p1 = (cx, cy + sy * L * rng.uniform(0.7, 1.2))
            cd.line([p0, p1], fill=200, width=2); ld.line([(p0[0] + sx * 2, p0[1] + 2 * sy), (p1[0] + 2 * sx, p1[1] + sy * 2)], fill=200, width=1)
        if t > 0.55:
            for _ in range(int(2 + 6 * t)):
                side = rng.integers(4); L = rng.uniform(25, 70)
                if side < 2:
                    y = rng.uniform(40, H - 40); x0 = 0 if side == 0 else W; x1 = x0 + (L if side == 0 else -L)
                    cd.line([(x0, y), (x1, y + rng.uniform(-8, 8))], fill=160, width=1)
                else:
                    x = rng.uniform(40, W - 40); y0 = 0 if side == 2 else H; y1 = y0 + (L * 0.6 if side == 2 else -L * 0.5)
                    cd.line([(x, y0), (x + rng.uniform(-8, 8), y1)], fill=160, width=1)
        over(DARK, np.asarray(cr.filter(ImageFilter.GaussianBlur(0.8))) / 255 * (0.35 * t))
        over(np.array([250, 240, 220.]), np.asarray(lt.filter(ImageFilter.GaussianBlur(0.6))) / 255 * (0.30 * t))
    # coffee/water stain ring
    if t > 0.6:
        cx, cy = rng.choice([W - 90, 90]), rng.choice([90, H - 80]); R = rng.uniform(55, 85)
        rr = np.hypot(xx - cx, yy - cy) + n2 * 6
        ring = np.exp(-((rr - R) / 3.0) ** 2) * 0.16 + np.clip(1 - rr / R, 0, 1) * 0.035
        over(FOX, ring * t)
    # torn / frayed edge: opaque backdrop outside a jagged border
    if t > 0.4:
        k = (t - 0.4) / 0.6
        hf = vnoise(rng, 160, 2)
        depth = np.clip((0.5 + hf) * 7 * k, 0, None)
        notch = np.clip(vnoise(rng, 30, 1) * 2 - 0.55, 0, None) * 40 * k
        dm = np.minimum(np.minimum(dl, dr), np.minimum(dt, db))
        torn = (dm < depth + notch).astype(float)
        tornim = Image.fromarray((torn * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
        over(BACK, np.asarray(tornim) / 255)
    img = np.dstack([np.clip(rgb, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8)
    Image.fromarray(img, "RGBA").save(out / f"aging-{lvl}.png", optimize=True)
    print(lvl, (out / f"aging-{lvl}.png").stat().st_size // 1024, "KB")
