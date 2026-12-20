#!/usr/bin/env python3
"""Seal-mark character variants.

The cut uses a <mask>, not fill-rule=evenodd: with even-odd, two overlapping strokes cancel
and the overlap fills back in — which is exactly what happens where a stem crosses a bar.
A mask unions the strokes first, matching what the pipeline's data-op="subtract" does.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def poly(pts):
    return "M" + "L".join(f"{x} {y}" for x, y in pts) + "Z"


def rect(x, y, w, h):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def block(w, h, cham):
    return poly([(0, 0), (w, 0), (w, h - cham), (w - cham, h), (0, h)])


# --- 木 ki: stem, bar, two branches ----------------------------------------
KI = [rect(44, 18, 12, 64),
      rect(20, 28, 60, 11),
      poly([(44, 37), (44, 49), (29, 75), (19, 68)]),
      poly([(56, 37), (56, 49), (71, 75), (81, 68)])]

KI_SMALL = [rect(42, 16, 16, 68),
            rect(18, 26, 64, 14),
            poly([(42, 38), (42, 52), (26, 78), (14, 70)]),
            poly([(58, 38), (58, 52), (74, 78), (86, 70)])]

# --- 村 mura = 木偏 (left) + 寸 (right) -------------------------------------
# Drawn over IPAGothic's 村, measured rather than guessed. The four things an
# earlier version got wrong, each of which stopped it reading as the character:
#   - 寸's vertical must reach the same depth as the kihen's stem. Stopped short,
#     the right half reads as a small sign parked beside a tall tree.
#   - the hook at its foot is a short leftward tick, not an arm. At arm length
#     the component reads as ⊐.
#   - the dot is a steep short diagonal tucked under the bar, left of the
#     vertical, not a flat slab floating at mid-height.
#   - both of the kihen's diagonals spring from the bar-and-stem junction; the
#     left one sweeps to the bottom-left corner rather than stopping halfway.


def bar(x1, y1, x2, y2, w=9):
    """A straight stroke of width w from (x1,y1) to (x2,y2), squared at both ends."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ox, oy = dy / n * w / 2, -dx / n * w / 2
    return poly([(x1 - ox, y1 - oy), (x1 + ox, y1 + oy),
                 (x2 + ox, y2 + oy), (x2 - ox, y2 - oy)])


MURA = [rect(22, 14, 9, 74),                              # kihen stem, full height
        rect(8, 28, 35, 8),                               # kihen bar
        bar(24, 34, 11, 82),                              # kihen left-falling sweep
        bar(29, 34, 44, 54),                              # kihen right flick
        rect(49, 28, 43, 8),                              # 寸 bar
        poly([(70, 28), (79, 28), (79, 88),
              (58, 88), (58, 79), (70, 79)]),             # 寸 vertical, ticked left at the foot
        bar(52, 43, 58, 57)]                              # 寸 dot

# --- 村 simplified for small sizes: fatter strokes, the 寸 dot absorbed ------
# The kihen's right flick stays. Without it 木偏 becomes 才, a different radical,
# and the mark stops being 村 at all. The 寸 dot is the one stroke that can go:
# it is the shortest, and it is the only one whose absence does not change
# which character this is.
MURA_SMALL = [rect(20, 12, 12, 78),                       # kihen stem
              rect(4, 28, 36, 11),                        # kihen bar
              bar(23, 34, 10, 84, 12),                    # kihen left-falling sweep
              bar(28, 34, 44, 56, 12),                    # kihen right flick
              rect(50, 28, 44, 11),                       # 寸 bar
              poly([(68, 28), (80, 28), (80, 90),
                    (54, 90), (54, 79), (68, 79)])]       # 寸 vertical and foot


def mask_mark(strokes, w=100, h=100, cham=14, colour="#3e5a4b", mid="m"):
    cut = "".join(f'<path d="{s}" fill="black"/>' for s in strokes)
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="white"/>{cut}</mask></defs>'
            f'<path d="{block(w, h, cham)}" fill="{colour}" mask="url(#{mid})"/></svg>')


def stamp_mark(strokes, w=100, h=100, colour="#4e3049", mid="s"):
    """The other reading: the character stamped in ink, no block."""
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            + "".join(f'<path d="{s}" fill="{colour}"/>' for s in strokes) + "</svg>")


def xform(strokes, sx, sy, dx, dy):
    out = []
    for s in strokes:
        tok, cur = [], ""
        for ch in s:
            if ch in "MLZ":
                if cur:
                    tok.append(cur)
                    cur = ""
                tok.append(ch)
            else:
                cur += ch
        if cur:
            tok.append(cur)
        res = ""
        for t in tok:
            if t in "MLZ":
                res += t
            else:
                x, y = (float(v) for v in t.split())
                res += f"{x * sx + dx:.1f} {y * sy + dy:.1f}"
        out.append(res)
    return out


# 村木 stacked in a tall seal, as a two-character hanko is cut
STACK = xform(MURA, 0.74, 0.40, 13, 7) + xform(KI, 0.74, 0.40, 13, 53)

VARIANTS = [
    ("a-ki", "Ki 木 — the current mark", mask_mark(KI, mid="a")),
    ("b-mura", "Mura 村 — seven strokes", mask_mark(MURA, mid="b")),
    ("c-mura-small", "Mura 村 — small cut, dot absorbed", mask_mark(MURA_SMALL, cham=12, mid="c")),
    ("d-stack", "Muraki 村木 — both, stacked", mask_mark(STACK, 100, 104, 14, mid="d")),
    ("e-ki-small", "Ki 木 — small cut", mask_mark(KI_SMALL, cham=12, mid="e")),
    ("f-mura-stamp", "Mura 村 — stamped, no block", stamp_mark(MURA, mid="f")),
]

for name, _, s in VARIANTS:
    open(os.path.join(HERE, f"{name}.svg"), "w").write(s)
print(f"{len(VARIANTS)} marks written")
