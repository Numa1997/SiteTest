// Phyein Usul's Worker (see wrangler.jsonc and docs/usul.md). The site is static files (assets); this script serves the large
// stored simulation files that assets do not hold:
//   - /r2/<key> from the R2 bucket bound as RUNS, with HTTP byte ranges, limited to four key families:
//       1. resonant-tunnelling/YYYY-MM-DD/runs/<name>.bin
//       2. sims/<sim>/YYYY-MM-DD-v<N>/<file>, or .../shard-<i>-of-<n>/<file> for a sharded run
//       3. data/<folder>/<more path>  (fig12, fig13, fig16, schrodinger-sphere, resonant-tunnelling, sims)
//       4. simulations/fig13/dive/<file>
//   - /rel/<tag>/<file> from GitHub releases (legacy path; no page requested it on 23 December 2026).
//   - Run files at their plain /data/ addresses, from R2 first and from the assets if R2 has no such key (runDataKey below).
// The loaders that have a stored SHA-256 (scripts/simdata.js and the Fig. 1, 12, 14, 15 and 16 players among them) check each
// downloaded file against it; the Fig. 13 pages do not.
// Responses made here carry the same security headers as public/_headers, which Cloudflare applies to static assets only.

const SEG = /^[A-Za-z0-9_-][A-Za-z0-9_.-]*$/;
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const SIM = /^[a-z0-9_]+$/;
const SIM_RUN = /^\d{4}-\d{2}-\d{2}-v\d+$/;
const SHARD = /^shard-\d+-of-\d+$/;
// Keep equal to the "/*" block of public/_headers (tools/sims/test_worker.mjs compares them).
const SECURITY_HEADERS = {
  'x-content-type-options': 'nosniff',
  'x-frame-options': 'SAMEORIGIN',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'permissions-policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()',
  'cross-origin-opener-policy': 'same-origin',
  'content-security-policy': "frame-ancestors 'self'; object-src 'none'; base-uri 'self'; form-action 'self'",
  'strict-transport-security': 'max-age=31536000',
};
function secured(response) {
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) response.headers.set(k, v);
  return response;
}
const DATA_FOLDERS = new Set(['fig12', 'fig13', 'fig16', 'schrodinger-sphere', 'resonant-tunnelling', 'sims']);
const SINGLE_RANGE = /^bytes=(\d*)-(\d*)$/;

// Large simulation data made by the Kaggle line (docs/kaggle-sims.md, "Large data", since 23 November 2026) lives as files of a GitHub
// release of this repository, sims-<sim>-<date>. /rel/<tag>/<file> fetches it from GitHub and passes a Range request through, so a page
// downloads only the part it needs; the page checks every part's SHA-256 against the index in the repository.
const REL = /^(sims-[a-z0-9_]+-\d{4}-\d\d-\d\d)\/([A-Za-z0-9_.\-]+\.pack)$/;

async function release(request, path) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('method not allowed', { status: 405 });
  let name;
  try {
    name = decodeURIComponent(path);
  } catch {
    return noStoreError('not found', 404);
  }
  const m = REL.exec(name);
  if (!m) return new Response('not found', { status: 404 });
  const ask = new Headers(), range = request.headers.get('range');
  if (range) ask.set('range', range);
  // GitHub now and then answers a release download with an error although the file is there (seen 23 November 2026: about one request
  // in twenty came back as 404 here). So: up to three tries, and if all fail the reader gets 502 with GitHub's own status in the
  // header x-upstream-status, not a 404 that would read as "no such file".
  let r = null;
  for (let k = 0; k < 3; k++) {
    r = await fetch(`https://github.com/Numa1997/SiteTest/releases/download/${m[1]}/${m[2]}`, { headers: ask, redirect: 'follow' });
    if (r.status === 200 || r.status === 206) break;
    await new Promise((done) => setTimeout(done, 300 * (k + 1)));
  }
  if (r.status !== 200 && r.status !== 206) return new Response('the stored file could not be fetched', { status: 502, headers: { 'x-upstream-status': String(r.status), 'cache-control': 'no-store' } });
  const h = new Headers();
  for (const k of ['content-length', 'content-range', 'accept-ranges', 'etag']) if (r.headers.get(k)) h.set(k, r.headers.get(k));
  h.set('content-type', 'application/octet-stream');
  h.set('x-content-type-options', 'nosniff');
  h.set('cache-control', 'public, max-age=31536000, immutable');   // a release file never changes: a new generation gets a new tag
  return new Response(request.method === 'HEAD' ? null : r.body, { status: r.status, headers: h });
}

