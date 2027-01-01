"""Writes the version on the Discord card: python3 card.py FONT TEXT_COLOR PILL_COLOR VERSION OUT"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

font, ink, pill, version, out = sys.argv[1:]
im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "card.png")).convert("RGB")
size = 64
while size > 20:
    f = ImageFont.truetype(font, size)
    wide = f.getlength("v" + version)
    if wide <= 420:
        break
    size -= 2
S = 4  # drawn larger, then shrunk, for smooth corners
shape = Image.new("L", (im.width * S, im.height * S), 0)
ImageDraw.Draw(shape).rounded_rectangle([656 * S, 190 * S, (656 + wide + 64) * S, 290 * S], 18 * S, fill=255)
im.paste(Image.new("RGB", im.size, pill), (0, 0), shape.resize(im.size, Image.LANCZOS))
ImageDraw.Draw(im).text((688, 240), "v" + version, font=f, fill=ink, anchor="lm")
im.save(out, optimize=True)
