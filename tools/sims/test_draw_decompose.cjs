// Fig. 8: every stored value against the page's own code, run in headless Chromium, for every preset and every K.
// Two passes over the same comparison.
//   stored: the page as it is, reading the files of this run (served here under the hashes of the local build), so that the way
//           it picks rows and columns out of them is what is tested;
//   own:    a copy of the page that treats each preset shape as the reader's own drawing, so that the page's code computes
//           everything itself and the store is compared with that.
// Usage: python3 tools/sims/draw_decompose.py /tmp/dd && node tools/sims/test_draw_decompose.cjs /tmp/dd
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto');
const { chromium } = require('playwright');
const dir = process.argv[2] || '/tmp/dd', root = path.resolve(__dirname, '../../public');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
function read(name) {
  const b = fs.readFileSync(dir + '/' + name), n = b.readUInt32LE(4), h = JSON.parse(b.slice(8, 8 + n)), a = { header: h };
  let off = 8 + n;
  for (const s of h.arrays) { const len = s.shape.reduce((p, q) => p * q, 1), out = new Array(len); for (let i = 0; i < len; i++) out[i] = b.readDoubleLE(off + 8 * i); a[s.name] = out; off += 8 * len; }
  return a;
}
(async () => {
  const server = http.createServer((q, r) => {
    const u = decodeURIComponent(q.url.split('?')[0]);
    const f = /^\/(r2|data)\/sims\/draw_decompose\//.test(u) ? path.join(dir, path.basename(u)) : path.join(root, u);
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; }
      if (u === '/data/sims/generations.json') {
        const g = JSON.parse(d);
        for (const e of g.generations.filter((x) => x.sim === 'draw_decompose'))
          for (const [n, v] of Object.entries(e.files)) { const x = fs.readFileSync(dir + '/' + n); v.sha256 = crypto.createHash('sha256').update(x).digest('hex'); v.bytes = x.length; }
        d = JSON.stringify(g);
      }
      if (q.url.endsWith('draw-decompose.html?own')) {
        const own = "window.__own = function (s) { D = null; pending = null; play(SHAPES[s](), NAMES[s]); }; __own('heart');";
        d = String(d); if (d.split("pick('heart');").length !== 2) throw new Error("the page no longer starts with pick('heart')");
        d = d.replace("pick('heart');", own);
      } r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
  }).listen(0);
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
  const url = 'http://127.0.0.1:' + server.address().port + '/simulations/draw-decompose.html';
  const worst = {}, at = {}; let rows = 0, numbers = 0, orderDiff = 0;
  const up = (key, v, where) => { if (!Number.isFinite(v)) v = Infinity;   /* a NaN is a failure, not a small number */
    if (!(key in worst) || v > worst[key]) { worst[key] = v; at[key] = where; } };
  for (const pass of ['stored', 'own']) {
  await page.goto(url + (pass === 'own' ? '?own' : ''));
  await page.waitForFunction(() => window.Sim && Sim.data && Sim.data.ds.get('K') > 0);
  for (const shape of ['heart', 'star', 'square', 'eight', 'trefoil', 'wave']) {
    const s = read(shape + '.bin'), full = read(shape + '_full.bin').full;
    if (pass === 'own') await page.evaluate((shape) => window.__own(shape), shape);
    else {
      await page.click('[data-shape="' + shape + '"]');
      await page.waitForFunction((n) => !Sim.play.missing() && String(Sim.data.ds.get('files')).split(', ')[0] === n + '.bin', shape, { timeout: 60000 });
    }
    for (let K = 1; K <= 120; K++) {
      const q = await page.evaluate((K) => {
        const el = document.getElementById('K'); el.value = K; el.dispatchEvent(new Event('input', { bubbles: true }));
        const ds = Sim.data.ds, o = {};
        for (const n of ['K', 'kept', 'errP', 'err', 'cap', 'extR', 'over', 'L', 'step', 'mx', 'my', 'E']) o[n] = ds.get(n);
        for (const n of ['stroke_x', 'stroke_y', 'r_x', 'r_y', 'z_x', 'z_y', 'c_k', 'c_re', 'c_im', 'c_amp', 'c_phase', 'zr_x', 'zr_y', 'e_i', 'full_x', 'full_y']) o[n] = Array.from(ds.get(n));
        return o;
      }, K);
      const where = pass + ' ' + shape + ' K=' + K, i = K - 1;
      if (q.K !== K) throw new Error('the page shows K=' + q.K + ' for ' + where);
      for (const n of ['kept', 'errP', 'err', 'cap', 'extR', 'over']) { up(n, Math.abs(q[n] - s[n][i]), where); numbers++; }
      const cmp = (key, got, stored) => { up(key, Math.abs(got - stored), where); numbers++; };
      for (let n = 0; n < 256; n++) { cmp('zr', q.zr_x[n], s.zr[(i * 256 + n) * 2]); cmp('zr', q.zr_y[n], s.zr[(i * 256 + n) * 2 + 1]); cmp('e', q.e_i[n], s.e[i * 256 + n]); }
      for (let p = 0; p <= 600; p++) { cmp('full', q.full_x[p], full[(i * 601 + p) * 2]); cmp('full', q.full_y[p], full[(i * 601 + p) * 2 + 1]); }
      if (K === 1) {
        for (const n of ['L', 'step', 'mx', 'my', 'E']) cmp(n, q[n], s.header[n]);
        q.stroke_x.forEach((v, j) => { cmp('stroke', v, s.stroke[2 * j]); cmp('stroke', q.stroke_y[j], s.stroke[2 * j + 1]); });
        for (let n = 0; n < 256; n++) { cmp('r', q.r_x[n], s.r[2 * n]); cmp('r', q.r_y[n], s.r[2 * n + 1]); cmp('z', q.z_x[n], s.z[2 * n]); cmp('z', q.z_y[n], s.z[2 * n + 1]); }
        for (let j = 0; j < 120; j++) {
          if (q.c_k[j] !== s.k[j]) orderDiff++;
          const t = s.k.indexOf(q.c_k[j]);
          cmp('re', q.c_re[j], s.re[t]); cmp('im', q.c_im[j], s.im[t]); cmp('amp', q.c_amp[j], s.amp[t]);
          if (s.amp[t] > 1e-9) cmp('phase', Math.abs(Math.atan2(Math.sin(q.c_phase[j] - s.phase[t]), Math.cos(q.c_phase[j] - s.phase[t]))), 0);
        }
      }
      rows++;
    }
  }
  }
  await browser.close(); server.close();
  const largest = Math.max(...Object.values(worst));
  console.log(JSON.stringify({ shape_K_rows: rows, numbers_compared: numbers, ranks_in_a_different_order: orderDiff, largest_difference: largest, by_quantity: worst, where: at }));
  process.exit(largest < 1e-10 && orderDiff === 0 ? 0 : 1);
})().catch((e) => { console.error(e.message); process.exit(1); });
