# Logo variants · 村 and 木

A character study for the Seal & Rule mark. Nothing here is adopted; `sets.json` is untouched.

- `logo-variants.pdf` — the sheet, A3 landscape, two pages
- `logo-variants.png` — the same sheet as one tall image
- `marks/*.svg` — the six marks, `viewBox="0 0 100 100"`

## The six

| | character | what it is | holds to |
|---|---|---|---|
| A | 木 ki | the mark as it stands | 16px |
| B | 村 mura | the full character, seven strokes in three pieces | 24px |
| C | 村 mura | cut for small sizes, the 寸 dot absorbed into the hook | 20px |
| D | 村木 muraki | both characters stacked, as a two-character seal is cut | 32px |
| E | 木 ki | the small cut already in the kit | 16px |
| F | 村 mura | stamped in murasaki, no block | 24px |

## Three things worth keeping

**村 is drawn over IPAGothic, not from memory.** `ref-mura.png` is the reference glyph,
and it is in the sheet beside the two cuts. The first 村 here was drawn from memory and
did not read as the character. Set against the font, four things were wrong, each one
enough on its own to break it:

- **寸's vertical stopped halfway down.** It has to reach the same depth as the kihen's
  stem, or the right half reads as a small sign parked beside a tall tree.
- **The hook at its foot was an arm, not a tick.** At arm length the component reads as
  a bracket.
- **The dot was a flat slab at mid-height.** It is a steep short stroke tucked under the
  bar, left of the vertical, and it must not echo the kihen's flick beside it.
- **Both of the kihen's diagonals were stubs.** They spring from the bar-and-stem
  junction, and the left one sweeps to the bottom-left corner.

The seal squares off what the brush tapers, so the weight is even and the hook turns a
corner instead of rising — but the skeleton underneath is the font's. Any further revision
should start by rendering the reference again, not by nudging these coordinates.

**The cut is a `<mask>`, not `fill-rule="evenodd"`.** Even-odd makes two *overlapping*
subpaths cancel, so the overlap fills back in — a green notch appears wherever a stem
crosses a bar. A mask unions the strokes first, which is what the pipeline's
`data-op="subtract"` does. The first render of this study had the notch; it is visible
only by looking.

**木偏 keeps its right flick.** An early version of C dropped it to save a stroke at small
sizes. Without it the radical is 才, not 木, and the mark stops being 村 at all.

## The measurement

`counters.py` reports, per size: how many separate cuts survive, how much of the mark has
dissolved into grey rather than committing to block or cut, and the darkest the block still
reaches. Stroke widths in pixels are no use — antialiasing puts a one-pixel fringe on every
edge, so the narrowest run is always 1.

The grey share at 16px: 木 13%, 村 21–25%, 村木 stacked 19%, stamped 37%. It is indicative,
not precise — it moves a point or two with pixel-grid alignment. The "holds to" column above
was read off the magnified renders, not off these numbers, and the two disagree in both
directions. Redrawing 村 against the reference made it *more* legible at 24px and *raised*
its grey share, because the corrected strokes reach further and carry more fine detail.
The stacked 村木 keeps all four of its cuts down to 16px and is still unreadable there.
The number is a smoke alarm, not a verdict.

## Rebuilding

```sh
python3 gen.py          # writes marks/*.svg
node rasterise.js       # renders each at 16/20/24/32/48/128 into px/
python3 counters.py     # the table
python3 layout.py       # writes layout.html
```

`layout.py` also inlines `ref-mura.png`, rendered from IPAGothic at
`/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf`.

`layout.py` needs `nr.ttf` and `sg.ttf` (Newsreader, Schibsted Grotesk) beside it, from
`~/.cache/brand-identity/fonts/google/ofl/{newsreader,schibstedgrotesk}/`; they are OFL and
not committed. It also inlines `../kit/A/logo/master-wordmark.svg` for the lockups.
