# Story 19a — First Record (today's slice)

Goal for today: one real record, on screen, that flips. Not the bin. Not all 12 albums. Not the live data pipeline.

## Subtasks

1. **Scaffold** — *Copilot*
   Bare HTML/CSS/JS (or minimal React) project, dev server running, empty canvas div. No design decisions here — pure boilerplate, don't spend Cline tokens on it.

2. **Hardcode one album's data** — *Copilot or manual*
   Pick one album (e.g. Kate Bush — Hounds of Love). Manually source front + back cover image URLs. Write a `albums.json` with just this one entry: artist, title, year, front image, back image, 2-3 tracklist lines. Skip MusicBrainz/Cover Art Archive API calls entirely for today.

3. **Static record render** — *Cline/Claude*
   Render the front cover in a correctly-proportioned container with `perspective` set on the parent — this is the foundation the flip depends on, worth Cline's attention. **Checkpoint A (visual):** it looks like a record sitting on screen, not a random `<img>`.

4. **Flip interaction** — *Cline/Claude*
   Click/drag triggers a real `rotateY` 3D flip to the back cover + tracklist. This is the trickiest part and the one most likely to regress into a crossfade if rushed — keep it on Cline, not Copilot. **Checkpoint B (acceptance test for today):** click the record, watch it flip, see the back.

## Explicitly deferred (not today)
- All 12 albums
- Bin browsing/overlap/drag-to-pull
- Live MusicBrainz/Cover Art Archive fetch script
- Anything from Phase 2–3 of the original spec

## Today's acceptance test
"A single record with real cover art renders on screen, and clicking it produces a convincing 3D flip to a back cover with basic info." If that alone would make you want to keep clicking it, the interaction premise is validated — everything else is scaling it up, not re-proving it.
