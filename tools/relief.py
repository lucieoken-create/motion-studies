#!/usr/bin/env python3
"""Turn a picture into a relief image for the press paper study.

  python3 tools/relief.py print.jpg press-paper/mine.jpg

Needs:  pip install numpy pillow opencv-python-headless

The picture's light and dark are read as height: light areas rise, dark ones sink. That surface is then
lit from the upper left and saved as a grey image in which mid-grey means flat paper, darker means
shadow and lighter means highlight. The study lays that image over the page with a "hard light" blend,
so it takes on whatever paper color the theme has.

Engravings, etchings and drawings work best, because their shading was drawn to describe form.
Photos and paintings work when they have a few large, clear shapes.

  --crop L,T,R,B   cut the picture down first, in pixels (for example to remove lettering)
  --width N        width of the result in pixels (default 1500)
  --soft N         higher = softer and puffier, lower = crisper (default 1.0)
  --texture N      how much fine line texture to keep, 0 to 1 (default 0.75)
  --depth N        how deep the relief looks (default 15)
"""
import argparse
import numpy as np, cv2
from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('picture'); ap.add_argument('out')
ap.add_argument('--crop', default=''); ap.add_argument('--width', type=int, default=1500)
ap.add_argument('--soft', type=float, default=1.0); ap.add_argument('--texture', type=float, default=.75); ap.add_argument('--depth', type=float, default=15)
a = ap.parse_args()

pic = Image.open(a.picture).convert('L')
if a.crop: pic = pic.crop(tuple(int(v) for v in a.crop.split(',')))
pic = pic.resize((a.width, round(pic.height * a.width / pic.width)), Image.LANCZOS)
g = np.asarray(pic, np.float32) / 255

tone = cv2.GaussianBlur(g, (0, 0), 3.2 * a.soft)            # hatching and grain blurred into smooth tone
form = tone - cv2.GaussianBlur(g, (0, 0), 38)                # light forms rise and dark hollows sink; the overall tone is removed
fine = cv2.GaussianBlur(g, (0, 0), 1.25 * a.soft) - tone     # the finest lines, kept as surface texture
height = cv2.GaussianBlur(form * 2.2 + fine * a.texture, (0, 0), .8 * a.soft)

gy, gx = np.gradient(height * a.depth)                       # light it from the upper left
flatness = 1 / np.sqrt(gx * gx + gy * gy + 1)
light = np.clip(.2 + .8 * (flatness - (gx * .5 + gy * .6) * flatness), .55, 1.12)   # 1 = flat paper

# store it for a "hard light" blend: below mid-grey darkens the paper, above it lightens
grey = np.where(light <= 1, light * 127.5, 255 * (1 - (1 - light * .85) / .3))
Image.fromarray(np.clip(grey, 0, 255).astype(np.uint8)).save(a.out, quality=86)
print(f'{a.out}: {pic.width} x {pic.height}')
