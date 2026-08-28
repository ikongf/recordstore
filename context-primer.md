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

No fixed end goal yet — the point is to build the engine and let iteration surface the roadmap. First milestone is just one working connector feeding a plain daily/weekly text report to myself, end to end. Explicitly avoid building this as a SaaS-style product that's just a thin LLM wrapper — the durable value has to be the pipeline/data, not exposed model access. Possible future directions (not committed): letting others define their own connector "recipes," a report product for others, tie-ins to personal travel-arbitrage/deal-hunting.
