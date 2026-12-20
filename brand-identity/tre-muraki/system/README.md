# Design system document

`tre-muraki-design-system.pdf` — 12 pages, 297×210mm landscape, both fonts embedded.

This is the **system** reference: tokens with usage notes, contrast measurements, the type specimen, spacing and radius scales, logo variants and rules, components, and the open limits. It is not the same document as `../kit/A/tre-muraki-guidelines.pdf`, which is the brand guidelines deck.

## Regenerating

`build-system-pdf.py` reads `tokens.json` and emits `system.html`; Chromium prints it. Colour tables, the type specimen and the spacing and radius scales are all generated from the token file, so they cannot drift from it.

It needs, in its working directory:

- `tokens.json` (here)
- `nr.ttf` and `sg.ttf` — Newsreader and Schibsted Grotesk, both OFL-1.1. Not committed; the pipeline caches them at
  `~/.cache/brand-identity/fonts/google/ofl/newsreader/` and `.../schibstedgrotesk/`
- the nine logo SVGs from `../kit/A/logo/`

```sh
python3 build-system-pdf.py          # writes system.html
node -e "require('playwright').chromium.launch().then(async b => {
  const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/system.html', {waitUntil:'networkidle'});
  await p.pdf({path:'tre-muraki-design-system.pdf', width:'297mm', height:'210mm', printBackground:true});
  await b.close();
})"
```

`tokens.json` here is a copy of the one in the published design system artifact. The palette in `../sets.json` is the source for both: change it there, rebuild the kit, then regenerate these.
