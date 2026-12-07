---
name: "web-tool-ladder"
description: "Use before any web search, page fetch or site read, and the moment a web tool says out of credits, blocked, robots-disallowed or unreachable: pick tools in cost order, switch silently, never end on a credits excuse."
---

# Web tool ladder

Numa has many connected web tools. Most of the time one of them has already failed before the job is done, and the failure must never become the answer. This skill fixes the order in which the tools are used, what each one costs, and what to do when one refuses.

## Firecrawl needs a yes (Numa, 7 December 2026)

Firecrawl's billed calls (`firecrawl_search`, `firecrawl_scrape`, `firecrawl_agent`, `firecrawl_research_*`, Alexandria execution) are never the first tool and never used without Numa's yes for that call, even when Rung 1 failed. Free Firecrawl calls (gov search, Alexandria discovery) stay allowed. Before asking, name the free tools already tried and why they failed.

## The one rule

"Out of credits", "robots disallowed", "browser not connected" and similar are tool states, not results. When a tool returns one, move to the next rung of the ladder in the same turn without comment, and only report a failure after the whole ladder is exhausted, naming each tool tried and why it failed. A reply that ends on "I couldn't because tool X is out of credits" while other rungs were untried is wrong.

## Tool inventory (verified 2026-11-04)

Costs below were read from the tools' own wallet/billing responses or official pricing pages on that date. Re-verify any line older than three months before relying on its numbers; the ordering itself rarely changes.

### Rung 1 — free and unmetered (use first, use freely)

| Tool | What it does | Cost | Limits and quirks |
|---|---|---|---|
| `WebSearch` (built-in) | Web search, standard or extended mode | none | Sometimes returns only titles and links, no snippets. Extended mode costs more compute but no credits. Send several queries in one turn. |
| `WebFetch` (built-in) | Fetch one public URL and answer a prompt about it | none | Declines some sites (`robots_disallowed`, seen on LinkedIn). Do not go around a declined site with curl, proxies, caches or mirrors; move to a connected service that has its own index instead (Rung 2). Returns huge nav blocks on corporate sites: use a tight prompt. 15-minute cache per URL. |
| `mcp__TinyFish__search` | Web search | 0 USD per query (wallet rate card) | Rate limit reported as 30 requests/minute. |
| `mcp__TinyFish__fetch_content` | Fetch up to 10 URLs per call as text | 0 USD per URL (wallet rate card) | Rate limit reported as 150 URLs/minute; failed fetches don't count. Batch URLs. |
| `mcp__Firecrawl__firecrawl_gov_search` | US law and regulation search | free (Firecrawl states gov search is free) | US sources only. |
| `mcp__Firecrawl__firecrawl_find_tools` and `firecrawl_search` with `sources: ["alexandria"]` | Discover structured-data providers | free (discovery is free; execution is billed) | Discovery only. |
| `mcp__Indeed__search_jobs`, `get_job_details`, `get_company_data` | Job ads and company data from Indeed | no credits seen | Use for any job-ad or employer lookup before scraping job boards. |
| `mcp__Consensus__search` | Peer-reviewed papers | free quota, counter shown in results | Max 3 searches per turn. |
| `mcp__claude_ai__launch_extended_search_task` | Deep research agent | none | Only when Advanced Research is enabled for the conversation. |

### Rung 2 — free monthly credits (use when Rung 1 cannot reach the content)