function noStoreError(body, status, extra = {}) {
  return new Response(body, { status, headers: { ...extra, 'cache-control': 'no-store' } });
}

// Validate a decoded R2 key against the four allowed families and path-safety limits.
function isAllowedKey(key) {
  if (!key || key.length > 512 || key.includes('..') || key.includes('\\') || key.includes('%')) return false;
  const parts = key.split('/');
  if (parts.length > 8) return false;
  for (const part of parts) {
    if (!SEG.test(part)) return false;
  }
  if (parts[0] === 'resonant-tunnelling') {
    return parts.length === 4 && DATE.test(parts[1]) && parts[2] === 'runs' && parts[3].endsWith('.bin');
  }
  if (parts[0] === 'sims') {
    return SIM.test(parts[1] ?? '') && SIM_RUN.test(parts[2] ?? '') && (parts.length === 4 || (parts.length === 5 && SHARD.test(parts[3])));
  }
  if (parts[0] === 'data') {
    return parts.length >= 3 && DATA_FOLDERS.has(parts[1]);
  }
  if (parts[0] === 'simulations') {
    return parts.length === 4 && parts[1] === 'fig13' && parts[2] === 'dive';
  }
  return false;
}

// The R2 key for a run file asked for by its plain address, or null. The registries that change when new runs arrive
// (generations.json, data/sims/status/, data/sims/bench/, data/fig13/ratios/index.json) stay with the repository and are never read from R2.
const FIG13_DATA = new Set(['simulations/fig13/reem.json', 'simulations/fig13/orbit24.json', 'simulations/fig13/ruler/islands_combined.json',
  'simulations/fig13/dive/dive.json', 'simulations/fig13/dive/dive.bin']);
function runDataKey(rawPath) {
  const key = rawPath.slice(1);
  if (FIG13_DATA.has(key)) return key;
  if (!/^data\/.+\.(bin|json)$/.test(key)) return null;
  if (/(^|\/)generations\.json$/.test(key) || key.startsWith('data/sims/status/') || key.startsWith('data/sims/bench/') || key === 'data/fig13/ratios/index.json') return null;
  return key;
}

// Parse a single HTTP byte range ("bytes=a-b", "bytes=a-", or "bytes=-n"). Anything else returns null so the caller ignores it.
function parseSingleRange(header) {
  if (!header) return null;
  const m = SINGLE_RANGE.exec(header.trim());
  if (!m) return null;
  const [, rawStart, rawEnd] = m;
  if (!rawStart && !rawEnd) return null;
  if (!rawStart) {
    const suffix = Number(rawEnd);
    return Number.isSafeInteger(suffix) ? { suffix } : null;
  }
  const start = Number(rawStart);
  if (!Number.isSafeInteger(start)) return null;
  if (!rawEnd) return { start, end: null };
  const end = Number(rawEnd);
  if (!Number.isSafeInteger(end) || end < start) return null;
  return { start, end };
}

function isRangeUnsatisfiable(parsed, size) {
  if (size <= 0) return true;
  if (parsed.suffix !== undefined) return parsed.suffix <= 0;
  return parsed.start >= size;
}

// Resolve R2's returned .range ({offset, length} or {suffix}) and .size into inclusive byte bounds and part length.
function resolveRange(r2Range, size) {
  if (!r2Range || size <= 0) return null;
  if (r2Range.suffix !== undefined) {
    if (r2Range.suffix <= 0) return null;
    const length = Math.min(r2Range.suffix, size);
    return { first: size - length, last: size - 1, length };
  }
  const first = r2Range.offset ?? 0;
  if (first < 0 || first >= size) return null;
  const maxLength = size - first;
  const length = r2Range.length !== undefined ? Math.min(r2Range.length, maxLength) : maxLength;
  if (length <= 0) return null;
  return { first, last: first + length - 1, length };
}

