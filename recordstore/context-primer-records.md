# Virtual Record Store — Context Primer

## Pitch
A digital record store that recreates the pleasure of browsing physical records — wandering, curiosity, serendipity. Not Spotify with a retro skin.

## Guiding principle
> Don't optimize the browsing away. The journey is the product.

## What this is not
- Not a card carousel, grid, feed, or dashboard
- Not a recommendation engine — connections should feel physical ("go two aisles over"), not algorithmic
- Not mobile-first — large screen is primary, mobile is a "shop window" peek

## Current status
- Phase: Story 19 — first bin prototype (12 fixed albums, single bin, no accounts/notes/aisles yet)
- Active spec: see `story-19-first-bin-spec.md` in this folder
- Full vision: see `PRODUCT-VISION.md` in this folder (only open when a decision needs deeper rationale)

## Standing rule for agents
If any interaction starts to feel like a conventional web card/grid instead of a physical object being handled, stop and reread the "what this is not" section above before continuing.

## How I want responses handled
- Be concise and analytically direct. Don't pad explanations.
- If my framing or a requirement is imprecise, say so — don't just proceed on an assumption without flagging it.
- Default to showing/doing over describing what you'd do.
- When editing files, prefer small, reviewable changes over large rewrites unless I ask for a rewrite.

## Standing constraints
- Budget-conscious on API usage — flag anything that looks like it'll be an expensive call before running it.
- This is a learning/comparison environment, not production — no need for enterprise-grade robustness unless the task calls for it.

## Current focus
- the virtual record store