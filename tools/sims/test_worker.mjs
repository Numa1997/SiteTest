// Tests of worker/r2.js with stand-ins for R2 and the assets: node tools/sims/test_worker.mjs
import assert from 'node:assert/strict';
import worker from '../../worker/r2.js';

const obj = (key) => ({ key, size: 3, httpEtag: '"x"', body: 'abc', writeHttpMetadata() {} });
const env = (get) => ({
  RUNS: { get: async (k) => get(k), head: async (k) => get(k) },
  ASSETS: { fetch: async () => new Response('asset', { status: 200 }) },
});
const ask = (path, e = env(obj)) => worker.fetch(new Request('https://phyeinusul.com' + path), e);
const SECURITY = ['x-content-type-options', 'x-frame-options', 'referrer-policy', 'permissions-policy',
  'cross-origin-opener-policy', 'content-security-policy', 'strict-transport-security'];

let failed = 0;
async function test(name, f) {
  try { await f(); console.log('PASS', name); } catch (e) { failed++; console.log('FAIL', name, e.message.split('\n')[0]); }
}

await test('a run file is served', async () => assert.equal((await ask('/r2/sims/barton/2026-12-01-v3/a.bin')).status, 200));
await test('a sharded run file is served', async () => assert.equal((await ask('/r2/sims/barton/2026-12-01-v3/shard-1-of-4/a.bin')).status, 200));
await test('another fifth part is refused', async () => assert.equal((await ask('/r2/sims/barton/2026-12-01-v3/other/a.bin')).status, 404));
await test('a path with .. is refused', async () => assert.equal((await ask('/r2/sims/barton/2026-12-01-v3/%2e%2e')).status, 404));
await test('a broken escape under /rel/ is 404, not an exception', async () => assert.equal((await ask('/rel/%E0%A4%A')).status, 404));
await test('a failing R2 read of /data/ falls back to the site copy', async () => {
  const r = await ask('/data/fig12/x.json', env(() => { throw new Error('R2 is down'); }));
  assert.equal(await r.text(), 'asset');
});
for (const [name, path, e] of [['R2 file', '/r2/sims/barton/2026-12-01-v3/a.bin'], ['run data', '/data/fig12/x.json'],
  ['R2 not found', '/r2/nothing'], ['release not found', '/rel/nothing']]) {
  await test(`security headers on: ${name}`, async () => {
    const r = await ask(path, e);
    assert.deepEqual(SECURITY.filter((h) => !r.headers.get(h)), []);
  });
}
await test('the headers are those of public/_headers', async () => {
  const { readFileSync } = await import('node:fs');
  const block = readFileSync(new URL('../../public/_headers', import.meta.url), 'utf8').split('\n/*\n')[1].split('\n\n')[0];
  const r = await ask('/r2/sims/barton/2026-12-01-v3/a.bin');
  for (const line of block.trim().split('\n')) {
    const [k, ...v] = line.trim().split(': ');
    assert.equal(r.headers.get(k), v.join(': '), k);
  }
});
console.log(failed ? `${failed} failed` : 'all passed');
process.exit(failed ? 1 : 0);
