"""Render brush-text PNGs (transparent) for the title lockup: 'hitler' in sampled cover red, tagline in white."""
import json, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont
here = pathlib.Path(__file__).parent
P = json.loads((here / "palette.json").read_text())
font = subprocess.check_output(["fc-match", "-f", "%{file}", "Knewave"]).decode()
meta = {}
for name, text, color, rot in [("brush-hitler", "hitler", "#" + P["red"], -4), ("brush-tagline", "it will astound you!", "#FFFFFF", -2)]:
    f = ImageFont.truetype(font, 360)
    l, t, r, b = f.getbbox(text)
    im = Image.new("RGBA", (r - l + 80, b - t + 80), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((40 - l, 40 - t), text, font=f, fill=color)
    im = im.rotate(-rot, resample=Image.BICUBIC, expand=True)
    im = im.crop(im.getbbox())
    im.save(here / "assets" / f"{name}.png"); meta[name] = im.width / im.height
(here / "assets/brush.json").write_text(json.dumps(meta)); print(meta)
