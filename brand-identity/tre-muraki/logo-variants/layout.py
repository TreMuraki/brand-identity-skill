#!/usr/bin/env python3
"""The variant sheet: every mark at full size, at size, and in a lockup."""
import os
import re
import shutil

from gen import VARIANTS

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "/home/user/brand-identity-skill/brand-identity/tre-muraki/kit/A/logo"
for f in ("nr.ttf", "sg.ttf"):
    if not os.path.exists(os.path.join(HERE, f)):
        shutil.copy(f"/tmp/claude-0/s/688402198625/scratchpad/pdf/{f}", os.path.join(HERE, f))

WORDMARK = open(os.path.join(KIT, "master-wordmark.svg")).read()
WORDMARK = re.sub(r'\sdata-color="[^"]*"', '', WORDMARK)
WORDMARK = WORDMARK.replace("<svg ", '<svg fill="#151e19" ', 1)

SVG = {n: s for n, _, s in VARIANTS}

# id, title, gloss, floor in px, the note
CARDS = [
    ("A", "木 ki", "tree · the mark as it stands", 16,
     "Four strokes. The whole character is one cut, so nothing can weld shut."),
    ("B", "村 mura", "village · the full character", 24,
     "Seven strokes in three pieces: the 木 radical, the 寸, and its dot."),
    ("C", "村 mura", "cut for small sizes", 20,
     "Strokes fattened, the 寸 dot absorbed into the hook. Still seven strokes' worth of reading."),
    ("D", "村木 muraki", "both, stacked", 32,
     "The way a two-character seal is cut. The whole surname, and the whole problem with it."),
    ("E", "木 ki", "cut for small sizes", 16,
     "The small mark already in the kit. Heavier bar, wider branches."),
    ("F", "村 mura", "stamped, no block", 24,
     "The other reading: ink on paper rather than a cut in stone. Murasaki, the loud register."),
]

LADDER = [48, 32, 24, 20, 16]


def card(cid, title, gloss, floor, note, key):
    rung = "".join(
        f'<div class="r"><div class="rm" style="width:{s}px">{SVG[key]}</div>'
        f'<span class="{"ok" if s >= floor else "no"}">{s}</span></div>' for s in LADDER)
    return f"""<div class="card">
      <div class="big">{SVG[key]}</div>
      <div class="meta"><span class="cid">{cid}</span><b>{title}</b><em>{gloss}</em></div>
      <p>{note}</p>
      <div class="ladder">{rung}</div>
      <div class="floor">holds to <b>{floor}px</b></div>
    </div>"""


cards = "".join(card(*c, k) for c, (k, _, _) in zip(CARDS, VARIANTS))

lock = "".join(f"""<div class="lk">
   <div class="lkm">{SVG[k]}</div><div class="lkw">{WORDMARK}</div>
   <div class="lkl">{lab}</div></div>"""
   for k, lab in [("a-ki", "A · 木"), ("b-mura", "B · 村"), ("d-stack", "D · 村木")])

html = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:NR;src:url(nr.ttf)}}
@font-face{{font-family:SG;src:url(sg.ttf)}}
*{{box-sizing:border-box}}
body{{margin:0;background:#ece5d8;color:#151e19;font:14px/1.55 SG,sans-serif;padding:52px 56px 60px}}
.wrap{{max-width:1180px;margin:0 auto}}
h1{{font:400 40px/1.1 NR,serif;margin:0 0 6px;letter-spacing:-.01em}}
.lede{{color:#4f5853;max-width:62ch;margin:0 0 6px;font-size:15px}}
h2{{font:400 13px/1 SG,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#4f5853;
   margin:52px 0 20px;padding-bottom:9px;border-bottom:1px solid #cec4b2}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}}
.card{{background:#fff;border:1px solid #cec4b2;padding:22px 22px 18px}}
.big{{width:132px;margin:0 auto 20px}} .big svg{{display:block;width:100%;height:auto}}
.meta{{display:flex;align-items:baseline;gap:9px;border-top:1px solid #e2dbce;padding-top:14px}}
.cid{{font:600 11px/1 SG;letter-spacing:.1em;color:#fff;background:#3e5a4b;padding:5px 7px}}
.meta b{{font:400 21px/1 NR,serif}} .meta em{{font-style:normal;color:#4f5853;font-size:12.5px}}
.card p{{margin:10px 0 18px;color:#4f5853;font-size:13px;min-height:58px}}
.ladder{{display:flex;align-items:flex-end;gap:16px;border-top:1px solid #e2dbce;padding-top:16px}}
.r{{text-align:center}} .rm svg{{display:block;width:100%;height:auto}}
.r span{{display:block;margin-top:7px;font-size:10px}}
.ok{{color:#4f5853}} .no{{color:#b4312b}}
.floor{{margin-top:12px;font-size:12px;color:#4f5853}} .floor b{{color:#151e19}}
.ref{{display:grid;grid-template-columns:150px 150px 150px 1fr;gap:26px;align-items:start;
  background:#fff;border:1px solid #cec4b2;padding:24px 26px}}
.rp img,.rp svg{{display:block;width:100%;height:auto;border:1px solid #e2dbce}}
.rp svg{{border:0}}
.rc{{margin-top:9px;font-size:11.5px;color:#8a918c;letter-spacing:.04em}}
.rn p{{margin:0 0 10px;color:#4f5853;font-size:13px}}
.rn ul{{margin:0 0 12px;padding-left:17px;color:#4f5853;font-size:13px}}
.rn li{{margin-bottom:5px}} .rn b{{color:#151e19;font-weight:600}}
.locks{{display:flex;flex-direction:column;gap:26px}}
.lk{{background:#fff;border:1px solid #cec4b2;padding:26px 30px;display:flex;align-items:center;gap:26px}}
.lkm{{width:62px;flex:none}} .lkm svg{{display:block;width:100%;height:auto}}
.lkw{{flex:1;max-width:430px}} .lkw svg{{display:block;width:100%;height:auto}}
.lkl{{margin-left:auto;font-size:12px;color:#8a918c;letter-spacing:.08em}}
.opts{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}}
.opt{{border:1px solid #cec4b2;padding:22px;background:#fff}}
.opt.pick{{border:1px solid #3e5a4b;border-top:4px solid #3e5a4b}}
.opt h3{{font:400 20px/1.25 NR,serif;margin:0 0 4px}}
.opt .tag{{font:600 10px/1 SG;letter-spacing:.12em;text-transform:uppercase;color:#3e5a4b;margin-bottom:12px}}
.opt ul{{margin:12px 0 0;padding-left:16px;color:#4f5853;font-size:13px}} .opt li{{margin-bottom:6px}}
.cost{{color:#4e3049}}
</style><div class="wrap">
<h1>Logo variants · 村 and 木</h1>
<p class="lede">The same block, the same cut, six characters' worth of choices. Each mark is shown
at the size it is drawn, then at five real sizes, down to a 16&#8239;px favicon. The size at which
a mark stops reading was read off the renders, not assumed.</p>

<h2>The marks</h2>
<div class="grid">{cards}</div>

<h2>Drawn over the character</h2>
<div class="ref">
 <div class="rp"><img src="ref-mura.png"><div class="rc">村 · IPAGothic</div></div>
 <div class="rp">{SVG['b-mura']}<div class="rc">B · the full cut</div></div>
 <div class="rp">{SVG['c-mura-small']}<div class="rc">C · the small cut</div></div>
 <div class="rn"><p>The first 村 was drawn from memory and did not read as the character. Set
 against the font, four things were wrong, and each one on its own was enough to break it:</p>
 <ul><li><b>寸's vertical stopped halfway down.</b> It has to reach the same depth as the
   kihen's stem, or the right half reads as a small sign parked beside a tall tree.</li>
 <li><b>The hook at its foot was an arm, not a tick.</b> At arm length the component reads as a bracket.</li>
 <li><b>The dot was a flat slab at mid-height.</b> It is a steep short stroke tucked under the
   bar, left of the vertical, and it must not echo the kihen's flick beside it.</li>
 <li><b>Both of the kihen's diagonals were stubs.</b> They spring from the bar-and-stem
   junction, and the left one sweeps to the bottom-left corner.</li></ul>
 <p class="cost">The seal squares off what the brush tapers, so the weight is even and the
 hook turns a corner instead of rising. The skeleton underneath is the font's.</p></div>
</div>

<h2 class="lockhead">In a lockup</h2>
<div class="locks">{lock}</div>

<h2>Three ways to run it</h2>
<div class="opts">
 <div class="opt"><div class="tag">leave it</div><h3>木 throughout</h3>
  <p style="margin:0;color:#4f5853;font-size:13px">The mark as built. One character, four strokes, legible at every size the brand will ever use.</p>
  <ul><li>Nothing to rebuild.</li><li class="cost">村木 is the name; 木 alone is half of it.</li></ul></div>
 <div class="opt pick"><div class="tag">recommended</div><h3>村 throughout</h3>
  <p style="margin:0;color:#4f5853;font-size:13px">B as the mark, C as the small cut. One character everywhere, the way the kit already
  splits a symbol from its small version.</p>
  <ul><li>村 is the half of the name that means a place, not a thing.</li>
      <li class="cost">A 16&#8239;px favicon is soft. 20&#8239;px and up is clean.</li></ul></div>
 <div class="opt"><div class="tag">two marks</div><h3>村 large, 木 small</h3>
  <p style="margin:0;color:#4f5853;font-size:13px">The full seal and the chop, like a signature and a set of initials.</p>
  <ul><li>Every size is sharp.</li>
      <li class="cost">The favicon is not the logo. One person has to police that forever.</li></ul></div>
</div>
</div>"""

open(os.path.join(HERE, "layout.html"), "w").write(html)
print("layout.html written")
