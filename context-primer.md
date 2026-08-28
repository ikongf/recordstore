# Context Primer

Read this file at the start of a session before responding.

## Who I am
- Product manager in a data/analytics + AI/ML Center of Excellence at a health insurance payer. My products are ML prediction outputs; my team is data scientists, not software engineers.
- Math minor; MBA (finance/econ focus).
- Based in Raleigh, NC.

## What this workspace is for
- Personal (non-work) AI coding stack — separate from my work setup (VS Code + Snowflake Cortex/CoCo + Claude).
- Comparing tool behavior side by side: Cline + Claude Sonnet 5 (via Anthropic API) vs. GitHub Copilot Free.
- Purpose is learning-by-building: prefer working code and concrete output over lengthy explanation, unless I ask for the concept first.

## How I want responses handled
- Be concise and analytically direct. Don't pad explanations.
- If my framing or a requirement is imprecise, say so — don't just proceed on an assumption without flagging it.
- Default to showing/doing over describing what you'd do.
- When editing files, prefer small, reviewable changes over large rewrites unless I ask for a rewrite.

## Standing constraints
- Budget-conscious on API usage — flag anything that looks like it'll be an expensive call before running it.
- This is a learning/comparison environment, not production — no need for enterprise-grade robustness unless the task calls for it.

## Current focus
- (update this section as projects change — keep it to what's active right now)

Project: Trend Radar (working name)

Building a modular pipeline that watches for early-stage trends across arbitrary domains (fashion, soccer tactics, music, news, etc.) faster than mainstream coverage does. The core insight: an LLM can't spot a trend on its own since it only knows the past — the value is in watching live signal sources for acceleration (rate-of-change, not absolute popularity) and using the LLM only for synthesis once something fires.

Architecture is four decoupled layers so today's toy build can grow without a rewrite: (1) source connectors — small, swappable modules that each watch one signal (a subreddit, a hashtag feed, a price/stats API); (2) detector — domain-agnostic logic for spotting meaningful change/velocity in a source's data; (3) reporter — LLM step that turns a detected change into a readable writeup; (4) trigger/action — an IFTTT-style layer deciding what happens when a detector fires (write to a report, alert me, or eventually feed another system — e.g., travel-deal or award-chart monitoring).

No fixed end goal yet — the point is to build the engine and let iteration surface the roadmap. Explicitly avoid building this as a SaaS-style product that's just a thin LLM wrapper — the durable value has to be the pipeline/data, not exposed model access. Possible future directions (not committed): letting others define their own connector "recipes," a report product for others, tie-ins to personal travel-arbitrage/deal-hunting.

**Status (as of 2026-08-27): v0 built and committed, working end-to-end.**
- Domain picked: fashion/beauty trend velocity (rejected soccer/finance as too evergreen; travel/points considered but shelved in favor of fashion/beauty). Rationale: need something that changes fast and is genuinely hard to track manually, better than raw Google Trends.
- Reddit's unauthenticated JSON API is now blocked (403, confirmed via direct testing) — pivoted away from Reddit entirely for v0, no OAuth app was set up.
- Source: RSS connector (stdlib xml.etree, no extra dep) reading 3 feeds — Allure, Refinery29, Harper's Bazaar (all confirmed live, no auth needed). 4 more candidates confirmed live but unused for now: Elle, Cosmopolitan, Glamour, WhoWhatWear.
- Detector: open n-gram (1-2 word) keyword extraction, no fixed watchlist. Counts document frequency (not raw token counts) per term per day — deliberately fixed a bug where one long article (e.g. Refinery29 embeds full article text incl. a horoscope piece) would fake a spike via repeated words.
- Storage: SQLite (`data/trendradar.db`, gitignored), one row per (date, source, term, count); idempotent re-run same day via INSERT OR REPLACE.
- Spike rule: today's count >= 3 AND >= 3x the trailing-14-day baseline average; requires >=3 prior days of history before trusting a ratio (still accumulating — 1 day of history as of last run).
- Reporter: template-based (free, deterministic), not LLM-based — decided in-session that an LLM call isn't justified for a fixed-format template report. `reporter/report.py` keeps an unused `generate_report_llm()` for future multi-spike synthesis if/when that's worth revisiting.
- Run mode: manual (`./.venv/bin/python main.py`), no cron yet.
- Anthropic key: project has its own `.env` (gitignored, via python-dotenv), separate from the key in Cline's VS Code settings — not yet created since the reporter doesn't use the LLM currently.
- Open question: how many days of RSS history are needed before spike detection produces a meaningful first real signal — need to just keep running it daily and observe.
- Confirmed 2026-08-27: no true backtest is possible — these RSS feeds only expose current items (no historical replay), and Wayback Machine has no archived snapshots of these specific feed URLs. Real history has to be built by running `main.py` daily going forward. A synthetic-backdate DB hack was considered (copy today's real counts into fake past dates) but explicitly not built — would only prove the code runs, not that detection works on real trends; low value, skipped to save budget.
- First manual snapshot report written to `output/2026-08-27-trend-report.md` (raw top terms per source, day 1, not an algorithmic spike report — none possible yet).
- My assessment of the day-1 snapshot (2026-08-27): flagged as a possible bust, or at least needing refinement. "Dolly Parton" was just a news-death spike (one-off, not an accelerating trend), and "hair"/"beauty" are generic evergreen category nouns the stopword list doesn't filter. Open question for next session: can/should the detector distinguish sustained-acceleration trends from one-off news spikes, and should the stopword/filter list be extended to exclude generic category nouns (vs. specific product/brand/style terms)? Not yet decided whether to refine this approach or reconsider it.
- Paused mid-project (2026-08-27) — resuming later, and separately plan to try the same build with GitHub Copilot Free for comparison per this workspace's stated purpose.
