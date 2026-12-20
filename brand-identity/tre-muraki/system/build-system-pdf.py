#!/usr/bin/env python3
"""Lay the Tre Muraki design system out as a print document, from tokens.json."""
import base64, json, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tokens.json")))
COL = {t["name"]: t for t in T["color"]["tokens"]}
e = html.escape


def b64(p):
    return base64.b64encode(open(os.path.join(HERE, p), "rb").read()).decode()


def svg(p):
    s = open(os.path.join(HERE, p), encoding="utf-8").read()
    return s[s.index("<svg"):]


def light(n):
    return COL[n]["value"]["light"]


def dark(n):
    return COL[n]["value"]["dark"]


# ---------------------------------------------------------------- contrast
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(hx):
    r, g, b = (int(hx[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def cr(a, b):
    return f"{ratio(a, b):.2f}:1"


CSS = f"""
@font-face{{font-family:NR;src:url(data:font/ttf;base64,{b64('nr.ttf')});font-weight:300 700}}
@font-face{{font-family:SG;src:url(data:font/ttf;base64,{b64('sg.ttf')});font-weight:300 800}}
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0;padding:0;font-family:SG,system-ui,sans-serif;color:{light('ink')}}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden;background:{light('ground')};
     page-break-after:always;padding:16mm 18mm 14mm}}
.pg:last-child{{page-break-after:auto}}
.pg.dark{{background:{dark('ground')};color:{dark('ink')}}}
.rule{{position:absolute;left:18mm;right:18mm;border-top:.25pt solid {light('border')}}}
.dark .rule{{border-color:{dark('border')}}}
.hd{{position:absolute;top:10mm;left:18mm;right:18mm;display:flex;justify-content:space-between;
     font:500 7pt/1 SG;letter-spacing:.1em;text-transform:uppercase;color:{light('ink-muted')}}}
.dark .hd{{color:{dark('ink-muted')}}}
.ft{{position:absolute;bottom:8mm;left:18mm;right:18mm;display:flex;justify-content:space-between;
     font:400 6.5pt/1 SG;letter-spacing:.08em;text-transform:uppercase;color:{light('ink-muted')}}}
.dark .ft{{color:{dark('ink-muted')}}}
h1{{font:500 46pt/1.02 NR;margin:0 0 5mm;letter-spacing:-.01em}}
h2{{font:500 26pt/1.08 NR;margin:0 0 4mm}}
.lede{{font:400 11pt/1.5 SG;max-width:150mm;margin:0 0 8mm;color:{light('ink-muted')}}}
.dark .lede{{color:{dark('ink-muted')}}}
.lab{{font:500 7pt/1 SG;letter-spacing:.1em;text-transform:uppercase;color:{light('ink-muted')};
      display:block;margin-bottom:2.5mm}}
.dark .lab{{color:{dark('ink-muted')}}}
p{{font:400 9.5pt/1.55 SG;margin:0 0 3mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:12mm}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:9mm}}
table{{width:100%;border-collapse:collapse;font:400 8pt/1.4 SG}}
td,th{{text-align:left;padding:2.2mm 3mm 2.2mm 0;vertical-align:top;
       border-bottom:.25pt solid {light('border')}}}
.dark td,.dark th{{border-color:{dark('border')}}}
th{{font:500 6.8pt/1 SG;letter-spacing:.1em;text-transform:uppercase;color:{light('ink-muted')};
    padding-bottom:2mm}}
.dark th{{color:{dark('ink-muted')}}}
.sw{{width:16mm;height:9mm;display:block}}
.mono{{font-family:ui-monospace,Menlo,monospace;font-size:7.5pt}}
.note{{font-size:7.6pt;line-height:1.45;color:{light('ink-muted')}}}
.dark .note{{color:{dark('ink-muted')}}}
.big{{font:500 120pt/1 NR}}
.chip{{display:inline-block;padding:1.5mm 3mm;font:500 7pt/1 SG;letter-spacing:.08em;
       text-transform:uppercase}}
.card{{padding:7mm;border:.25pt solid {light('border')}}}
.dark .card{{border-color:{dark('border')}}}
.btn{{font:500 9.5pt/1 SG;padding:3.2mm 5.5mm;border:.5pt solid transparent;border-radius:2px;
      display:inline-block}}
.logo-cell{{border:.25pt solid {light('border')};height:46mm;display:flex;align-items:center;
            justify-content:center;padding:6mm}}
.logo-cell svg{{max-width:100%;max-height:100%;height:auto}}
ul{{margin:0 0 3mm;padding-left:4.5mm}}
li{{font:400 9pt/1.5 SG;margin-bottom:1.6mm}}
"""


def page(num, section, sub, body, dark_mode=False):
    return f"""<div class="pg{' dark' if dark_mode else ''}">
 <div class="hd"><span>Tre Muraki &middot; design system</span><span>{section} &mdash; {sub}</span>
   <span>{num:02d}</span></div>
 <div class="rule" style="top:14mm"></div>
 {body}
 <div class="rule" style="bottom:12mm"></div>
 <div class="ft"><span>Celadon and Murasaki &middot; v1.0</span><span>Generated from tokens.json</span></div>
</div>"""


pages = []

# 01 cover -----------------------------------------------------------------
pages.append(f"""<div class="pg" style="padding:0">
<svg viewBox="0 0 297 210" style="position:absolute;inset:0;width:297mm;height:210mm">
  <polygon fill="{light('celadon')}"      points="150,-10 198,-10 198,120 184,134 150,134"/>
  <polygon fill="{light('murasaki')}"     points="203,-10 237,-10 237,96 227,106 203,106"/>
  <polygon fill="{light('ink')}"          points="242,-10 297,-10 297,110 287,120 242,120"/>
  <polygon fill="{light('celadon-pale')}" points="203,111 237,111 237,128 232,134 203,134"/>
  <g stroke="{light('border')}" stroke-width=".25">
    <line x1="150" y1="30" x2="297" y2="30"/><line x1="150" y1="62" x2="297" y2="62"/>
    <line x1="150" y1="94" x2="297" y2="94"/>
  </g>
</svg>
<div style="position:absolute;left:18mm;bottom:28mm;width:118mm">
  <div style="font:500 62pt/0.95 NR;letter-spacing:-.015em">Tre<br>Muraki</div>
  <div style="font:400 10pt/1.5 SG;margin-top:5mm;color:{light('ink-muted')}">Websites with a person in them.</div>
</div>
<div style="position:absolute;left:18mm;top:16mm;font:500 7pt/1 SG;letter-spacing:.1em;
     text-transform:uppercase;color:{light('ink-muted')}">Design system &middot; v1.0 &middot; December 2026</div>
</div>""")

# 02 the idea --------------------------------------------------------------
axes = [("Warm", "Cool", 3), ("Classic", "Contemporary", 0), ("Quiet", "Loud", 2), ("Friend", "Authority", 2)]
axrows = ""
for lo, hi, pos in axes:
    dots = "".join(
        f'<span style="width:2.4mm;height:2.4mm;border-radius:50%;background:'
        f'{light("ink") if i == pos else light("border")};display:inline-block"></span>'
        for i in range(5))
    axrows += (f'<div style="display:flex;align-items:center;gap:3mm;margin-bottom:3mm">'
               f'<span style="width:26mm;text-align:right;font:500 7.5pt/1 SG;letter-spacing:.08em;'
               f'text-transform:uppercase">{lo}</span>'
               f'<span style="display:flex;gap:3mm;align-items:center">{dots}</span>'
               f'<span style="font:400 7.5pt/1 SG;letter-spacing:.08em;text-transform:uppercase;'
               f'color:{light("ink-muted")}">{hi}</span></div>')

pages.append(page(2, "Foundations", "The idea", f"""
<div style="margin-top:12mm" class="two">
 <div>
  <h1>The idea</h1>
  <p style="font:400 13pt/1.5 SG">A carved seal and a ruled margin. The symbol is cut out of a solid block
  rather than drawn onto it, the display face is a screen-cut old-style serif, and the palette is glazed
  celadon on warm stone.</p>
  <p class="note" style="margin-top:6mm">The mark is a seal block with &#26408; &mdash; the tree character
  of the founder's surname &mdash; cut clean out of it, one corner chamfered where a carver's blade would
  leave the stone. The removed material <em>is</em> the character. That is why the system has almost no
  rounded corners: a carved edge is straight or chamfered, never filleted.</p>
 </div>
 <div>
  <span class="lab">Where it sits</span>
  {axrows}
  <div style="margin-top:9mm">
   <span class="lab">Measured against the shelf</span>
   <p class="note">Three reference studios were measured before any colour was chosen. Monument.tv leads on
   oxblood, Casa Momo on a clay accent, Serein Wealth on clay &mdash; all inside one warm band. This identity
   moves its signature into a muted celadon, a hue sector none of the three occupies, clearing every one of
   them by &Delta;E2000 23.5 or more.</p>
  </div>
 </div>
</div>"""))


# 03/04 colour -------------------------------------------------------------
def colour_page(num, theme, drk):
    toks = T["color"]["tokens"]
    half = (len(toks) + 1) // 2

    def col(group):
        rows = ""
        for t in group:
            v = t["value"][theme]
            rows += (f'<tr><td style="width:13mm"><span class="sw" style="height:7mm;width:11mm;'
                     f'background:{v};box-shadow:inset 0 0 0 .25pt rgba(128,128,128,.35)"></span></td>'
                     f'<td style="width:25mm"><span class="mono">{e(t["name"])}</span>'
                     f'<div class="mono" style="font-size:6.6pt;opacity:.7">{v.upper()}</div></td>'
                     f'<td class="note" style="font-size:7pt">{e(t["usage"])}</td></tr>')
        return f'<table><tbody>{rows}</tbody></table>'

    return page(num, "Foundations", f"Colour &middot; {theme}", f"""
<div style="margin-top:9mm">
 <h2>Colour &mdash; {theme} theme</h2>
 <p class="lede" style="margin-bottom:5mm;font-size:10pt">Every token carries a usage note. Large areas take
 <span class="mono">ground</span> and <span class="mono">celadon</span>;
 <span class="mono">murasaki</span> stays small, except on the one loud surface.</p>
 <div class="two" style="gap:9mm">{col(toks[:half])}{col(toks[half:])}</div>
</div>""", drk)


pages.append(colour_page(3, "light", False))
pages.append(colour_page(4, "dark", True))

# 05 contrast --------------------------------------------------------------
pairs = [("ink", "ground", "Body text on the page"), ("ink-muted", "ground", "Captions and labels"),
         ("celadon", "ground", "Headings and the mark"), ("murasaki", "ground", "Emphasis marks"),
         ("on-celadon", "celadon", "Label on a primary button"),
         ("on-murasaki", "murasaki", "Text on the loud surface"),
         ("celadon-pale", "ground", "Fills only &mdash; never text")]
crows = ""
for fg, bg, use in pairs:
    for theme in ("light", "dark"):
        pass
    r_l = ratio(COL[fg]["value"]["light"], COL[bg]["value"]["light"])
    r_d = ratio(COL[fg]["value"]["dark"], COL[bg]["value"]["dark"])
    ok = lambda r: ("Pass" if r >= 4.5 else ("Large only" if r >= 3 else "Fails"))
    tone = lambda r: light("ink") if r >= 4.5 else (light("warning") if r >= 3 else light("danger"))
    crows += (f'<tr><td><span class="mono">{fg}</span> on <span class="mono">{bg}</span>'
              f'<div class="note">{use}</div></td>'
              f'<td style="width:20mm"><span class="mono">{r_l:.2f}:1</span>'
              f'<div class="note" style="color:{tone(r_l)}">{ok(r_l)}</div></td>'
              f'<td style="width:20mm"><span class="mono">{r_d:.2f}:1</span>'
              f'<div class="note" style="color:{tone(r_d)}">{ok(r_d)}</div></td></tr>')

pages.append(page(5, "Foundations", "Contrast", f"""
<div style="margin-top:10mm" class="two">
 <div>
  <h2>Contrast</h2>
  <p class="lede" style="margin-bottom:5mm">Measured, not estimated. 4.5:1 is the bar for body text,
  3:1 for text at 24px and above and for control borders.</p>
  <table><thead><tr><th>Pair</th><th>Light</th><th>Dark</th></tr></thead><tbody>{crows}</tbody></table>
 </div>
 <div>
  <span class="lab">Two rules that follow from the numbers</span>
  <div class="card" style="margin-bottom:6mm">
   <p style="margin:0 0 2mm"><strong>Links are underlined.</strong></p>
   <p class="note" style="margin:0"><span class="mono">link</span> measures 2.91:1 against body text,
   under the 3:1 that would let colour carry the distinction on its own. The underline does the work
   (WCAG&nbsp;G183), so the colour never has to.</p>
  </div>
  <div class="card">
   <p style="margin:0 0 2mm"><strong>Status is never colour alone.</strong></p>
   <p class="note" style="margin:0">The derived <span class="mono">success</span> green sits only
   &Delta;E&nbsp;9.2 from <span class="mono">celadon</span>, and <span class="mono">success</span> and
   <span class="mono">danger</span> collapse to 9.8 under protanopia. A green brand colour crowds a
   conventional green success state and there is no way around it, so an icon or a word always carries
   the meaning.</p>
  </div>
  <p class="note" style="margin-top:6mm"><span class="mono">celadon-pale</span> fails on purpose: it is a
  chart and background fill, listed here so nobody reaches for it as text.</p>
 </div>
</div>"""))

# 06 registers -------------------------------------------------------------
pages.append(page(6, "Foundations", "Registers", f"""
<div style="margin-top:10mm">
 <h2>Two registers</h2>
 <p class="lede">The brand speaks quietly nearly everywhere, and loudly in one sanctioned place.</p>
 <div class="two" style="gap:9mm">
  <div>
   <div style="background:{light('ground')};box-shadow:inset 0 0 0 .25pt {light('border')};
        height:62mm;padding:8mm;display:flex;flex-direction:column;justify-content:space-between">
    <span class="lab" style="margin:0">Quiet &middot; the default</span>
    <div style="font:500 21pt/1.1 NR;color:{light('celadon')}">Websites with a person in them.</div>
   </div>
   <p class="note" style="margin-top:3mm">Celadon and ink on stone. Every page, every document, every
   screen of the product.</p>
  </div>
  <div>
   <div style="background:{light('murasaki')};height:62mm;padding:8mm;display:flex;
        flex-direction:column;justify-content:space-between">
    <span class="lab" style="margin:0;color:{light('on-murasaki')}">Loud &middot; one surface only</span>
    <div style="font:500 21pt/1.1 NR;color:{light('on-murasaki')}">Websites with a person in them.</div>
   </div>
   <p class="note" style="margin-top:3mm">White on murasaki measures
   {cr(light('on-murasaki'), light('murasaki'))}, so the loud surface carries body text with room to spare.</p>
  </div>
 </div>
 <div style="margin-top:7mm" class="three">
  <div><span class="lab">One per piece</span><p class="note" style="margin:0">A second loud surface
   cancels the first.</p></div>
  <div><span class="lab">Open or close</span><p class="note" style="margin:0">Never in the middle of a
   reading sequence.</p></div>
  <div><span class="lab">White only</span><p class="note" style="margin:0">No celadon, no tints, no second
   colour on the loud ground.</p></div>
 </div>
</div>"""))

# 07 type ------------------------------------------------------------------
specimen = ""
for grp in T["type"]["groups"]:
    fam = "NR" if grp["family"] == "display" else "SG"
    specimen += f'<div style="margin-bottom:6mm"><span class="lab">{e(grp["name"])}</span>'
    for s in grp["styles"]:
        px = int(s["fontSize"].replace("px", ""))
        pt = round(px * 0.62, 1)
        ls = s.get("letterSpacing", "")
        tf = "text-transform:uppercase;" if s["name"] == "label" else ""
        specimen += (f'<div style="display:flex;align-items:baseline;gap:5mm;margin-bottom:2.5mm">'
                     f'<span class="mono" style="width:26mm;flex:none;color:{light("ink-muted")}">'
                     f'{e(s["name"])}</span>'
                     f'<span class="mono" style="width:30mm;flex:none;color:{light("ink-muted")};'
                     f'font-size:7pt">{s["fontSize"]}/{s["lineHeight"]} &middot; {s["fontWeight"]}</span>'
                     f'<span style="font-family:{fam};font-size:{pt}pt;font-weight:{s["fontWeight"]};'
                     f'line-height:1.1;{tf}letter-spacing:{ls or "0"}">Websites with a person</span></div>')
    specimen += "</div>"

pages.append(page(7, "Foundations", "Typography", f"""
<div style="margin-top:9mm">
 <h2>Typography</h2>
 <div class="two" style="gap:10mm;margin-bottom:6mm">
  <div><span class="lab">Display &mdash; Newsreader</span>
   <div style="font:500 30pt/1 NR">Aa Bb Cc 0123</div>
   <p class="note" style="margin-top:2mm">An old-style serif cut for screens. OFL-1.1. Weights 400/500/600.
   An empty cell against the three references, which use neo-grotesque, geometric sans and vintage display
   for headings.</p></div>
  <div><span class="lab">Text &mdash; Schibsted Grotesk</span>
   <div style="font:400 30pt/1 SG">Aa Bb Cc 0123</div>
   <p class="note" style="margin-top:2mm">OFL-1.1. Weights 400/500/700. Both faces passed licence, English
   coverage and tabular-figure gates with no warnings &mdash; Instrument Serif and Brygada 1918 were ruled
   out because they fail tabular figures, which a studio quoting numbers needs.</p></div>
 </div>
 {specimen}
</div>"""))

# 08 spacing + radius ------------------------------------------------------
sp = ""
for t in T["spacing"]["tokens"]:
    px = int(t["value"].replace("px", ""))
    sp += (f'<tr><td style="width:24mm"><span class="mono">{e(t["name"])}</span></td>'
           f'<td style="width:14mm"><span class="mono">{t["value"]}</span></td>'
           f'<td style="width:62mm"><span style="display:block;height:4mm;width:{px * 0.33}mm;'
           f'background:{light("celadon")}"></span></td>'
           f'<td class="note">{e(t["usage"])}</td></tr>')
rd = ""
for t in T["radius"]["tokens"]:
    v = t["value"]
    rd += (f'<tr><td style="width:26mm"><span class="mono">{e(t["name"])}</span></td>'
           f'<td style="width:16mm"><span class="mono">{v}</span></td>'
           f'<td style="width:18mm"><span style="display:block;width:11mm;height:11mm;'
           f'background:{light("celadon")};border-radius:{v}"></span></td>'
           f'<td class="note">{e(t["usage"])}</td></tr>')

pages.append(page(8, "Foundations", "Space &amp; shape", f"""
<div style="margin-top:10mm">
 <h2>Space and shape</h2>
 <p class="lede" style="margin-bottom:6mm">A 4px spacing scale. Radius is near-zero by default: the mark is
 carved and chamfered, and the system follows it.</p>
 <span class="lab">Spacing</span>
 <table style="margin-bottom:8mm"><tbody>{sp}</tbody></table>
 <span class="lab">Radius</span>
 <table><tbody>{rd}</tbody></table>
</div>"""))

# 09 logo variants ---------------------------------------------------------
variants = [("master-primary.svg", "Primary lockup"), ("master-symbol.svg", "Symbol &middot; 48px and up"),
            ("master-symbol-small.svg", "Small cut &middot; 16&ndash;48px"),
            ("master-wordmark.svg", "Wordmark"), ("one-color-dark.svg", "One colour"),
            ("app-icon-512.svg", "App icon")]
cells = "".join(f'<div><div class="logo-cell">{svg(f)}</div>'
                f'<div class="note" style="margin-top:2mm">{lbl}</div></div>' for f, lbl in variants)
pages.append(page(9, "Assets", "Logo", f"""
<div style="margin-top:10mm">
 <h2>Logo</h2>
 <p class="lede" style="margin-bottom:6mm">Every variant is built from one source and exported by the
 pipeline. Do not redraw the mark &mdash; copy the file.</p>
 <div class="three" style="gap:7mm">{cells}</div>
</div>"""))

# 10 logo on dark + rules --------------------------------------------------
pages.append(page(10, "Assets", "Logo &middot; rules", f"""
<div style="margin-top:10mm">
 <h2>Logo rules</h2>
 <div class="two" style="gap:10mm">
  <div>
   <div style="background:{dark('ground')};height:46mm;display:flex;align-items:center;
        justify-content:center;padding:9mm">{svg('on-dark-background.svg')}</div>
   <p class="note" style="margin-top:2mm">On dark grounds use the built dark variant, never the light one
   inverted.</p>
   <div style="margin-top:6mm"><span class="lab">Clear space and minimum size</span>
   <p class="note" style="margin:0">Clear space on all sides is the height of the chamfer. Minimum width for
   the primary lockup is 120px; below that use the symbol alone. The full symbol is drawn for 48px and up
   &mdash; below that the small cut keeps the branches open where the full mark would fill in.</p></div>
  </div>
  <div>
   <span class="lab">Never</span>
   <ul>
    <li>Stretch, rotate or recolour it</li>
    <li>Rearrange the symbol and the wordmark</li>
    <li>Fill the cut character with a colour &mdash; it is the ground showing through, not a shape</li>
    <li>Frame it &mdash; the chamfer is its edge, not a border</li>
    <li>Use the full symbol below 48px</li>
   </ul>
   <p class="note" style="margin-top:5mm">The cut being read as a shape rather than as absence is the single
   thing most often got wrong. Everything else on this list follows from it.</p>
  </div>
 </div>
</div>"""))

# 11 components ------------------------------------------------------------
pages.append(page(11, "Components", "Button", f"""
<div style="margin-top:10mm">
 <h2>Button</h2>
 <p class="lede" style="margin-bottom:6mm">Three variants. Primary in celadon, accent in murasaki, ghost as
 an outline on the ground.</p>
 <div style="display:flex;gap:5mm;align-items:center;padding:10mm;
      box-shadow:inset 0 0 0 .25pt {light('border')};margin-bottom:7mm">
  <span class="btn" style="background:{light('celadon')};color:{light('on-celadon')}">Start a project</span>
  <span class="btn" style="background:{light('murasaki')};color:{light('on-murasaki')}">Read the brief</span>
  <span class="btn" style="background:transparent;color:{light('celadon')};
        border-color:{light('border')}">See the work</span>
 </div>
 <div class="three">
  <div><span class="lab">Primary</span><p class="note" style="margin:0">The one action a page is asking for.
   One per view. Label clears {cr(light('on-celadon'), light('celadon'))}.</p></div>
  <div><span class="lab">Accent</span><p class="note" style="margin:0">Only where murasaki is already
   present &mdash; on or beside the loud register. On a quiet page it is the second loud thing, and the
   rule is one.</p></div>
  <div><span class="lab">Ghost</span><p class="note" style="margin:0">Everything else. Carries a border, so
   it never relies on colour alone to read as a control.</p></div>
 </div>
 <div style="margin-top:7mm"><span class="lab">Rules</span>
  <ul><li>Radius is <span class="mono">radius-sm</span> (2px). Never <span class="mono">radius-full</span>:
   the mark is carved, and pills contradict it.</li>
  <li>The focus ring is <span class="mono">focus</span>, 2px, offset 2px. Do not remove it.</li>
  <li>Label 16px, weight 500, sentence case. Never all-caps, never longer than four words.</li></ul>
 </div>
</div>"""))

# 12 honest limits ---------------------------------------------------------
pages.append(page(12, "Notes", "Limits", f"""
<div style="margin-top:10mm">
 <h2>What this system does not settle</h2>
 <p class="lede" style="margin-bottom:7mm">Recorded here rather than left for someone to discover.</p>
 <div class="two" style="gap:10mm">
  <div>
   <div class="card" style="margin-bottom:5mm">
    <span class="lab">Two open warnings</span>
    <p class="note" style="margin:0">The derived <span class="mono">success</span> green sits
    &Delta;E&nbsp;9.2 from <span class="mono">celadon</span>, and <span class="mono">success</span> and
    <span class="mono">danger</span> collapse to 9.8 under protanopia. Both are properties of the generated
    UI semantics, not of the brand pair, and the palette exposes no override for them. The system answers
    with a usage rule, not a fix.</p>
   </div>
   <div class="card">
    <span class="lab">No component bundle</span>
    <p class="note" style="margin:0">Components here are tokens and guidelines. There is no packaged code to
    import, and no loading, disabled or icon states yet.</p>
   </div>
  </div>
  <div>
   <div class="card" style="margin-bottom:5mm">
    <span class="lab">Positioning</span>
    <p class="note" style="margin:0">The studio framing is forward-looking. The founder's current public bio
    reads &ldquo;Product Designer at Ketchup, previously founded Tre8&rdquo;. Check which is true before
    shipping public copy.</p>
   </div>
   <div class="card">
    <span class="lab">The finance arm</span>
    <p class="note" style="margin:0">Friend&ndash;authority is parked at centre so the identity can extend to
    independent financial advice without a rebuild, but nothing here is tuned for an advisor's promise of
    steadiness. That will want its own pass.</p>
   </div>
  </div>
 </div>
 <p class="note" style="margin-top:9mm">Colour, type, spacing and radius on these pages are generated from
 <span class="mono">tokens.json</span>. If the palette changes, regenerate rather than edit.</p>
</div>"""))

doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>" \
      + "".join(pages) + "</body></html>"
open(os.path.join(HERE, "system.html"), "w", encoding="utf-8").write(doc)
print(f"{len(pages)} pages written")