// Media kinds keep their own type, so that a page's <video> or <img> (and a reader who opens the link) can play or show them; every
// other file is served as plain bytes (added 7 December 2026 for the Fig. 13 films, which are MP4 files in R2).
const MEDIA = { mp4: 'video/mp4', webm: 'video/webm', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', json: 'application/json' };
function contentType(key) {
  const m = /\.([a-z0-9]+)$/.exec(key.toLowerCase());
  return (m && MEDIA[m[1]]) || 'application/octet-stream';
}

function objectHeaders(obj, length) {
  const h = new Headers();
  obj.writeHttpMetadata(h);
  h.set('etag', obj.httpEtag);
  h.set('content-type', contentType(obj.key));
  h.set('x-content-type-options', 'nosniff');
  h.set('accept-ranges', 'bytes');
  h.set('cache-control', 'public, max-age=31536000, immutable'); // a key is never overwritten: a new run gets a new address
  h.set('content-length', String(length));
  return h;
}

async function serveR2(request, env, rawKey, known = false) {
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return noStoreError('method not allowed', 405, { allow: 'GET, HEAD' });
  }
  let key;
  try {
    key = decodeURIComponent(rawKey);
  } catch {
    return noStoreError('not found', 404);
  }
  if (!(known && FIG13_DATA.has(key)) && !isAllowedKey(key)) return noStoreError('not found', 404);

  if (request.method === 'HEAD') {
    const obj = await env.RUNS.head(key);
    if (!obj) return noStoreError('not found', 404);
    return new Response(null, { status: 200, headers: objectHeaders(obj, obj.size) });
  }

  const parsedRange = parseSingleRange(request.headers.get('range'));
  if (!parsedRange) {
    const obj = await env.RUNS.get(key);
    if (!obj) return noStoreError('not found', 404);
    return new Response(obj.body, { status: 200, headers: objectHeaders(obj, obj.size) });
  }

  // Suffix length 0 is never satisfiable; check head() directly so we can report the true size in 416 (or 404 if missing).
  if (parsedRange.suffix === 0) {
    const head = await env.RUNS.head(key);
    if (!head) return noStoreError('not found', 404);
    return noStoreError('range not satisfiable', 416, { 'content-range': `bytes */${head.size}` });
  }

  let obj;
  try {
    obj = await env.RUNS.get(key, { range: request.headers });
  } catch (err) {
    // R2 throws when a byte range starts at or past the object's size; head() gives the size needed for the 416 header.
    const head = await env.RUNS.head(key);
    if (!head) return noStoreError('not found', 404);
    if (isRangeUnsatisfiable(parsedRange, head.size)) {
      return noStoreError('range not satisfiable', 416, { 'content-range': `bytes */${head.size}` });
    }
    throw err;
  }
  if (!obj) return noStoreError('not found', 404);

  if (isRangeUnsatisfiable(parsedRange, obj.size)) {
    await obj.body?.cancel();
    return noStoreError('range not satisfiable', 416, { 'content-range': `bytes */${obj.size}` });
  }

  const part = resolveRange(obj.range, obj.size);
  if (!part) {
    // R2 returned the full object without a sub-range (for example if a conditional header invalidated the range).
    return new Response(obj.body, { status: 200, headers: objectHeaders(obj, obj.size) });
  }

  const h = objectHeaders(obj, part.length);
  h.set('content-range', `bytes ${part.first}-${part.last}/${obj.size}`);
  return new Response(obj.body, { status: 206, headers: h });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname.startsWith('/rel/')) return secured(await release(request, url.pathname.slice(5)));
    // Read the raw path before URL normalization so any unencoded ".." segment is rejected instead of collapsed.
    const rawPath = request.url.replace(/^[a-zA-Z][a-zA-Z0-9+.-]*:\/\/[^/?#]*/, '').split(/[?#]/)[0];
    if (rawPath.startsWith('/r2/')) return secured(await serveR2(request, env, rawPath.slice(4)));
    if (url.pathname.startsWith('/r2/')) return secured(await serveR2(request, env, url.pathname.slice(4)));
    // Run data: R2 is the main source (23 December 2026), under the same path as the address. Pages keep their old addresses. If R2
    // has no such key, the file is served from the site's assets (the copy in the repository). wrangler.jsonc sends these paths here
    // before the assets are tried.
    const run = runDataKey(rawPath);
    if (run && (request.method === 'GET' || request.method === 'HEAD')) {
      let res = null;
      try {
        res = await serveR2(request, env, run, true);
      } catch (err) {
        console.error('R2 read failed, serving the site copy:', run, err);
      }
      if (res && res.status !== 404) {
        // A .json index is asked for again on each visit; a .bin keeps the one-year cache.
        if (run.endsWith('.json')) res.headers.set('cache-control', 'public, max-age=0, must-revalidate');
        return secured(res);
      }
    }
    return env.ASSETS.fetch(request);
  },
};
