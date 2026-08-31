# First Bin — Build Spec (Revised User Story 19)

## Story
As a visitor, I want to flip through a physical-feeling record bin so I can discover music by browsing, not scrolling a list.

**Scope for this build only:** one bin, 12 fixed albums, no accounts, no notes, no aisles, no recommendations. Pure interaction proof. Everything else in the vision doc is future work — do not reach for it now.

## Non-goals (repeat explicitly so the agent can't drift)
- No carousel library, no card grid, no modal popups
- No live recommendation logic
- No infinite scroll
- Success = "I'd keep flipping even with nothing specific in mind," not feature count

## Data plan (the original story left this implicit — make it explicit)
Do NOT call MusicBrainz / Cover Art Archive live from the browser on every load. Instead:

1. **One-time data-prep script** (Node, run manually, not part of the app runtime):
   - For each of the 12 albums: resolve MusicBrainz release → pull front + back art from Cover Art Archive (largest available, cap 1200px) → pull basic metadata (artist, title, year, tracklist if present).
   - Write everything to a single static `albums.json` + download images into `/public/covers/`.
2. **Eligibility check happens in this script, not at runtime.** If an album lacks a usable front+back image pair, flag it and swap in a backup (keep 2–3 backup candidates on hand from the same discovery-pathway logic in the vision doc).
3. The app itself just reads the static JSON + local images. Zero network calls in the browsing UI. This keeps the UI-iteration loop fast and avoids rate-limit/CORS debugging eating your token budget.

## Interaction mechanics (the part most likely to regress into a card grid — spell it out)
- **Bin:** horizontal row of overlapping sleeves, each with slight random rotation/z-offset so it reads as a physical stack, not aligned cards. Only a sliver of each sleeve's edge is visible unless it's near the browsing focal point.
- **Browse:** horizontal drag/scroll shifts the "focus" position continuously — no discrete snap-to-card behavior.
- **Pull forward:** click/drag a sleeve upward and out of the bin (transform: translateY + scale), not a modal or lightbox.
- **Flip:** real 3D flip on the pulled record (`transform: rotateY`, actual perspective), not a crossfade, to reveal back cover + liner info.
- **Return:** reverse gesture drops it back into its bin slot.
- Depth/weight over decoration: vary rotation and shadow per sleeve; skip hover-lift/scale-up patterns that read as generic web-card affordances.

## Acceptance criteria (testable)
- [ ] All 12 albums render with correct front art, back art, and basic metadata
- [ ] Continuous horizontal browse motion, not paginated/snapped cards
- [ ] Pull-forward and flip use real transform-based motion, not modals or crossfades
- [ ] Record can be returned to the bin and browsing resumes from where it was
- [ ] Holds up on a 13" laptop; more immersive on a larger display
- [ ] Zero runtime API calls — all data/images served from the static build

## Architecture instructions for the agents
- **Stack:** plain HTML/CSS/JS or React — either is fine, but pick whichever gives you the least friction with CSS 3D transforms (`perspective`, `rotateY`, `translateZ`). Don't add a state-management framework for one bin.
- **Structure:**
  - `/data-prep/` — the one-off MusicBrainz + Cover Art Archive script, run once, not shipped
  - `/public/covers/` — cached images
  - `/src/data/albums.json` — static output of data-prep
  - `/src/components/` — build **one Record component in isolation first** (cover → flip → back), get that feeling right, *then* wire up the Bin. This mirrors the vision doc's own "smallest convincing piece first" philosophy — don't build the bin and the flip simultaneously.
- **Phasing (build in this order, pause for review between each):**
  1. Single record, static, flip interaction only — no bin yet
  2. Bin with all 12, browsing + pull-forward, using the same flip component from phase 1
  3. Motion/texture polish (rotation variance, shadow, sleeve stacking feel)
- **Git:** commit after each phase passes its own acceptance check, before moving on — keeps rollback cheap if a phase drifts toward "card grid."
- Consider a `CONTEXT-PRIMER.md` in the repo root with the vision doc's key constraints (Section 2 "what this is not," Section 22 guiding principle) so a fresh agent session doesn't need the whole vision doc re-pasted every time.
