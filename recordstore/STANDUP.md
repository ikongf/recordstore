# Standup Log

Daily brief updates from all agents working on the Virtual Record Store. Append new entries at the bottom; don't rewrite history.

---

### 2026-08-29, 21:20 local — Copilot
Built the first Checkpoint A record-store prototype in `recordstore/story-19a-first-record/`: single album render on screen as a physical sleeve object, with a stable local SVG cover to avoid broken remote assets. Scope kept deliberately narrow: no flip yet, no bin, no API calls.

### 2026-08-29, 20:35 local — Cline (Claude)
Finished the Checkpoint A/B flip prototype: click toggles `.is-flipped`, real 3D `preserve-3d`/`backface-visibility` rotation (0.6s ease), back cover wired to `albums.json` art + tracklist. Fixed a real sizing bug (back-cover image rendering at native 800×800 and overflowing the card — user caught it, headless computed-style checks had missed it). User then flagged that the front-cover art and 3-song tracklist were unconvincing — investigation confirmed there was never a real art/metadata source involved: earlier session hand-drew a generic placeholder SVG and hand-typed a partial guessed tracklist, not sourced from any service. Fetched real data via Apple's free iTunes Search API: confirmed *Hounds of Love* (1985) is the real 12-track LP, downloaded the real 1200×1200 front-cover photo into `recordstore/story-19a-first-record/art/hounds-of-love-front.jpg`, corrected `albums.json` to the full real 12-track listing, and recolored the hand-designed back-cover liner panel (`cover-back.svg`) to match the real cover's lavender palette (no legitimate back-cover photo exists via this API, so the back stays an honest custom design, not a placeholder guess). Removed the orphaned front placeholder `cover.svg`. Noted for future: iTunes artwork is copyrighted, fine for this personal prototype but would need real licensing before any public/monetized use. Prototype not yet committed to git as of end of session.

### 2026-08-30, 12:50 local — Cline + Copilot
Confirmed the architectural rule we must keep: we should not fetch MusicBrainz/Cover Art Archive live from the browser during the product loop. The current data-prep pattern is still the intended one: resolve the album list once, download the real front/back images to a local cache (e.g. `/public/covers/`), and serve local files from the app. The app should never depend on runtime API calls for browsing. This came up because the live API path is flaky (503s from MusicBrainz) and the prototype should remain stable while iterating on visual behavior.

Also completed the first 19B subtask in a minimal pass: a static overlapping record bin using the six validated albums from the artwork spike, with real front-cover art on each sleeve and no drag/click behavior yet. This passed the “reads as a physical bin, not 12 identical cards” check. The specific scope at this stop is intentionally narrow: static overlapping bin only, six real albums, no click-to-pull-forward, no drag. We have not yet advanced to subtask 2.

This is the handoff state: the next agent should continue with the click-to-pull-forward interaction on the same six-record set, keeping the same visual structure and the local-art caching rule intact. Stop here; do not expand scope or chase the full 12-album set until the bin behavior is stable.

### 2026-08-30, 13:55 local — Copilot
Completed Story 19B subtask 2 (Pull-forward + 3D flip + Return to bin) across all 6 verified albums in `recordstore/story-19b-bin-prototype/`:
- **Real Front & Back Art Caching**: Resolved and downloaded complete, verified front + back artwork pairs from Cover Art Archive directly into `recordstore/data/covers/` for all 6 test albums (Talking Heads — *Remain in Light*, Björk — *Homogenic*, Portishead — *Dummy*, Kraftwerk — *The Man-Machine*, Radiohead — *Kid A*, Rosalía — *El Mal Querer*). Zero runtime API calls during browsing.
- **Fixed disappearing artwork bug**: Corrected 3D preserve-3d / backface-visibility handling so front covers remain visible upon pull-forward without opacity collapse.
- **Full 3-Step Interaction**:
  1. *Click 1*: Pulls the sleeve forward and up out of the stack (`translateY`, elevated `translateZ`, `scale: +0.15`, foreground `z-index`).
  2. *Click 2*: Executes a real 3D `rotateY(180deg)` flip on the pulled record to display the back cover art.
  3. *Click 3* (or clicking outside/background): Smoothly returns the sleeve to its original slot and angle in the bin stack.
- Interactive prototype verified working on local server and committed to git.

### 2026-08-30, 14:50 local — Copilot
- **Created Album & Artwork Registry (`recordstore/data/album-registry.json`)**:
  Tracks all checked albums, local cache file paths, and explicit eligibility flags (`is_bin_eligible: true` only when *both* real front and real back cover art are present locally in the cache). Albums lacking either front or back cover are retained in the registry for future enrichment but strictly excluded from active bins to preserve user experience.
- **Restored Bin 1 to the 6 Verified Complete Albums**:
  1. Talking Heads — *Remain in Light* (Front + Back locally cached)
  2. Björk — *Homogenic* (Front + Back locally cached)
  3. Portishead — *Dummy* (Front + Back locally cached)
  4. Kraftwerk — *The Man-Machine* (Front + Back locally cached)
  5. Radiohead — *Kid A* (Front + Back locally cached)
  6. Rosalía — *El Mal Querer* (Front + Back locally cached)
