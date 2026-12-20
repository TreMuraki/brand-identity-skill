#!/usr/bin/env python3
"""Count what survives at each size.

Stroke widths in pixels are no use here: antialiasing puts a one-pixel fringe on every
edge, so the narrowest run is always 1. What tells you whether a mark has survived is
whether its detail stays committed — full block or full cut — or dissolves into grey.

  parts  cuts that do not touch the edge of the image, 8-connected. 村 is drawn as three
         (the 木 radical, the 寸, the dot); 木 as one. A fall means pieces have run together.
  grey   share of pixels inside the mark that are neither block nor cut, but between the
         two. This is the mush: at 128 it is just the edge fringe, and it rises as the
         counters close. Past roughly 45% there is more smear than mark.
  floor  the darkest the block still gets, 0 = full block colour, 1 = page. A counter that
         never reaches the block colour is a stain, not a stroke.
"""
import os
from collections import deque

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PX = os.path.join(HERE, "px")
SIZES = [128, 48, 32, 24, 20, 16]
COMMIT = 0.15           # within 15% of either end counts as committed


def load(name, size):
    a = np.asarray(Image.open(os.path.join(PX, f"{name}-{size}.png")).convert("L"), dtype=float)
    lo, hi = a.min(), a.max()
    return a, (a - lo) / max(hi - lo, 1e-9)


def comps(mask):
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    n = 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not seen[y, x]:
                q, edge = deque([(y, x)]), False
                seen[y, x] = True
                while q:
                    cy, cx = q.popleft()
                    if cy in (0, h - 1) or cx in (0, w - 1):
                        edge = True
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = cy + dy, cx + dx
                            if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                                seen[ny, nx] = True
                                q.append((ny, nx))
                if not edge:
                    n += 1
    return n


names = sorted(f[:-4] for f in os.listdir(HERE) if f.endswith(".svg"))
print(f"{'mark':16}" + "".join(f"{str(s) + 'px':>24}" for s in SIZES))
print(f"{'':16}" + "".join(f"{'parts   grey  floor':>24}" for _ in SIZES))
for n in names:
    row = f"{n:16}"
    for s in SIZES:
        raw, norm = load(n, s)
        # the mark's own area: the bounding box of everything that is not the page
        ink = norm < 0.9
        ys, xs = np.where(ink)
        sub = norm[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        grey = float(((sub > COMMIT) & (sub < 1 - COMMIT)).mean())
        row += f"{comps(norm > 0.5):>12}{grey * 100:>6.0f}%{sub.min():>7.2f}"
    print(row)
