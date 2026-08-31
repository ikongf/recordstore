# Virtual Record Store — Product Vision

## North Star

> **Make discovering music feel fun again.**

Build a digital record store that recreates the pleasure of browsing physical records: wandering, curiosity, serendipity, visual discovery, human recommendations, and the feeling of finding something you didn't know you wanted.

This is **not Spotify with a retro skin**.

It should feel like a real place that happens to exist on the internet.

The user should think:

> *"I found this weird little record store on the internet."*

—not:

> *"This is an AI music recommendation app."*

---

# 1. The Core Experience

The experience is deliberately **analog in spirit and digital in capability**.

A user enters a store, chooses an aisle, wanders, browses records in physical-looking bins, pulls out an album, flips it over, examines the artwork and liner information, listens to a sample where permitted, and follows unexpected connections into other parts of the store.

The technology should disappear into the experience.

### Fundamental loop

**Wander → Browse → Pull out → Flip → Discover → Listen → Follow a rabbit hole → Wander some more**

The objective is not maximum efficiency.

The objective is **curiosity**.

---

# 2. What This Is Not

Do not build:

- a Spotify clone
- a conventional music database
- a review site
- an album-ranking site
- an infinite recommendation feed
- a mobile-first card grid
- an e-commerce site
- a generic AI music app
- a conventional dashboard
- a website that merely applies "retro" colors and textures to modern UI

If the experience could be mistaken for Spotify, Apple Music, Bandcamp, Pinterest, or a conventional music discovery site, it has missed the vision.

---

# 3. Discovery Over Hits

The store is curated for **discovery**, not popularity.

It should contain enough familiar music to establish trust, but its primary reward should be finding things the visitor did not already know.

A good bin should contain:

- recognizable anchors
- interesting discoveries
- genuine wild cards
- different eras
- different cultures
- different musical traditions
- different visual languages

The goal is the reaction:

> "I know that one."

> "I've heard of that."

> "What's that?"

> "Holy shit, I love this."

**Obscure does not automatically mean interesting.**

The store should not feel like a collector showing off obscure records. It should feel like a knowledgeable clerk helping someone discover something wonderful.

---

# 4. The First Crate

The first prototype crate contains these 12 albums:

1. **Fela Kuti — _Zombie_ (1976)**
2. **Nina Simone — _Pastel Blues_ (1965)**
3. **Kraftwerk — _The Man-Machine_ (1978)**
4. **Kate Bush — _Hounds of Love_ (1985)**
5. **A Tribe Called Quest — _The Low End Theory_ (1991)**
6. **Björk — _Homogenic_ (1997)**
7. **J Dilla — _Donuts_ (2006)**
8. **M.I.A. — _Kala_ (2007)**
9. **Burial — _Untrue_ (2007)**
10. **Kendrick Lamar — _To Pimp a Butterfly_ (2015)**
11. **Rosalía — _El Mal Querer_ (2018)**
12. **Rina Sawayama — _SAWAYAMA_ (2020)**

This is not intended to be a list of the 12 "best" albums.

It is a **discovery crate**.

The albums were selected to create multiple pathways through music history and culture:

- African music
- Black American musical traditions
- jazz
- blues
- funk
- electronic music
- hip-hop
- experimental music
- art pop
- Latin music
- contemporary pop
- global musical exchange
- production and sampling
- club music
- modern genre collision

The crate deliberately spans approximately six decades and should feel like a living record store rather than a historical museum.

Each album should function as a **node in a larger discovery graph**.

The user should be able to imagine:

> Kraftwerk → electronic music → techno → contemporary electronic music

or:

> Nina Simone → jazz/blues/gospel → hip-hop sampling → contemporary Black music

or:

> Fela Kuti → Afrobeat → funk → global dance music → contemporary artists

The connections do not need to be explicitly displayed at first.

They should emerge through browsing, listening, notes, and future aisles.

---

# 5. Album Eligibility

The store is curated.

It does **not** attempt to contain every album.

For the initial store:

- the album must have had a genuine physical vinyl release
- digital-only releases are excluded
- the album should have strong physical-album artwork
- front-cover artwork must be available at sufficient resolution for a large-screen experience
- metadata should be obtainable from a reliable source
- artwork and metadata sources must be appropriate for the intended use

The fact that an album is famous is not sufficient.

The fact that an album is obscure is not sufficient.

**It has to be interesting to browse.**

---

# 6. The Record Is an Object

An album is not a database row or a card.

It is a physical-feeling object.

The user should be able to:

- browse through records
- pull one forward
- examine the front cover
- flip it over
- inspect the back cover
- read liner information
- see track listings and credits
- listen to a permitted preview or follow the album/track to a streaming service
- put the record back
- continue browsing