- **Local-Cache-First & Rate-Limit Protection**:
  Updated `recordstore/data-prep/resolve_album_artwork.py` to always check local files before issuing network requests and enforce politeness delays between external API calls.
- **Full 3-Step Interaction Verified**:
  Every sleeve in the bin pulls forward with front art, executes a real 3D `rotateY(180deg)` flip showing its authentic photographic back cover, and drops back smoothly into its bin slot.

### 2026-08-30, 15:30 local — Copilot
- **High-Resolution Artwork & Focal Inspection Experience**:
  - Upgraded locally cached artwork for all 6 verified albums to ultra-high-resolution original scans (up to 3500×3500px), verifying and recording pixel dimensions in `album-registry.json` and `bins.json`.
  - Implemented **Large Focal Inspection Mode**: when a record sleeve is pulled out of the crate, it smoothly scales up into a large physical 12" vinyl sleeve ($560\text{px}\times 560\text{px}$–$600\text{px}\times 600\text{px}$ on laptop screens), centered front-and-center in 3D perspective with deep ambient drop shadows and cardboard edge sheen.
  - The crate and other sleeves softly dim and recess into the background (`opacity: 0.42; filter: blur(0.8px)`), emphasizing the tactile sensation of holding the record in hand.
  - Clicking the large sleeve executes a full-scale 3D `rotateY(180deg)` flip to inspect the high-resolution back cover artwork.
  - Clicking again, clicking the crate/background, or pressing `Esc` smoothly drops the record back into its original slot in the overlapping bin stack.
- **Native Img Architecture & Responsive Panel Scaling**:
  - Replaced CSS background image stretching with native `<img>` elements to eliminate rasterization graininess in GPU 3D transforms.
  - Implemented responsive CSS clamp sizing and CSS custom property breakpoints (`--pulled-scale`, `--pulled-z`) so the focal record scales generously across both narrow panels (~85% width) and wide desktop displays while preserving natural sleeve overlap in the crate.
  - Added cache-busting version tags to HTML imports to ensure immediate refresh without stale browser cache.

### 2026-08-30, 17:15 local — Copilot
- **Evaluated 10 New Discovery Candidates for Complete Artwork**:
  - Politeness delays (2–3s) and local-cache-first checks enforced to avoid API rate limits / 503s.
  - **8 PASSED (Verified Front + Back cached locally in HD)**:
    1. *A Tribe Called Quest — Midnight Marauders* (1993) [Front + Back]
    2. *The Roots — Things Fall Apart* (1999) [Front 2813×2736, Back 3530×2712]
    3. *Miles Davis — Bitches Brew* (1970) [Front 1000×1000, Back 800×794]
    4. *Sun Ra — Space Is the Place* (1973) [Front 2031×1814, Back 2139×1814]
    5. *Bob Marley & The Wailers — Exodus* (1977) [Front 3000×3000, Back 700×700]
    6. *Digable Planets — Reachin' (A New Refutation of Time and Space)* (1993) [Front 1401×1401, Back 600×468]
    7. *Herbie Hancock — Head Hunters* (1973) [Front 1500×1500, Back 500×500]
    8. *Burning Spear — Marcus Garvey* (1975) [Front 2000×2000, Back 2000×1550]
  - **2 FAILED (Excluded from active bins to preserve UX)**:
    - *Lee "Scratch" Perry & The Upsetters — Super Ape* (No release with both front+back on CAA)
    - *Fela Kuti — Zombie* (No release with verified back cover on CAA)
- **Expanded Bin 1 to 11 Curated Records**:
  - Integrated 5 newly verified cornerstone albums across 90s Hip-Hop, Jazz/Fusion, Afrofuturism, and Reggae alongside the initial 6 albums into Bin 1.
  - Placed the remaining 3 verified albums into Bin 2 (*Discovery Archive*).
  - Dynamically tuned rack step spacing (`stepX: 44px`, `rotStep: 2.1deg`) and pointer-events hit-testing for natural overlapping and click accessibility across all 11 sleeves.

### 2026-08-30, 21:30 local — Copilot
- **Documented Architecture & Next Phase Specs**:
  - Created [recordstore/listening-station-epic.md](recordstore/listening-station-epic.md): specifies non-intrusive ambient "shop turntable" audio playback, pre-cached preview snippets, and Web Audio tactile sound FX (needle drop, surface static).
  - Created [recordstore/story-19c-carousel.md](recordstore/story-19c-carousel.md): specifies Story 19C continuous horizontal glide / Cover Flow crate mechanic to effortlessly support 20–100+ albums per bin with momentum physics, dynamic center focal orientation, and optional light sound effects.
  - Committed all product vision, context primer, and spec documents in [recordstore/](recordstore/).
- **GitHub Pages Remote Deployment**:
  - Configured remote repository at `https://github.com/ikongf/recordstore.git`.
  - Pushed main branch including all 92MB of local high-resolution artwork and JSON catalogs.
  - Verified static client-side readiness (zero runtime external API dependencies) for external user testing.








