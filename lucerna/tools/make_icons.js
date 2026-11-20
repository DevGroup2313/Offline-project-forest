// Draws Lucerna's icons from its seal, in Chromium (Playwright): the seal on nothing for the tab, the bookmarks and an
// installed app that keeps its icon's shape; the seal on a white square where a device asks for a square it fills itself
// (the iPhone's and iPad's home screen, Android's maskable icon); and the seal by night for a dark tab.
//     node tools/make_icons.js            (run from the lucerna folder, after tools/make_seal.py)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const here = path.resolve(__dirname, '..');
const cinzel = fs.readFileSync(path.join(here, 'fonts/cinzel-600.woff2')).toString('base64');
const day = fs.readFileSync(path.join(here, 'src/seal-day.svg'), 'utf8');
const night = fs.readFileSync(path.join(here, 'src/seal-night.svg'), 'utf8');
const jobs = [
  ['seal-32.png', 32, day, null, 0], ['seal-night-32.png', 32, night, null, 0], ['seal-192.png', 192, day, null, 0], ['seal-night-192.png', 192, night, null, 0],
  ['seal-512.png', 512, day, null, 0], ['seal-maskable-512.png', 512, day, '#ffffff', 0.14], ['apple-touch-icon.png', 180, day, '#ffffff', 0.08],
];
(async () => {
  const b = await chromium.launch();
  for (const [name, size, svg, bg, pad] of jobs) {
    const p = await b.newPage({ viewport: { width: size, height: size }, deviceScaleFactor: 1 });
    const inner = Math.round(size * (1 - 2 * pad));
    await p.setContent(`<!doctype html><html><head><style>@font-face{font-family:'Lucerna Cinzel';src:url(data:font/woff2;base64,${cinzel}) format('woff2');font-weight:600}
      html,body{margin:0;width:${size}px;height:${size}px;background:${bg || 'transparent'};display:flex;align-items:center;justify-content:center;overflow:hidden}
      svg{width:${inner}px;height:${inner}px;display:block}</style></head><body>${svg}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(here, 'icons', name), omitBackground: !bg });
    await p.close();
    console.log('icons/' + name);
  }
  await b.close();
})();
