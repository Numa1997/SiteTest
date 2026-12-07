// Browser test of tools/fig13/gift/shapes.html for one sweep (run by tools/fig13/sweep_land.py): node sweep_land_test.cjs SWEEP OUTDIR
// For shapes 1, 24 and 48: the readout says the stored lambda, mu and parted share; the map shown is the stored picture (sum of all its RGB values
// in the page = the sum from the PNG file, alpha checked first); the lower rod's tip is drawn inside the canvas; no script errors.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [sweep, out] = process.argv.slice(2), ROOT = path.join(__dirname, 'gift');
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html' : p.endsWith('.json') ? 'application/json' : 'image/png' }); fs.createReadStream(p).pipe(r); }).listen(0);
(async () => {
  const port = srv.address().port, F = JSON.parse(fs.readFileSync(path.join(ROOT, 'curves', sweep, 'frames.json'))).frames, b = await chromium.launch(), errs = [];
  for (const vp of [{ width: 1400, height: 1000 }, { width: 390, height: 844 }]) {
    const pg = await b.newPage({ viewport: vp, deviceScaleFactor: 1 }); pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto(`http://localhost:${port}/shapes.html`); await pg.waitForFunction(() => window.__ready);
    const off = await pg.$eval(`[data-c="${sweep}"]`, e => e.disabled); if (off) throw new Error('button off: frames not found');
    await pg.click(`[data-c="${sweep}"]`);
    for (const k of [0, 23, 47]) {
      await pg.$eval('#s', (e, k) => { e.value = k; e.dispatchEvent(new Event('input')); }, k);
      await pg.waitForFunction(() => { const m = document.getElementById('map'); return m.complete && m.naturalWidth > 0; });
      const r = await pg.evaluate(() => { const m = document.getElementById('map'), c = document.createElement('canvas'); c.width = m.naturalWidth; c.height = m.naturalHeight;
        const g = c.getContext('2d'); g.drawImage(m, 0, 0); const d = g.getImageData(0, 0, c.width, c.height).data; let s = 0, a = 0;
        for (let i = 0; i < d.length; i += 4) { s += d[i] + d[i + 1] + d[i + 2]; if (d[i + 3] !== 255) a++; }
        return { w: c.width, h: c.height, sum: s, transparent: a, read: document.getElementById('read').textContent }; });
      const f = F[k], png = path.join(ROOT, 'curves', sweep, f.file);
      const want = Number(execFileSync('python3', ['-c', 'import sys,numpy as n;from PIL import Image;print(int(n.asarray(Image.open(sys.argv[1]).convert("RGB"),dtype=n.int64).sum()))', png]).toString());
      const tip = await pg.evaluate(() => { const c = document.getElementById('pen'), g = c.getContext('2d'); let y = -1;
        for (let j = c.height - 1; j >= 0 && y < 0; j--) for (let i = 60; i < 80; i++) if (g.getImageData(i, j, 1, 1).data[3] > 0) { y = j; break; } return { y, h: c.height }; });
      const ok = r.transparent === 0 && r.w === 960 && r.h === 540 && r.sum === want && r.read.includes(f.lam.toFixed(3)) && r.read.includes(f.mu.toFixed(3))
        && r.read.includes((100 * f.parted).toFixed(1) + ' %') && tip.y < tip.h - 8;
      console.log(`${ok ? 'PASS' : 'FAIL'} ${vp.width}px shape ${k + 1}: map ${r.w}x${r.h}, ${r.transparent} transparent, RGB sum ${r.sum} vs PNG ${want}; ` +
        `readout λ ${f.lam.toFixed(3)} μ ${f.mu.toFixed(3)} parted ${(100 * f.parted).toFixed(1)} %; rod tip at y ${tip.y} of ${tip.h}`);
      if (!ok) process.exitCode = 1;
      if (vp.width > 1000) await pg.screenshot({ path: path.join(out, `shapes-${sweep}-${k + 1}.png`) });
    }
    const wide = await pg.evaluate(() => document.documentElement.scrollWidth > innerWidth); console.log(`${wide ? 'FAIL' : 'PASS'} ${vp.width}px: no sideways scroll`); if (wide) process.exitCode = 1;
  }
  console.log(errs.length ? 'FAIL script errors: ' + errs.join(' | ') : 'PASS no script errors'); if (errs.length) process.exitCode = 1;
  await b.close(); srv.close();
})();
