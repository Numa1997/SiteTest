// Still instances of the site's living scenes (public/scripts/bg-scenes.js) for the book's backgrounds.
//   node scenes.cjs <out-dir>      (needs a server of public/ on http://127.0.0.1:8765, as stills.cjs)
// Each scene gets a holder W x H CSS px (the size it was designed for), runs on the site's own script for some seconds, and its
// canvas is saved as a PNG with its own transparency (wine on nothing), so LaTeX can lay it on paper. The site draws one canvas
// pixel per CSS pixel; for print the script is served with ONE change: the canvas gets K times the pixels and a K-fold scale, so
// the same drawing commands give K-fold resolution (630 px x 3 = 1890 px = 160 mm at 300 dpi).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const OUT = process.argv[2], K = 3; fs.mkdirSync(OUT, { recursive: true });
const SCENES = [   // name, width, height, seconds to let it run
  ['motes', 630, 400, 20], ['swerve', 630, 945, 40], ['shores', 630, 320, 40], ['powder', 630, 440, 45], ['harp', 630, 320, 30],
  ['spin', 630, 400, 45], ['mix', 630, 320, 45], ['chip', 630, 440, 60], ['seeds', 630, 320, 70], ['forest', 630, 400, 70],
  ['roots', 240, 945, 70], ['wind', 630, 440, 40], ['atlas', 630, 440, 30]];
(async () => {
  const b = await chromium.launch();
  const src = fs.readFileSync(path.join(__dirname, '../../../../public/scripts/bg-scenes.js'), 'utf8');
  const needle = 'W = w; H = h; cv.width = W; cv.height = H;';
  if (!src.includes(needle)) throw new Error('bg-scenes.js changed: the sizing line was not found');
  const patched = src.replace(needle, `W = w; H = h; cv.width = W * ${K}; cv.height = H * ${K}; cv.style.width = W + 'px'; cv.style.height = H + 'px'; x.setTransform(${K}, 0, 0, ${K}, 0, 0);`);
  const rep = await Promise.all(SCENES.map(async ([name, W, H, T]) => {
    const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
    const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
    await p.route('**/scripts/bg-scenes.js', r => r.fulfill({ contentType: 'application/javascript', body: patched }));
    await p.goto('http://127.0.0.1:8765/scenes.html', { waitUntil: 'domcontentloaded' });
    await p.setContent(`<!doctype html><html><head><base href="http://127.0.0.1:8765/"><style>html,body{margin:0;background:transparent}
      #h{width:${W}px;height:${H}px;position:relative}</style></head><body><div id="h" data-bg="${name}" data-bg-mask="none"></div>
      <script src="scripts/bg-scenes.js"></script></body></html>`, { waitUntil: 'load' });
    await p.bringToFront(); await p.waitForTimeout(T * 1000);
    const data = await p.evaluate(() => { const c = document.querySelector('#h canvas'); return c ? [c.width, c.height, c.toDataURL('image/png')] : null; });
    if (data) fs.writeFileSync(path.join(OUT, name + '.png'), Buffer.from(data[2].split(',')[1], 'base64'));
    await p.close(); const r = { name, px: data && [data[0], data[1]], seconds: T, errors: errs }; console.log(JSON.stringify(r)); return r;
  }));
  fs.writeFileSync(path.join(OUT, 'scenes.json'), JSON.stringify(rep, null, 1)); await b.close();
})();
