# Security of Phyein Usul: chat state (7 December 2026)

Aim (Numa): protect the site and the Cloudflare bill from attackers, bots and careless visitors; no sign-in for readers.

Found (read-only, 7 December 2026):
- Static pages: Cloudflare Worker assets, free and unlimited per request. Bots there cost nothing.
- Billable: worker/r2.js under /r2/ (Worker request + R2 read each) and /rel/ (Worker request + GitHub fetch). No rate limit, no edge cache.
- R2 bucket phyein-usul-runs has no public r2.dev or custom domain: the Worker is the only way in.
- Plan: Workers Paid (Numa). The session's Cloudflare token cannot read plan, zone, KV, D1, Pages (Authentication error / empty).
- Measured on the live site: heaviest real use 112 requests/min to /r2/ (resonant-tunnelling, both sliders jumped every 250 ms);
  momentum-spirographs 31 in its busiest 10 s; Double Pendulum 3.

Built (branch branch/relaxed-meitner-hz8o60):
- wrangler.jsonc: ratelimits binding FLOOD, 1200 per 60 s per visitor address.
- worker/r2.js: flooded() check before /r2/ and /rel/; 429 with retry-after 60.

Left for Numa (dashboard, the token cannot): Workers spending limit (Billing > Spend Management); billing alert; optional zone
rate-limiting rule on /r2/* and /rel/* (stops the request before the Worker is billed).

Rules: Numa's constitution in the user preferences (one step per turn, ask before each action, facts/inferences/opinions marked);
CLAUDE.md (commits as Numa Koudsie, no Claude lines; docs must describe the code).
