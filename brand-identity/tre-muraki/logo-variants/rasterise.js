const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const names = fs.readdirSync('.').filter(f => f.endsWith('.svg'));
  const sizes = [16, 20, 24, 32, 48, 128];
  const b = await chromium.launch();
  for (const n of names) {
    const svg = fs.readFileSync(n, 'utf8');
    for (const s of sizes) {
      const p = await b.newPage({viewport:{width:s, height:s}, deviceScaleFactor:1});
      await p.setContent(`<style>html,body{margin:0;background:#fff}svg{display:block;width:${s}px;height:auto}</style>${svg}`);
      await p.screenshot({path:`px/${n.replace('.svg','')}-${s}.png`});
      await p.close();
    }
  }
  await b.close();
  console.log('rasterised');
})();
