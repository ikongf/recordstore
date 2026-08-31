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

**North Star (clarified 2026-08-27):** Build a **niche trend aggregator and content discovery engine** that detects what specific communities (geolocation, subculture, interest group) are actually wearing/doing/watching—then synthesizes that into publishable content (blog posts, feeds, social captions). Example: detect emerging silhouettes/colors/materials in Tokyo, Paris, Milan, Brooklyn street style separately, publish curated feeds per city. This is *not* a generic trend detector for general audiences (Google Trends competitor) — it's a specialized signal aggregator for content creators, style insiders, investors, etc. Durable value is the data/pipeline and publishable insights, not exposed model access.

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
- My assessment of the day-1 snapshot (2026-08-27): flagged as a possible bust, or at least needing refinement. "Dolly Parton" was just a news-death spike (one-off, not an accelerating trend), and "hair"/"beauty" are generic evergreen category nouns the stopword list doesn't filter.

## Session Notes (2026-08-27 afternoon)

**Problem discussion:** v0's RSS feeds are mixed (not geolocation-specific) and detector emits generic noise ("hair", "beauty") + one-off news spikes ("Dolly Parton"). Day 1 looked like a bust until clarifying the actual north star.

**Key clarification:** This isn't a "spot trends faster than Google Trends" tool. It's a **content aggregator** for niche communities — detecting what's emerging in Tokyo vs. Paris vs. Milan vs. Brooklyn separately, synthesizing into publishable insights. Applications: content feeds, blog posts, newsletters, investment signals, retail scouting, etc. (TBD by use case).

**Refined roadmap (see `research/product-vision.md` for full details):**
- **Phase 1 (This week):** Clean detector for fashion. Extend stopword list (filter generic category nouns), add multi-day acceleration filter (reduce one-off news spikes). Goal: detector is usable.
- **Phase 2 (2-3 weeks):** Validate signal in fashion. Run daily, accumulate 10-14 days of history, build semantic grouping layer (silhouette families, materials, etc.). Goal: weekly output feels genuinely interesting.
- **Phase 3 (Following week):** Generalize. Add second domain connector (music, sports, finance, other). Run detector with zero/minimal tuning. Goal: prove engine is portable.
- **Phase 4+ (TBD):** Pick product form (newsletter, blog, API, feed, app, other), set up publishing pipeline.

**Next steps:** Start Phase 1 — extend stopword list and add multi-day acceleration filter. No code written yet; just strategy and documentation. Separate plan: later, rebuild same pipeline with GitHub Copilot Free for comparison.

## Session Notes (2026-08-28 FPL experiment)

- Added an FPL experiment alongside the fashion pipeline. `fpl_main.py` reuses the connector, n-gram detector, SQLite storage, and reporter layers with a 7-day baseline, 2-day history gate, minimum count 2, and 2.5x ratio threshold.
- Added `FPLNewsConnector` in `connectors/reddit.py` after Reddit's unauthenticated API returned 403. The connector can fetch `premierleague.com/en/news` without auth, but the static HTML contains navigation headings rather than dynamically rendered article content.
- The first FPL run on 2026-08-28 completed ingestion: 6 extracted items and 20 stored terms. The terms were menu labels such as `latest news`, `fantasy premier`, `clubs`, and `media releases`; no player, injury, chip, or strategy signal was found. Spike detection correctly skipped because there were 0 prior history days.
- Findings are recorded in `reports/fpl/2026-08-28-findings.md`. There is no early Bench Boost finding yet; the data source must be fixed before interpreting FPL patterns.
- Current FPL blocker: replace or improve the PL news source (static FPL source, usable API, or JavaScript rendering). Keep the implementation simple and avoid treating navigation labels as evidence.

## Session Notes (2026-08-28 Product Hunt experiment)

- Pivoted the second side quest from FPL to Product Hunt after the PL connector's JavaScript parsing failure.
- Confirmed the Product Hunt GraphQL token works with one small request. Added `ProductHuntConnector` and `producthunt_main.py`; each manual run makes one request for 20 recent posts, prints only `name`, `tagline`, `votes`, `url`, and `launch_date`, and saves a dated JSON snapshot under `data/producthunt/`.
- The first snapshot showed a broad AI-agent theme across products. This is a cross-sectional observation, not yet a useful trend finding. Do not spend LLM credits analyzing it until 3-5 daily snapshots exist.
- Plan: rerun manually once per day or so for 3-5 days, avoiding rapid calls, pagination, retries, and unnecessary API usage. Then compare repeated and newly accelerating terms, vote changes, and whether taglines contain enough signal beyond broad categories.

another note:
something like this might be the pattern for our engine:
MONITOR
  ↓
Sources
  ↓
Ingestion
  ↓
Normalization
  ↓
Entity / topic extraction
  ↓
Deduplication + clustering
  ↓
Time-series aggregation
  ↓
Anomaly / velocity detection
  ↓
Trend scoring
  ↓
Evidence collection
  ↓
EVENT
  ↓
IFTTT TYPE ACTION such as publishing somewhere

## Session Notes (2026-08-30 Personal Topic Monitor)

- The product is now framed as one shared information pipeline with two outputs: **Monitor mode** answers "What happened that matters to me?" in a daily digest; **Trend Radar mode** answers "What is changing over time?" from the same retained evidence.
- Architecture rule: ingest once, cache raw source data locally, normalize/deduplicate/tag it, then reuse the topic corpus for relevance filtering, clustering, monitor digests, and historical trend analysis. Trend detection should not need additional crawling or API calls.
- Topic-specific concerns belong in reusable topic profiles: included and excluded concepts, priority themes, geography, source preferences, relevance questions, and digest preferences. Connectors, caching, normalization, deduplication, classification outcomes, clustering, and reporting remain shared platform capabilities.
- First monitor epic: **Data Center Monitor**. The immediate next task is a small source-access check, starting with one specialist RSS/API source, before implementation. Preserve raw cache records before any later LLM relevance pass.