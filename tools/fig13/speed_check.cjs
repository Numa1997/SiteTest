// Speed of the Fig. 13 page, as recorded in docs/simulations/fig13-momentum-spirographs.md "Speed".
// node tools/fig13/speed_check.cjs <page URL> <desktop|phone> [runs=3]
// desktop: 1280 x 900, no throttling. phone: 390 x 844, CPU 4x slower, 1.6 Mbit/s down, 150 ms latency.
// Prints the median of the runs: bytes received at load, load event, longest main-thread block (long task) at load, layout time
// at load, then the longest block and the summed long tasks while scrolling 30 screens into the story (#story), where the
// formulas are set as they come near.
const { chromium } = require('playwright');
const [url, mode = 'desktop', runsS = '3'] = process.argv.slice(2);
const PHONE = mode === 'phone';
const INIT = `(() => { window.__lt = []; new PerformanceObserver(l => { for (const e of l.getEntries()) __lt.push([e.startTime, e.duration]); }).observe({ type: 'longtask', buffered: true }); })()`;
async function one(browser) {
  const ctx = await browser.newContext(PHONE ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true } : { viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(INIT);
  const page = await ctx.newPage(), cdp = await ctx.newCDPSession(page);
  await cdp.send('Network.enable'); await cdp.send('Performance.enable');
  if (PHONE) {
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 0.75e6 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  }
  let bytes = 0; cdp.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; });
  const t0 = Date.now(); await page.goto(url, { waitUntil: 'load', timeout: 300000 });
  const load = await page.evaluate(() => performance.getEntriesByType('navigation')[0].loadEventStart);
  const lay = async () => { const r = await cdp.send('Performance.getMetrics'); return r.metrics.find(m => m.name === 'LayoutDuration').value; };
  const layLoad = await lay(), atLoad = bytes;
  const ltLoad = await page.evaluate(() => Math.max(0, ...__lt.map(x => x[1])));
  await page.waitForTimeout(2000);
  const n0 = await page.evaluate(() => __lt.length);
  await page.evaluate(() => document.getElementById('story').scrollIntoView());
  for (let i = 0; i < 30; i++) { await page.mouse.wheel(0, PHONE ? 700 : 800); await page.waitForTimeout(PHONE ? 400 : 250); }
  await page.waitForTimeout(1500);
  const s = await page.evaluate(n0 => { const t = __lt.slice(n0); return [Math.max(0, ...t.map(x => x[1])), t.reduce((a, x) => a + x[1], 0)]; }, n0);
  await ctx.close();
  return { kB: atLoad / 1024, load: load / 1000, ltLoad, layLoad, ltScroll: s[0], blockScroll: s[1] / 1000 };
}
(async () => {
  const browser = await chromium.launch(), rs = [];
  for (let i = 0; i < +runsS; i++) rs.push(await one(browser));
  await browser.close();
  const med = k => { const v = rs.map(r => r[k]).sort((a, b) => a - b); return v[v.length >> 1]; };
  const o = {}; for (const k of Object.keys(rs[0])) o[k] = +med(k).toFixed(k === 'kB' || /^lt/.test(k) ? 0 : 2);
  console.log(mode, url, JSON.stringify(o));
})();
