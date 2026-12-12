// Film 14 on scale v2: render one range of frames of tools/fig13/gift/fractal-watch-wall.html and encode it as one MP4 segment.
//   node tools/fig13/film14_v2/render.cjs URL FROM TO OUT.mp4 [COUNTFILE]
// Frames are screenshots (JPEG, quality 93) piped straight into ffmpeg (libx264, CRF 18, yuv420p, 60 fps), so no frame is kept on disk.
// Run several in parallel over adjacent ranges, then join the segments with ffmpeg's concat demuxer (-c copy): see run.sh.
// Refuses to render if any of the page's checks fails (FILM.checks()), as the film's own render rule asks.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
(async () => {
  const [url, from, to, out, countFile] = process.argv.slice(2); const a = Number(from), b = Number(to);
  const br = await chromium.launch(), ctx = await br.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 }), p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(url + (url.includes('?') ? '&' : '?') + 'film=1', { waitUntil: 'load' });
  await p.waitForFunction(() => window.__ready === true, null, { timeout: 120000 });
  const bad = await p.evaluate(() => window.FILM.checks().filter(c => !c.pass).map(c => `${c.name}: ${c.value}`));
  if (bad.length) { console.error('checks failed:\n' + bad.join('\n')); process.exit(1); }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '60', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18',
                              '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '60', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  for (let f = a; f < b; f++) {
    await p.evaluate(f => window.renderFrame(f), f);
    const jpg = await p.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(jpg)) await new Promise(r => ff.stdin.once('drain', r));
    if (countFile && (f - a) % 30 === 29) fs.writeFileSync(countFile, String(f - a + 1));
  }
  ff.stdin.end(); await done; await br.close();
  if (countFile) fs.writeFileSync(countFile, String(b - a));
  if (errs.length) { console.error('script errors: ' + errs.join(' | ')); process.exit(1); }
  console.log(`frames ${a}..${b - 1} -> ${out}`);
})();
