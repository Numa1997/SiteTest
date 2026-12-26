# Phyein Usul · the website at phyeinusul.com

**Phyein Usul** (φύειν, Greek "to grow"; أصول, Arabic "roots") is the name of Numa's website: a personal website and an
archive, live at

**<https://phyeinusul.com>** (also <https://www.phyeinusul.com> and <https://phyein-usul.phyeinusul.workers.dev>)

It is built from this repository's `main` branch and served by Cloudflare. The GitHub Pages backup was switched off on
9 December 2026 ([below](#github-pages)).

## What runs where

| Part | Where | Notes |
|---|---|---|
| Domain `phyeinusul.com` | A zone in Numa's Cloudflare account | Zone plan: Free. Active since 20 October 2026. |
| Website | Cloudflare Worker `phyein-usul`: static assets, plus one small script for stored runs | No database, no login. Every request is a file: a static asset, or a stored run file from R2 (under `/r2/`, or at its `/data/` address). |
| Run store | R2 bucket `phyein-usul-runs` (binding `RUNS`), served by [`worker/r2.js`](../worker/r2.js) under `/r2/<key>` | The main source of run data since 23 December 2026. See "The run store" below. |
| Addresses | `phyeinusul.com`, `www.phyeinusul.com` (Worker custom domains), `phyein-usul.phyeinusul.workers.dev` | All three serve the same files. |
| Source | GitHub `Numa1997/SiteTest`, branch `main` | `index.html` and `public/` are the site; `docs/` and `tools/` are not served. |
| Config | [`wrangler.jsonc`](../wrangler.jsonc) | Worker name, the `dist/` folder, the two custom domains, the script `worker/r2.js` and the R2 binding. |

Plans and costs (checked 20 October 2026): the Workers Free plan serves requests to static assets "free and unlimited"
([Cloudflare Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)); the site pays only the domain. A site
can hold up to 20 000 files of at most 25 MiB each on the free plan
([limits](https://developers.cloudflare.com/workers/platform/limits/)); a build of `main` gave 285 on 20 October 2026 and gives 233 on
29 October 2026, after this branch removed six unused figures (`npm run build && find dist -type f | wc -l`). Numa's decision, 20 October 2026: stay on the
free plan; dynamic features (for example a shared live counter) are for later and would need server code (Workers, D1).

## The run store (R2, since 14 November 2026)

Fig. 15's second generation holds about 3700 run files, several GB: too much for the repository (and for the 25 MiB-per-file,
20 000-file asset limits it would be close to). They live in the R2 bucket `phyein-usul-runs` on the same Cloudflare account; the
owner switched R2 on on 13 November 2026. What changed and what did not:

- `wrangler.jsonc` names a script, `worker/r2.js`, and binds the bucket as `RUNS`. Under `/r2/` the script answers only `GET` and `HEAD`,
  for the key families listed at the top of `worker/r2.js` (anything else is a 404, other methods 405). It sends `cache-control: public, max-age=31536000, immutable` (a run file never changes; a new run gets a new
  name), `content-type: application/octet-stream` and `x-content-type-options: nosniff`.
- Since 23 December 2026 R2 is the main source of run data. `/data/**.json`, `/data/**.bin` and the figure 13 data files under
  `/simulations/fig13/` reach the Worker first (`run_worker_first` in `wrangler.jsonc`); it answers from R2 under the same path, and
  from the site's assets only if R2 has no such key. `generations.json`, `data/sims/status/`, `data/sims/bench/` and `data/fig13/ratios/index.json`
  change when runs arrive, so they are always read from the repository. A stored file is never changed in place: editing the
  repository copy of a file R2 holds has no effect, so a new result goes under a new dated path.
- Every other request goes to `env.ASSETS.fetch(request)`, so the static site is served exactly as before (`html_handling: none`,
  `_redirects`, `_headers`). Checked before the merge with `tools/perf/addresses.cjs` against `wrangler dev`.
- The simulation players check a run file's SHA-256 against its index before using it. Not every page does: several Fig. 13
  pages read their stored files without a hash check.
- Upload: [`tools/sims/r2.py`](../tools/sims/r2.py), run in a GitHub workflow with the repository secrets `R2_ACCOUNT_ID`,
  `R2_ACCESS_KEY_ID` and `R2_SECRET_ACCESS_KEY`. It never overwrites a key and reads every upload back (size and SHA-256). From a
  cloud session, push a temporary branch `film-transit-*` that carries the workflow (model: `tools/fig13/book/land.yml`); it never
  goes to `main`. No session needs to see a key.
- Testing on your own machine: `wrangler dev` starts with an empty R2, so files that exist only in R2 answer 404 there; `npm run dev`
  (Vite) does not run the Worker at all.
- Cost (checked 14 November 2026, [R2 pricing](https://developers.cloudflare.com/r2/pricing/)): the free tier is 10 GB-month of storage, 1 million writes and 10 million reads a month, and no charge for traffic out.
  Above 10 GB it is $0.015 per GB-month. The measured size is stated in the Fig. 15 doc.

Since 3 December 2026 the script also allows `data/fig13/…` (the folder `fig13` added to `DATA_FOLDERS` in `worker/r2.js`, next to fig12, fig16, schrodinger-sphere, resonant-tunnelling and sims): the Fig. 13 proportions study keeps all its files there ([fig13-momentum-spirographs.md](simulations/fig13-momentum-spirographs.md)). Uploads from a cloud session go through the Cloudflare REST API with the token the proxy adds (`notes/fig13/ratio-study/r2_store.py`).

Since 7 December 2026 the script sends each file with its media type, taken from the key's extension (`MEDIA` in `worker/r2.js`: mp4, webm, png, jpg, jpeg, webp, json; everything else stays `application/octet-stream`), with `nosniff` kept. Without it a browser refuses to play an MP4 from `/r2/` (the two Fig. 13 films in Part V of the note).

Since 23 November 2026 the same script also answers `/rel/<tag>/<file>.pack`: large simulation data that the Kaggle line stored
as files of a GitHub release of this repository (`sims-<sim>-<date>`; [kaggle-sims.md](kaggle-sims.md), "Large data"). It fetches the
file from GitHub, passes a `Range` request through and sends the same headers as for `/r2/`. Anything else under `/rel/` is a 404. On 23 December 2026 no
page file requested `/rel/`.

## Build and deploy

```bash
npm ci                  # installs the versions pinned in package-lock.json (since 20 November 2026; before, no lockfile)
npm run build           # vite build: index.html + everything in public/ -> dist/
npx wrangler deploy     # publishes dist/ to the Worker phyein-usul (needs a Cloudflare sign-in)
```

Nobody runs these by hand any more. Since 21 October 2026 the Worker is connected to this repository (Cloudflare dashboard → Workers & Pages → phyein-usul → Settings → Builds,
repository Numa1997/SiteTest, branch `main`, build command `npm run build`, deploy command `npx wrangler deploy`). Every push or merge into
`main` therefore builds and publishes the site by itself; nobody has to sign in to Wrangler. Build logs: the Deployments tab of the Worker.
The two commands above still work by hand from a computer signed in to Cloudflare. Checked 29 October 2026: the merge commit
`3dffa3b` carries the check "Workers Builds: phyein-usul" (success), and the live `portfolios/rotor-pendula/` is byte-identical
to the same file in a fresh build. A branch other than `main` gets the same check in red, failing at once: only `main` is set up to
build. So merging into `main` is deploying. Finished work that has been checked against the other sessions' work on `main` and
tested in a real browser is merged without asking (Numa, 3 November 2026; `AGENTS.md`).

**Branch previews are switched off (9 December 2026).** Cloudflare had turned on "Previews" for the Worker: every push to any branch other
than `main` ran `npm run build` and then `npx wrangler preview`, and every one of them failed (PRs 257 to 263 and all transit branches), so each
pull request got a red "Workers Builds: phyein-usul" check and a failure comment from the Cloudflare bot, which GitHub e-mailed to Numa. The build
log said why: `wrangler preview` refuses a configuration with an R2 binding (`RUNS`) unless `wrangler.jsonc` has a `previews` block naming a
preview bucket; and the data-only branches (`film-transit-*`, `fill1024-*`, holding only `transit/` and `.github/`) have no site to build at all,
so a preview of them fails whatever the configuration, and Cloudflare's preview settings filter by path, not by branch. Nobody used the
previews (none ever succeeded). So the Worker's build settings now have `previews_enabled: false` (API: `PATCH
/accounts/{account}/builds/workers/{script_tag}`); production is unchanged: branch `main`, `npm run build`, `npx wrangler deploy`. A branch
or pull request now gets no Cloudflare check and no e-mail. To turn previews back on, first add a `previews` block to `wrangler.jsonc`.

**The stored runs moved to R2 (9 December 2026).** Until then the repository carried 4,740 `.bin` files, 848 MB, under
`public/data/schrodinger-sphere/` (Fig. 14, filed 12 and 13 November), `public/data/resonant-tunnelling/` (Fig. 15, 13 November) and
`public/data/sims/` (the Kaggle line, from 23 November): the only copy, never swept when the rule "data lives in R2" came in on 23 November
(PR 189). That put the repository at 1.02 GB, over GitHub Pages' 1 GB limit, and the Pages deploys began to time out. A GitHub runner copied
every one of them to R2 under the key `data/<path after public/data/>`, each read back whole and compared by SHA-256, and the files left the
repository (tree now about 0.17 GB). The pages did not change: a request for `/data/<path>.bin` finds no asset and reaches the Worker, which
serves it from that R2 key (`worker/r2.js`). The small `.json` indexes, with each file's SHA-256, stay in the repository. Old commits still
hold the files; the history was not rewritten, so open branches and clones keep working.

**A file over 25 MiB fails the whole deploy (9 November 2026).** Merge `bf4edf8` carried `public/simulations/fig13/video/catch-dark.mp4` at 29.0 MB;
Cloudflare serves no asset above 25 MiB, so the deploy did not go out and the live site kept the previous version. `tools/fig13/gift/video_pages.py`
now raises the compression until each video is under 24 MB. Before merging large media: `find public -size +24M` must print nothing.

**When a merge does not build (seen 6 November 2026, again 9 November 2026: merge `ba082de`, the new gift video of Fig. 13, had no "Workers Builds" check while `7b49ec5` before it had one; the next merge started a build).** The merge `395fb42` (Fig. 12, PR #96) got no "Workers Builds: phyein-usul"
check at all, while every push before 09:22 UTC that day had one: Cloudflare never started the build, and phyeinusul.com kept the old page.
Check it with `curl -sS https://api.github.com/repos/Numa1997/SiteTest/commits/<sha>/check-runs | grep -o '"name": "[^"]*"'`: no
"Workers Builds" name means no build started. Then, in the Cloudflare dashboard: Workers & Pages → phyein-usul → Deployments, and start a
build of the latest `main` commit (Retry build / Deploy). If that also does nothing, Settings → Builds shows whether the GitHub connection
is still there; reconnecting it there (Disconnect, then Connect to Numa1997/SiteTest, branch `main`) restores the doorbell. GitHub's side
of it is the Cloudflare app under github.com → Settings → Applications → Installed GitHub Apps, which must have access to SiteTest.

**The same commit on a branch and on `main` (12 November 2026).** Merge `f831bbf` (Fig. 14 shapes and 3D views) was pushed to its branch and to
`main` as one and the same commit. Its "Workers Builds: phyein-usul" check shows failure with start and end in the same second
(22:10:28 UTC): the instant refusal a branch gets, not a build of `main`. `npm run build` and `npx wrangler deploy --dry-run` on that commit pass
(1978 files, none over 24 MB). The live site kept the old page until the next commit on `main` started a real build. Remedy: any new commit on
`main`, or Retry build in the dashboard.

**Addresses (since 31 October 2026).** `wrangler.jsonc` sets `"html_handling": "none"`: Cloudflare serves `x.html` and
`folder/index.html` as they are, the addresses every link of the site uses, with no redirect. Before, it answered each with a 307
to `x` or `folder/`, one round trip on every click ([performance.md](performance.md), change 6). The short addresses, which readers
saw in the address bar and shared from 20 to 31 October, keep working through `public/_redirects`: a 200 rule per page serves
the page there too (`/simulations` → `simulations.html`, `/` → `index.html`, `/ar/` → `ar/index.html`), and a 307 sends `folder`
on to `folder/` and `x/` to `x`, as before. `tools/redirects.py` writes the file from the pages in `public/` (rerun it after
adding, renaming or removing a page; `--check` fails if it is out of date). `node tools/perf/addresses.cjs https://phyeinusul.com dist`
asks for every page at every form of its address and follows every link. GitHub Pages ignores both settings.

Vite copies `public/` unchanged, so `dist/` is the file tree the visitor gets. Checked 20 October 2026: a fresh build of this
repository gives 285 files, every one byte-identical to the files served by the live site. To check the live site by hand:
`curl -sI https://phyeinusul.com/` shows status 200 and the security headers below.

A deploy creates a new Worker version; the previous ones stay listed in the Cloudflare dashboard (Workers → phyein-usul →
Deployments) and one click rolls back. Versions on 20 October 2026, the day of the move: `707205cd…` (first copy), `2523c05b…`
(+ security headers), `d51c2925…` (+ logo), `430df2c8…` (+ note under the logo). Since 21 October every merge into `main` adds one;
the dashboard lists them.

## GitHub Pages

**Switched off since 9 December 2026** (the end of this section's first paragraph says why). What follows is the record of the
time it ran, so its present tense describes that time. GitHub Pages was a setting under Settings → Pages on GitHub, not a file in the repository. It
published `main` at <https://numa1997.github.io/SiteTest/> and republishes it on every push: GitHub's Actions list shows 63
"pages build and deployment" runs on `main`, from 16 January 2026 to the merge `3dffa3b` on 28 October 2026
(`curl -sS "https://api.github.com/repos/Numa1997/SiteTest/actions/runs?per_page=100&event=dynamic"`). On 14 October 2026 Numa
decided "no GitHub Pages", but the switch was never turned off. **Numa's decision, 29 October 2026: keep it on, as a backup copy
of the site that rebuilds on every push to `main`.** **Switched off on 9 December 2026 (Numa's decision):** a deploy of the 1.02 GB tree timed out twice (run 48318845280) and e-mailed "Run failed"; Settings → Pages → Branch is now None, so no Pages run starts any more and the address above no longer serves the backup.

What it serves, measured 29 October 2026: the repository's files as they are, without the Vite build. The address above returns
the root `index.html` byte for byte (status 200, title "Numa Koudsie · Notebook"), but the files that page links to sit under
`public/` in the repository, so `styles/site.css` and `simulations.html` answer 404 there, while
`https://numa1997.github.io/SiteTest/public/simulations.html` answers 200. The backup therefore holds every file, but its home page
shows unstyled and its links do not resolve. Pages ignores `public/_headers`, so the backup carries the meta-tag
security layer below and GitHub's own headers (it sends `Strict-Transport-Security: max-age=31556952`, measured 29 October
2026), but not the framing, nosniff, permissions and opener rules of `_headers`.

**Why it failed, and the fix (3 December 2026).** From 25 November 2026 every "pages build and deployment" run failed and GitHub
e-mailed Numa "Run failed" on each push. GitHub Pages ran Jekyll over the whole repository, and Jekyll reads `{{ ... }}` in any
Markdown file as its own template language: `notes/sims/engine/neon/N-6.md` (added 25 November) quotes a GitHub Actions expression
`${{ (inputs.mode == ...) && format(...) }}` that Jekyll cannot parse, and the build stopped (log of run 47162654659, job
"build": "Liquid Exception ... in notes/sims/engine/neon/N-6.md"). The backup therefore stayed at its 25 November state. The empty
file `.nojekyll` at the root of the repository tells GitHub Pages to publish the files as they are, without Jekyll, so no text in
any note can break it again. Side effect: `.md` files on the backup are served as plain text instead of being turned into HTML.
The repository's files total 1.01 GB (`git ls-tree -r -l HEAD | awk '{s+=$4} END {print s}'`), at GitHub Pages' limit of 1 GB
for a published site; if the backup grows past it, the deploy step will fail for that reason instead.

## Security

Two layers, both in the repository:

1. **The meta tags in every page** (Content-Security-Policy and referrer rule), explained in
   [build-and-deploy.md](build-and-deploy.md#security). They admit the site's own files and nothing else.
2. **Response headers** from [`public/_headers`](../public/_headers), which Cloudflare reads and never serves (asking for
   `/_headers` gives 404). Cloudflare applies this file to static files only
   ([Cloudflare: headers](https://developers.cloudflare.com/workers/static-assets/headers/)); a response that
   `worker/r2.js` makes itself (stored runs, `/rel/`, errors) carries the headers that script sets. They do what a meta tag cannot:

| Header | Value | Effect |
|---|---|---|
| `X-Content-Type-Options` | `nosniff` | The browser uses a file only as the type it is declared to be. |
| `X-Frame-Options` and CSP `frame-ancestors` | `SAMEORIGIN` / `'self'` | No other site can show these pages inside a frame. |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Linked sites learn only that the visit came from phyeinusul.com. |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=(), payment=(), usb=()` | No page can ask for these. |
| `Cross-Origin-Opener-Policy` | `same-origin` | A page opened from elsewhere cannot reach into this one. |
| `Cross-Origin-Embedder-Policy` on `/scripts/stout-worker.js` only (since 18 November 2026; the page `beer-slosh.html` that needed it on itself was deleted, its addresses forward to `guinness-kaggle` by `_redirects`) | `require-corp` | With the opener policy above, the page is cross-origin isolated, so the browser lets Fig. 12 share memory with worker threads ([fig12-beer-slosh.md](simulations/fig12-beer-slosh.md)). The page loads nothing from other origins. |
| CSP `object-src`, `base-uri`, `form-action` | `'none'`, `'self'`, `'self'` | No plugins, no hijacked base address, no form posting elsewhere. |
| `Strict-Transport-Security` | `max-age=31536000` | Browsers use https only, for a year. |
| `Cache-Control` on `*.woff2` only (since 31 October 2026) | `public, max-age=31536000, immutable` | A font file is kept for a year without asking again; it never changes under its name, so a changed face needs a new file name. Every other file keeps Cloudflare's default, asked again on every visit ([performance.md](performance.md)). |

Checked 20 October 2026 on the live site with `curl -sI`, and in headless Chromium on all 15 pages: no errors.

What protects the site most is outside the code: a visitor only receives copies of the files and cannot write back. The site
changes only through the Cloudflare account (deploy) or this repository (source), so both accounts and their e-mail need two-step
sign-in. DDoS protection is included in every Cloudflare plan.

## What came with the move to Cloudflare (20 October 2026)

- `public/images/phyein-usul-mark.svg`: the logo (a fractal source; roots fading to the left, branches growing more irregular to the
  right; wine `#7a1f2b` and `#4d0f18`). Above the name on the home page (217 × 120) with the note "Phyein Usul · φύειν أصول, roots
  that grow. A personal website and an archive: my work, notes and simulations kept in one place, the older pieces beside what grew
  from them."; in the top bar of `simulations.html`, `portfolios.html` and the ten simulation pages (87 × 48), linking home.
- `public/_headers`: the security headers above.
- `wrangler.jsonc`: the Cloudflare configuration.

## Known limits

- The four portfolio pages are generated from their sources in `portfolios-src/` ([portfolios.md](portfolios.md)). They have no backend and no Saved
  runs, and carry no logo.
- The browser tab title and the home page heading still read "Numa Koudsie"; the site's name appears in the logo and the note.
