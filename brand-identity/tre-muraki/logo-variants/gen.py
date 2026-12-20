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
# 木偏: the right diagonal shortens to a flick, because 寸 takes that space.
# 寸: a top bar, a vertical hooking LEFT at the foot, and a dot left of the vertical.
MURA = [rect(27, 18, 9, 66),                              # kihen stem
        rect(12, 34, 32, 9),                              # kihen bar
        poly([(27, 42), (27, 51), (16, 72), (8, 67)]),    # kihen left diagonal
        poly([(36, 41), (36, 48), (44, 55), (49, 49)]),   # kihen right flick
        rect(52, 32, 38, 9),                              # 寸 top bar
        poly([(70, 32), (79, 32), (79, 70),
              (60, 70), (60, 61), (70, 61)]),             # 寸 vertical + left hook
        poly([(55, 47), (64, 50), (61, 58), (52, 55)])]   # 寸 dot

# --- 村 simplified for small sizes: fatter strokes, the 寸 dot absorbed ------
# The kihen's right flick stays. Without it 木偏 becomes 才, a different radical,
# and the mark stops being 村 at all.
MURA_SMALL = [rect(24, 16, 13, 68),
              rect(8, 32, 36, 13),
              poly([(24, 44), (24, 57), (14, 76), (3, 69)]),
              poly([(37, 42), (37, 54), (47, 62), (51, 51)]),
              rect(50, 30, 42, 13),
              poly([(68, 30), (81, 30), (81, 74), (58, 74), (58, 61), (68, 61)])]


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