The physical metaphor should be convincing without becoming tedious.

We want the **illusion of physical space without physical-space friction**.

Known destinations can be reached quickly.

Browsing should remain exploratory.

---

# 7. Physical Navigation

The store is a large visual environment rather than a collection of pages.

## Level 1 — The Store

The visitor sees a physical-looking record store with:

- aisles
- bins
- walls
- displays
- signage
- staff picks
- new arrivals
- unusual sections
- visual depth

A lightweight 2.5D or similarly convincing spatial approach is preferred over unnecessary 3D complexity.

The store should feel like a place.

## Level 2 — The Aisle

Entering an aisle changes the scale and perspective.

The user sees rows of records in bins and can browse horizontally.

Aisles can represent conventional genres, but they should also represent:

- moods
- scenes
- places
- eras
- cultural connections
- human taste

Examples:

- Jazz
- 1994
- Tokyo
- Brazilian
- After Midnight
- Sunday Morning
- Dance Floor
- Beautifully Depressing
- Weird Stuff
- Records the Clerk Loves
- DJ's Secret Bin

Aisle names should create curiosity.

---

# 8. The Rabbit-Hole Mechanic

Connections between albums should feel physical rather than algorithmic.

Instead of:

> "Because you listened to X, we recommend Y."

Prefer:

> **"If you like this, go two aisles over."**

A handwritten note, liner note, musical connection, artist connection, visual cue, or physical placement can lead the visitor somewhere else in the store.

A hyperlink becomes a **physical invitation to wander**.

The store should contain secrets and unexpected connections.

---

# 9. Human Notes

Users and curators can eventually leave tiny handwritten-looking notes attached to albums.

These are **not reviews**.

Examples:

> "Side B. Track 3."

> "Play this loud."

> "I bought this because of the cover. Stayed for the drums."

> "Found this at a shop in Osaka."

> "If you like this, go two bins over."

> "Don't judge this one by the first track."

Notes should initially be limited to approximately **140 characters**, with a visual presentation equivalent to a small handwritten note.

The constraint is intentional.

A note is a **human breadcrumb**, not an essay.

No star ratings.

No conventional review scores.

---

# 10. Aisles as Curation

Eventually, users should be able to create their own aisles.

An aisle can be a tiny expression of taste:

> "Records that sound expensive"

> "Women who should be much more famous"

> "The weird record your dad owns"

> "For when you miss a city you've never lived in"

The store should accumulate human taste over time.

---

# 11. Large-Screen First

The primary experience is a large-screen website.

A 13-inch laptop should work well.

A 27-inch monitor should feel fantastic.

The available screen real estate should become part of the experience.

Large screens allow:

- spatial browsing
- large album artwork
- multiple physical objects in view
- immersive aisles
- large liner-note displays
- visual atmosphere

This should **not** be constrained to a phone-sized viewport.

---

# 12. Mobile Is the Shop Window

Mobile is deliberately a **peek**, not the complete experience.

A phone can show:

- a record
- a note
- a glimpse of an aisle
- a small browsing interaction
- a way to share something

But it should invite the visitor into the full experience.

Possible language:

> **"The store is better on a bigger screen."**

The mobile experience is the **shop window, not the shop**.

---

# 13. Music and Audio

Audio should enhance browsing rather than turn the site into a streaming service.

Potentially:

- play a short permitted preview
- show a small physical-looking listening control
- link to Spotify or another streaming service
- allow the user to continue listening externally

The listening experience should remain secondary to browsing.

Do not recreate Spotify's player interface.

Spotify's Web API can provide album metadata, artwork URLs, and links to the Spotify album; however, Spotify requires its visual content to remain in its original form and requires attribution/link-back.

Therefore, Spotify should be treated as **one music-data/listening integration**, not necessarily the canonical artwork archive.

---

# 14. Artwork and Data Architecture

Treat these as separate concerns:

**Music metadata**

→ MusicBrainz / Spotify / other appropriate APIs

**Album artwork**

→ Cover Art Archive or another appropriately licensed source

**Audio**

→ Spotify or another permitted playback mechanism

The Cover Art Archive provides release artwork through an API, including designated front/back artwork and thumbnails up to 1200px. This is particularly useful for the physical-record metaphor because the API can provide both front and back images where available.

The application should not assume every release has perfect artwork.

If a candidate album does not have suitable artwork at sufficient resolution, **choose another album**.

Artwork quality is part of product quality.

---

# 15. Visual Design

The experience should be **visual first**.

Important visual materials include:

- album covers
- record sleeves
- record spines
- shelves
- bins
- paper
- handwritten notes
- labels
- stickers
- imperfect typography
- subtle physical texture

