# Trend Radar — Product Vision

**Last updated:** 2026-08-27

## North Star

Build an early-signal detection engine that continuously monitors niche communities and detects meaningful changes before they become obvious to mainstream audiences.


First domain: Fashion
First experiment: Tokyo / Paris / Milan / Brooklyn
First output: Trend Radar
First test: Can it detect meaningful changes earlier than conventional discovery?

Fashion:
Build a **niche trend aggregator and content discovery engine** that detects what specific communities (geolocation, subculture, interest group) are actually wearing/doing/watching—then synthesizes that into publishable content (blog posts, feeds, social captions).

Example: Aggregate street style and fashion blog posts from Tokyo, Paris, Milan, Brooklyn. Detect emerging silhouettes/colors/materials across each city. Publish curated feeds showing what's emerging where, why it matters.

**Not:** A generic trend detector for general audiences (Google Trends competitor).  
**Is:** A specialized signal aggregator for content creators, style insiders, investment analysts, etc.

## Why This Matters

- Niche communities move faster than mainstream coverage
- Current tools (Google Trends, Twitter trending, fashion blogs) are either too broad, too noisy, or require manual reading
- Early-stage trends are valuable for: content creation, investment/retail decisions, cultural insight
- The *data/pipeline* is the durable asset, not the LLM wrapper

## Unified Monitor + Trend Product

Trend Radar is one mode of a broader personal-topic-monitor product. Both modes share a source-aware, locally cached corpus:

```text
topic profile + sources
	-> fetch and cache raw items
	-> normalize, deduplicate, classify, and cluster
	-> retained topic corpus
		-> Monitor: "What happened?"
		-> Trend Radar: "What is changing?"
```

Monitor mode can surface an important one-off event, while Trend Radar requires enough history to establish recurrence or acceleration. The same cached records support both outputs; a later trend-analysis pass should not require additional web crawling or API calls.

Topics configure their own concepts, exclusions, priority themes, geography, source choices, and relevance questions. The collection, cache, normalization, deduplication, classification, clustering, and reporting layers are reusable across domains.

## V0 Critique

V0 (fashion/beauty, 3 mixed RSS feeds) proved the **pipeline** works end-to-end, but was too generic:
- RSS sources: not geolocation-specific → can't say "what Tokyo is wearing"
- Detector: open n-grams → generic noise ("hair", "beauty") not specific signals ("oversized", "cargos", "Prada")
- Reporter: template only → not publishable content, just metrics
- No synthesis: spike detected, but not "why" or "so what?"

## What v1+ Needs

### 1. Geolocation-Distinct Connectors
- Swap generic RSS for city-specific sources: Tokyo street style blogs, Paris fashion sites, Milan catwalks, Brooklyn hypebeast/indie fashion sites
- Goal: detect what's emerging *per city*, not global averages

### 2. Semantic Grouping Layer
- Cluster raw spikes into meaningful categories: silhouettes (oversized, cropped, A-line), colors, materials, price tiers, designer names
- Map synonyms/related terms (e.g., "big", "oversized", "relaxed fit" → silhouette family)
- Filter out generic category nouns ("hair", "beauty") that pollute signal

### 3. Synthesis + Context (LLM)
- Turn detected clusters into narrative: "Oversized blazers spiking in Milan + Paris. Designer collection release or street-style rebellion? Worn by fashion industry, not yet mainstream."
- Answer: Why now? Who's driving it? What's the vibe? (Sustainability angle? Comfort? Gender-norm push?)
- Cost: LLM call per cluster (not per term)

### 4. Publishing-Ready Output
- Structured feed of blog posts, captions, newsletter content
- Attribute to city/source/community
- Actionable for content creators, brand scouts, retail buyers

### 5. Generalization Test
- Pick a second domain (music emerging in scenes, investment sentiment in communities, sports tactics, etc.)
- Same engine, different connectors
- Prove it's not fashion-specific

## Roadmap (Phases)

### Phase 1 (This week): Clean Detector for Fashion
- Extend stopword list to filter generic category nouns
- Add multi-day acceleration filter (reduce one-off news spikes)
- Goal: detector is clean enough to spot real fashion velocity

### Phase 2 (2-3 weeks): Validate Signal in Fashion
- Run daily, accumulate 10-14 days of history
- Watch for real spikes that feel right + false positives
- Build semantic grouping layer (silhouette families, materials, etc.)
- Goal: confident you can publish weekly "what's emerging in Tokyo/Paris/Milan/Brooklyn"

### Phase 3 (Following week): Generalize
- Add second domain connector (music, sports, or investment sentiment)
- Run detector with zero/minimal tuning
- Goal: prove engine is generalizable, not fashion-specific

### Phase 4+ (TBD): Product Form
- Decide: newsletter, blog, API, feed, app, other
- Set up publishing pipeline (automation or semi-manual)
- Test with early users if applicable

## Open Questions

1. What sources for each city are available + distinct from each other? (Need research per city)
2. How fine-grained should semantic clustering be? (Silhouettes only, or also mood/aesthetic?)
3. Who are the early users? (Fashion insiders, retail buyers, content creators, or internal use only?)
4. Which second domain to test? (Music, sports, finance, culture, other?)

## Success Criteria

- **Phase 1:** Detector runs clean, no "Dolly Parton" style one-offs
- **Phase 2:** Weekly output feels genuinely interesting (would you publish it?)
- **Phase 3:** Second domain shows real signal with minimal re-tuning
- **Phase 4+:** Identified one viable application (content feed, tool for others, etc.)