# Security and cost protection (since 7 December 2026)

Phyein Usul has no login and no database. Readers can only read files. What an attacker or a careless reader can do:

| Part | What it costs when hit | Protection |
|---|---|---|
| Static pages and files (Worker assets) | Nothing: Cloudflare serves assets free and without limit ([billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)) | None needed |
| `/r2/<key>` (stored runs, [`worker/r2.js`](../worker/r2.js)) | One Worker request and one R2 read each | Flood guard (below); keys limited to four families; GET and HEAD only |
| `/rel/<tag>/<file>` (GitHub release files) | One Worker request each | Flood guard; tag and file name checked |
| R2 bucket `phyein-usul-runs` | | No public `r2.dev` address and no custom domain (checked 7 December 2026): the Worker is the only way in |
| The simulations | They run in the reader's browser from stored data: a reader who breaks one breaks only their own tab | |

## Flood guard

`wrangler.jsonc` binds a Workers rate limiter `FLOOD`: at most **1200 requests a minute from one visitor address** to `/r2/` and
`/rel/`. Beyond it the Worker answers `429` with `retry-after: 60`, before reading R2 or GitHub. Counts are kept per Cloudflare location
and are approximate ([Rate Limiting API](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)).

Why 1200: the heaviest real use measured on the live site (headless Chromium, 7 December 2026) is 112 requests a minute, a reader
jumping both sliders of resonant-tunnelling every 250 ms; momentum-spirographs makes 31 in its busiest 10 s, Double Pendulum 3.
1200 leaves room for a classroom sharing one address. A refused request still counts as one Worker request (0.30 USD per million
beyond the 10 million included), but no R2 read.

Tested locally (`wrangler dev`, limit lowered to 5): the same address gets `429`, another address is still served (`206`), and static
pages keep answering `200`.

## The ceiling on the bill (owner, in the dashboard)

The session token cannot change billing or zone settings. In the Cloudflare dashboard:

1. **Billing → Spend Management**: set the Workers spending limit to 0 USD. Past the included usage, Cloudflare then refuses Worker
   requests (error 1103) instead of charging; static pages stay up ([spending limits](https://developers.cloudflare.com/workers/platform/spend-management/)).
2. A billing notification for usage.
3. Optional: a zone rate-limiting rule on `/r2/*` and `/rel/*`, which stops a flood before the Worker runs and is billed.