Avoid "retro website" clichés:

- excessive VHS effects
- fake glitches
- neon nostalgia
- gratuitous grain
- overly obvious 1980s filters

The nostalgia should feel **authentic and warm**, not like a modern designer pretending to be in 1987.

---

# 16. Nostalgia

The store should work for two audiences:

1. People who actually browsed record stores in the 1980s/1990s.
2. Younger people who never experienced that world but can imagine what it felt like.

The experience should not require nostalgia to work.

Someone who remembers flipping through vinyl should recognize the feeling.

Someone born later should think:

> **"Oh. This is why people loved doing that."**

---

# 17. Serendipity

Serendipity is a first-class feature.

Do not optimize every recommendation for maximum predicted relevance.

Sometimes show:

- an obscure album
- an unexpected genre connection
- a forgotten artist
- a geographically distant scene
- an unusual aisle
- a strange handwritten note
- something the visitor probably would not have searched for

The goal is not:

> **"What are you most likely to click?"**

The goal is:

> **"What might you be delighted that you found?"**

---

# 18. The Store Should Feel Alive

Over time:

- new records appear
- staff picks change
- users leave notes
- new aisles emerge
- records move between displays
- unexpected connections appear

The store should accumulate culture.

It should feel like a place people have been visiting.

---

# 19. First User Story — The First Bin

## Goal

Prove that the fundamental physical browsing interaction is compelling before building the entire store.

## User Story

> **As a visitor, I want to browse a physical-looking record bin so that I can discover music by wandering and flipping through records rather than scrolling through a conventional list.**

## Initial Contents

Build **one virtual record bin containing these 12 real albums**:

1. Fela Kuti — _Zombie_
2. Nina Simone — _Pastel Blues_
3. Kraftwerk — _The Man-Machine_
4. Kate Bush — _Hounds of Love_
5. A Tribe Called Quest — _The Low End Theory_
6. Björk — _Homogenic_
7. J Dilla — _Donuts_
8. M.I.A. — _Kala_
9. Burial — _Untrue_
10. Kendrick Lamar — _To Pimp a Butterfly_
11. Rosalía — _El Mal Querer_
12. Rina Sawayama — _SAWAYAMA_

These are intentionally selected to maximize **discovery pathways, cultural diversity, historical breadth, visual variety, and rabbit-hole potential**.

They are not ranked.

They are not presented as the "12 best albums."

They are the first **12 invitations to wander**.

## Acceptance Criteria

The user can:

- horizontally browse/flick through the records
- see records partially overlapping like physical sleeves in a bin
- pull a record forward by clicking/dragging
- select a record
- see a large front-cover view
- flip the record
- see the back cover where available
- inspect basic liner/metadata information
- return the record to the bin
- continue browsing

### Critical interaction requirement

**Do not implement the bin as a conventional card carousel or 3-column album grid.**

The interaction should communicate:

> **"I am flipping through records."**

not:

> **"I am scrolling through album cards."**

### Visual test

The prototype should look and feel good on at least a **13-inch laptop screen** and should become more immersive on a larger desktop display.

### Emotional test

After interacting with the prototype, ask:

> **"Would I keep flipping through these records even if I wasn't looking for a particular album?"**

That is the real success criterion.

---

# 20. Development Philosophy

Build the smallest convincing piece of the experience first.

Do not build the entire store before proving that the basic browsing interaction feels good.

For each major interaction:

1. Identify its physical-world analogue.
2. Build the simplest convincing digital version.
3. Run it in a browser.
4. Look at the actual visual result.
5. Iterate on composition, scale, movement, texture, and interaction.
6. Only then generalize it into reusable components.

## Most Important Agent Instruction

**Do not build a generic React music application and decorate it with record-store imagery.**

Build a record store that happens to be implemented with modern web technology.

If something feels more like Spotify, Apple Music, Bandcamp, Pinterest, or a SaaS dashboard than a physical record store, reconsider the interaction.

---

# 21. Long-Term Possibilities

These are deliberately not commitments:

- virtual record-store neighborhoods
- DJ-curated aisles
- musician-curated aisles
- city-specific scenes
- historical stores
- 1978 / 1987 / 1995 browsing
- visual music maps
- listening booths
- community-created aisles
- mystery bins
- digital liner-note exhibitions
- connections between music, film, fashion, and visual culture
- AI-assisted curation

The project does not need to become any of these.

---

# 22. Guiding Principle

> **Don't optimize the browsing away.**

Spotify is excellent at getting a person from:

**"I want music" → "here is music."**

This project should create:

**"I wonder what's over there." → "What's this?" → "Oh, I love this."**

The journey is the product.