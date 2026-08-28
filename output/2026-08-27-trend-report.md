# Trend Radar — Prototype Report
**Date:** 2026-08-27
**Status:** Day 1 of data collection (no algorithmic spikes yet — see note below)

## Bottom line

The pipeline (RSS fetch → SQLite storage → keyword detector → report) is running
end-to-end and produced zero false alarms, which is what's expected on day 1.
**No trend spikes were detected** because the detector requires at least 3 prior
days of baseline history before it will trust a today-vs-baseline ratio, and
today is the only day of data currently stored. This is by design (avoids
flagging noise as a "trend" before there's anything to compare against), not a
bug or an empty result.

What follows below is **not** an output of the trend-detection algorithm — it's
a manual snapshot of today's raw term frequency per source, included so there's
something concrete to look at from this first run. Treat it as "what these
publications talked about today," not "what's trending."

## Raw snapshot: top terms by source (2026-08-27)

Counts are **document frequency** — number of distinct articles in today's feed
that mention the term at least once (not raw word-occurrence counts).

### Allure (30 articles)
| Term | Articles |
|---|---|
| hair | 10 |
| products | 5 |
| photos | 4 |
| fall | 3 |
| updo | 3 |
| see photos | 3 |
| beauty | 2 |
| best products | 2 |
| color | 2 |

Notable: **updo** and **hair** clustering together — plausibly tied to a single
celebrity-event story (a "'90s updo" piece at a movie premiere) rather than a
broad trend. One data point can't distinguish "one popular article" from "an
emerging trend" — that's exactly the gap the baseline/velocity check is meant
to close once more days of history exist.

### Refinery29 (10 articles)
| Term | Articles |
|---|---|
| fall | 8 |
| love | 9 |
| makes | 9 |

Notable: several of today's top terms here (**goodness, like, see, right,
while, already, also**) are common filler/boilerplate words that slipped past
the stopword filter — likely repeated site furniture (e.g. a recurring
"like... see... goodness" phrase pattern across articles) rather than
meaningful signal. This is a known limitation of the open n-gram approach with
a small stopword list; worth pruning as a next iteration (see below).

### Harper's Bazaar (50 articles)
| Term | Articles |
|---|---|
| dolly / dolly parton / parton | 9 / 6 / 6 |
| fall | 7 |
| look / looks | 7 / 7 |
| star | 5 |
| harry | 4 |
| guide | 4 |
| country | 4 |

Notable: **Dolly Parton** is the clearest concentrated topic in today's data —
appears across 9 separate articles. Whether this is a one-off news cycle (an
interview, anniversary, or event) or the start of a sustained mention pattern
is exactly what tomorrow's data will help distinguish.

## Caveats / what this report is not

- **Not a validated trend signal.** With one day of history, there is no
  statistical basis to call anything "spiking" — every term here could be
  completely normal, average volume for these publications on any given day.
- **Some noise from boilerplate/filler terms** (see Refinery29 above) that the
  current stopword list doesn't catch. Doesn't affect spike detection
  correctness (these terms will recur at a similar rate every day, so their
  baseline-vs-today ratio should stay ~1x and never trigger a spike), but it
  does clutter a raw "top terms" view like this one.
- **Small sample:** 3 sources, ~90 articles total, one snapshot in time.

## Next steps to get a real signal

1. Run `main.py` daily (or more often) for at least 3-4 days to build enough
   baseline history for the spike detector to activate.
2. Once spikes are detected, `reports/YYYY-MM-DD.txt` will contain the
   algorithmic output (term, today's count, baseline average, ratio) — that's
   the actual "trend radar" report, distinct from this manual snapshot.
3. Consider expanding the stopword list or switching to TF‑IDF-style weighting
   to suppress recurring boilerplate phrases.
