# Epic: Ambient "Listening Station" Audio Experience

## Vision & Philosophy: Inverse Streaming
In traditional streaming applications, the UI is subordinated to transport controls, playlists, and recommendations. In the Virtual Record Store, this relationship is inverted:
- **Browsing, crate digging, and large high-resolution artwork inspection are primary.**
- Audio playback acts as background store ambiance — the shop's listening station or overhead turntable.
- There are no modal audio takeovers, no full-screen media players, and no intrusive popups.
- Playback includes physical sensory cues: a subtle needle drop click, a faint warm vinyl surface crackle, and soft sleeve handling sound FX.

---

## Architecture & Phasing

### Tier 1: Zero-Auth Audio Previews (30–90s Instant Snippets)
- Pre-resolved during the data-prep pipeline (e.g., Apple iTunes search / 7digital / Deezer preview endpoints) and saved in the static JSON catalog (`album-registry.json`, `bins.json`).
- Zero login friction, zero auth hurdles for casual visitors.
- Completely pre-cached / static URL references to obey the zero-runtime-API rule.

### Tier 2: Authenticated Full Streaming (Spotify SDK / Apple MusicKit / Amazon Music)
- Optional account handshake for visitors who want full, uninterrupted album playback.
- Audio continues in the background while the user flips through multiple bins, shelves, and aisles.

### Tier 3: Web Audio Tactile Sound FX Engine
- Synthetic or micro-cached audio cues:
  - **Needle Drop:** Soft mechanical thud/click when music starts.
  - **Surface Crackle:** 1–2 seconds of warm vinyl static lead-in before the track audio swells.
  - **Sleeve Handling:** Gentle cardboard whoosh when sliding a record out of a crate.

---

## UI / UX Requirements (Non-Intrusive)
- **Shop Turntable Widget:** An unobtrusive, minimal physical player pinned quietly in a viewport corner (e.g., spinning mini vinyl, tonearm state, subtle volume/mute).
- **Independent Browsing:** Audio state is decoupled from the current pulled record; pulling or flipping other albums does not stop or disrupt ongoing playback unless explicitly requested.
- **Drop Needle Interaction:** Optional subtle button on the pulled sleeve ("Drop needle on track 1") or autonomous ambient play.

---

## Acceptance Criteria
- [ ] Music playback starts without interrupting or shifting the 3D bin layout
- [ ] Browsing, flipping, and returning sleeves continues smoothly while audio plays
- [ ] Needle drop and vinyl surface crackle audio cues trigger reliably on playback start
- [ ] Zero runtime external metadata API calls; audio preview endpoints pre-resolved in static data
