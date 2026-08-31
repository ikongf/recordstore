                    ┌── News APIs / RSS
                    ├── GDELT
Data center ────────┼── Reddit
topic               ├── Bluesky
                    ├── Google News-ish feeds
                    ├── local news
                    └── government/regulatory sources
                              ↓
                         Deduplicate
                              ↓
                     AI relevance filter
                              ↓
                   classify / summarize
                              ↓
                  ┌───────────┴───────────┐
                  │                       │
              "Important"             "Noise"
                  ↓
             Daily digest

Monitor mode vs. Trend radar mode:
                MANY EXTERNAL SOURCES
                       │
          ┌────────────┼────────────┐
          │            │            │
        News         Social       Data/APIs
          │            │            │
          └────────────┼────────────┘
                       ↓
                 INGEST INFORMATION
                       ↓
                  FILTER / SCORE
                       ↓
                CLASSIFY / TAG
                       ↓
                 CLUSTER STORIES
                       ↓
              ┌────────┴─────────┐
              │                  │
        INFORMATION          TRENDS
        "What happened?"     "What's changing?"
              │                  │
              └────────┬─────────┘
                       ↓
                  USER DIGEST

---

# First Epic: Data Center Monitor

## Goal

Deliver a daily, low-noise brief of material data-center developments from sources broader than Google News, tailored to the user's interests.

The monitor answers: "What happened in data centers today that I would probably find interesting, including early weak signals that are not yet trends?"

## MVP Boundary

- One topic: data centers
- Four to six accessible, trusted sources with different perspectives
- Manual daily run
- Raw JSON persistence
- Basic deduplication
- Relevance classification: important, watch, or noise
- One Markdown digest

Defer broad web crawling, social-network ingestion, automatic trend claims, and AI analysis of every collected article.

## Stories

### Story 1: Define Relevant Data Center News

Create a compact topic profile before collecting sources.

Include:

- Hyperscaler builds and capacity expansion
- AI compute, GPU clusters, and cloud infrastructure
- Colocation and data-center operators
- Power procurement, grid interconnection, and transmission constraints
- Water use and cooling
- Local zoning, tax incentives, and community opposition
- Construction, land deals, outages, and supply-chain constraints
- Regulation and government policy

Deprioritize:

- Consumer PCs or generic software releases
- Vague AI commentary with no infrastructure angle
- Recycled press-release coverage without a concrete development

This profile will guide both inexpensive rule-based filtering and a future selective AI relevance filter.

### Story 2: Select Diverse Sources

Start with specialist trade coverage, hyperscaler announcements, energy and grid sources, policy or local reporting, and government or regulatory releases. Favor source diversity over volume.

### Story 3: Ingest and Normalize Articles

Preserve raw source records and normalize title, published time, source, canonical URL, excerpt or article body, source type, and retrieval time.

### Story 4: Deduplicate into Stories

Group duplicate coverage of the same event so the digest presents one story with supporting sources rather than repeated headlines.

### Story 5: Apply a Relevance Filter

Classify candidates as important, watch, or noise. Use deterministic filtering first, then apply AI only to remaining candidates. Preserve the reason or tags for inclusion, such as `grid`, `water`, `AI capacity`, `zoning`, or `hyperscaler`.

### Story 6: Produce a Daily Digest

Include three to seven important developments, a short explanation of why each matters, source links, theme tags, and a small watch list for uncertain but potentially consequential items.

### Story 7: Learn Preferences

Support lightweight feedback such as useful, not useful, more like this, and mute this source or topic. Use that feedback to tune relevance without treating every item as a trend.

## Relationship to Trend Radar

Monitor mode handles "What should I know today?" Trend Radar later uses the same retained, deduplicated records to ask "What is changing over time?" For example, repeated grid constraints, water issues, or AI-facility announcements may become trend candidates only after enough history accumulates.

## Shared Product Architecture

The personal monitor and Trend Radar are two views over one locally retained topic corpus:

```text
topic profile + source registry
      -> fetch and cache raw items
      -> normalize, deduplicate, and tag
      -> retained topic corpus
            -> daily information digest: what happened?
            -> historical trend analysis: what is changing?
```

The product ingests once and reuses the local cache for relevance re-runs, improved clustering, digest generation, and later trend detection. Trend analysis must not require a second round of crawling or API requests.

Reusable platform concerns are topic profiles, source configuration, caching, normalization, deduplication, relevance outcomes, clustering, and reporting. Topic-specific configuration supplies the included and excluded concepts, priority themes, geography, source choices, relevance questions, and digest preferences.