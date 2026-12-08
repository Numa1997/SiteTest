// Render a film page (explainer-film conventions) with several headless browsers at once, then encode it.
// usage: node render_par.cjs URL OUTDIR WORKERS [--mp4 OUT.mp4] [--from F --to F]
// Each worker renders frames f with f % WORKERS == its index; frames already on disk are skipped, so a stopped render resumes.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const args = process.argv.slice(2), [url, outdir, nw] = args, opt = k => { const i = args.indexOf(k); return i < 0 ? null : args[i + 1]; };
const W = Number(nw || 2), PROG = process.env.CLAUDE_PROGRESS_SH;
fs.mkdirSync(outdir, { recursive: true });
const report = (v, d) => { if (!PROG) return; try { execFileSync('bash', [PROG, '-n', 'render', v, d || '']); } catch (e) { } };
async function worker(w, total, from, to, done) {
    const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 1080, height: 1920 } })).newPage();
    p.on('pageerror', e => console.error('page error', e.message));
    await p.goto(url + (url.includes('?') ? '&' : '?') + 'film=1'); await p.waitForFunction(() => window.__ready, null, { timeout: 180000 });
    for (let f = from + ((w - from) % W + W) % W; f < to; f += W) {
        const file = `${outdir}/f${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(file)) { done.n++; continue; }
        await p.evaluate(f => window.renderFrame(f), f);
        await p.screenshot({ path: file + '.tmp.jpg', type: 'jpeg', quality: 93 }); fs.renameSync(file + '.tmp.jpg', file); done.n++;
    }
    await b.close();
}
(async () => {
    const b = await chromium.launch(), p = await b.newPage(); await p.goto(url + (url.includes('?') ? '&' : '?') + 'film=1');
    await p.waitForFunction(() => window.__ready, null, { timeout: 180000 }); const total = await p.evaluate(() => window.FILM.frames()); await b.close();
    const from = Number(opt('--from') || 0), to = Math.min(total, Number(opt('--to') || total)), done = { n: 0 }, t0 = Date.now();
    const tick = setInterval(() => { report(`${done.n}/${to - from}`, `${((Date.now() - t0) / 1000 / Math.max(done.n, 1)).toFixed(2)} s a frame`); }, 5000);
    await Promise.all([...Array(W).keys()].map(w => worker(w, total, from, to, done)));
    clearInterval(tick); console.log(`rendered ${done.n} frames in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
    const mp4 = opt('--mp4');
    if (mp4) {
        const tmp = mp4 + '.part.mp4';
        execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '30', '-i', `${outdir}/f%05d.jpg`, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
        fs.renameSync(tmp, mp4); console.log('wrote', mp4);
    }
    report('done');
})();