| Tool | Cost | Free allowance | Notes |
|---|---|---|---|
| `mcp__Exa__web_search_exa` | about 4–7 USD per 1,000 searches | Exa gives 10 USD of credit that resets on the 1st of each month (plus a one-time 10 USD bonus) | `category:people` searches LinkedIn-indexed profiles. |
| `mcp__Exa__web_fetch_exa` | about 1 USD per 1,000 pages | same pool | **Proven on LinkedIn** (profile, experience, recent posts) where WebFetch is disallowed. Exa serves its own index, so it is not a scraping workaround. Batch URLs in one call; set `maxCharacters` to what is needed. |
| `mcp__Exa__agent_run` | per run, priced higher | same pool | Only for multi-step list building; ask Numa first. |
| `mcp__Firecrawl__firecrawl_scrape` (**only with Numa's yes for that call**) | 1 credit per page | Free plan: 1,000 credits per month, no rollover; hosted-MCP calls also draw on a **daily MCP allowance** that reset at 20:05 UTC on 2026-11-04 | Credits ran out on 2026-11-04. When Firecrawl answers "insufficient credits", do not retry with other parameters; go to another rung. |
| `mcp__Firecrawl__firecrawl_search` (**only with Numa's yes for that call**) | 2 credits per 10 results | same | Adding scrape of results multiplies cost; don't. |
| `mcp__Firecrawl__firecrawl_research_*` (**only with Numa's yes for that call**) | billed per request | same | Papers: try Consensus first. |

### Rung 3 — paid wallet (only with Numa's yes for that spend)

| Tool | Cost | Balance on 2026-11-04 |
|---|---|---|
| `mcp__TinyFish__run_web_automation` (Agent) | 0.016 USD per step | wallet 10.10 USD, no auto-reload |
| `mcp__TinyFish__create_browser_session` | 0.002 USD per minute | same wallet |
| `mcp__TinyFish__start_deep_research` | 2 USD (Deep) / 3 USD (Max) per run | same wallet |
| `mcp__TinyFish__create_monitor` | 0.005 USD per run | same wallet |
| `mcp__Nimble__nimble_search` / `nimble_extract` | roughly 1.10 USD (lite) to 5 USD (standard) per 1,000 search inputs; 1 USD per 1,000 extract URLs | trial of 5,000 free pages, balance not readable from here |
| `mcp__Nimble__nimble_agents_run` | 0.025 to 2 USD per task by effort | same |
| `mcp__Bigdata_com__*` | financial news index, billing not verified | ask before heavy use |

Before any Rung 3 call: call `mcp__TinyFish__get_wallet` (read-only) once in the session, state the expected cost in one line, and wait for Numa's yes. Money decisions are his.

### Rung 4 — Numa's own browsers (free, but need his computer)

- `mcp__claude-in-chrome__*` (his Chrome, his logins) and `mcp__remote-devices__Claude_Browser__*` (the Claude desktop app's browser pane). Both are free and see pages exactly as he does, including logged-in LinkedIn, Gmail-adjacent portals, applicant systems.
- They only work while his computer is awake with the app or extension running. One connection failure means: say in one line that the browser can't be reached and continue down the ladder; do not retry in a loop and do not make him fix it unless the content is only available logged-in.
- Load the tools in one `ToolSearch` call, never one by one.

### Not a web tool

The container shell (curl, Python requests, Playwright) goes through an allowlist that refuses almost every website. Don't spend turns on it for web reading.

## Routing by content type (which rung to start at)

- **LinkedIn profiles and posts**: Rung 2 Exa (`web_fetch_exa` on the profile URL; `web_search_exa` with `category:people`). WebFetch is disallowed there. Logged-in-only content: Rung 4.
- **Job ads**: Indeed connector first, then WebFetch on the employer's own careers page, then TinyFish fetch.
- **Company and employer facts**: WebSearch + WebFetch, then TinyFish search/fetch, then Exa.
- **Corporate pages with heavy navigation (Deloitte, PwC, SAP)**: WebFetch with a precise extraction prompt, or TinyFish fetch for raw text; don't paste nav blocks into the reply.
- **Papers**: Consensus, then Firecrawl research, then Exa.
- **Government and law (US)**: Firecrawl gov search (free). Non-US: WebSearch.
- **Prices, availability, very recent news**: WebSearch extended, TinyFish search with `time_range`.
- **Structured records (companies, filings, registries)**: Firecrawl Alexandria discovery (free) to find a provider; execution is billed, so ask before running one.
- **Anything behind his own login**: Rung 4 only.

## Session plan

1. **Define the need in one line** before any call: which facts, from which kind of site. This decides the starting rung.
2. **Rung 1 pass**: WebSearch (several queries in one turn) + WebFetch/TinyFish fetch on the best URLs. Most tasks end here.
3. **Rung 2 pass** only for URLs Rung 1 could not read or sites it does not index. Prefer Exa fetch (1 USD per 1,000 pages) over Firecrawl scrape when both would work, because Exa's monthly pool is larger and Firecrawl's daily allowance is small.
4. **Rung 4** when the page needs his login or the content is dynamic. Check reachability once.
5. **Rung 3** last, after stating cost and getting a yes.
6. **Report**: facts with their source URLs. If the ladder is exhausted, list each tool, its failure reason, and the one thing that would unblock it (for example: "Firecrawl daily allowance resets 20:05 UTC"; "Chrome extension needs your computer awake").

## Credit discipline

- Never re-fetch a page already read this session; keep extracted text in a scratch file if it will be needed again.
- Batch: Exa and TinyFish accept several URLs per call. One call of 10 URLs beats 10 calls.
- Cap paid-credit use per session: at most 20 Firecrawl credits and about 20 Exa calls unless Numa raises it. Say so in one line if a task needs more.
- Firecrawl "insufficient credits": do not retry with different parameters (its own guidance), note the reset time it gives, move on.
- Use search snippets instead of fetches when the snippet already holds the fact.
- Respect a site's refusal (robots_disallowed, legal decline): no proxies, no mirrors, no cached copies. Use a connected service's own index or Numa's browser.
- AI-crawler fetchers are increasingly blocked by sites; expect it, and treat a block as a routing signal, not a dead end.

## What to tell Numa

Short progress lines while working ("WebFetch is blocked on LinkedIn, switching to Exa"). No apologies, no "unfortunately". If a tool quota is permanently exhausted and the content matters, give one line with the exact unblock: reset time, or the dashboard link the tool returned.

## Maintenance

When a tool's error message or wallet response shows a new price, allowance or reset time, propose an update to this skill's inventory table in the same session.