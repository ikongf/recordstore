"""Keyword/n-gram extraction and spike detection.

v0 approach (open extraction, per project decision): tokenize raw text
into words, filter stopwords/junk, and count 1-gram and 2-gram
frequency per source per day. This is intentionally simple -- no NLP
libraries -- to keep v0 dependency-light and easy to reason about.
"""

import re
from collections import Counter
from typing import Dict, List, NamedTuple

# Small stopword list covering common English function words plus a
# few filler words common in editorial headlines. Not exhaustive by
# design -- v0 accepts some noise per the "open extraction" decision.
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "of", "to", "in", "on",
    "for", "with", "at", "by", "from", "up", "about", "into", "over",
    "after", "is", "are", "was", "were", "be", "been", "being", "this",
    "that", "these", "those", "it", "its", "your", "you", "we", "our",
    "i", "my", "me", "he", "she", "they", "them", "his", "her", "their",
    "as", "so", "than", "then", "not", "no", "yes", "do", "does", "did",
    "have", "has", "had", "will", "would", "can", "could", "should",
    "just", "how", "what", "why", "when", "where", "who", "which",
    "all", "more", "most", "some", "any", "each", "every", "new",
    "here", "there", "out", "off", "now", "get", "one", "two", "us",
    "s", "t", "re", "ve", "ll", "d", "m", "amp",
}

_WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z'-]*")


class Spike(NamedTuple):
    source: str
    term: str
    today_count: int
    baseline_avg: float
    ratio: float  # today_count / max(baseline_avg, floor)


def tokenize(text: str) -> List[str]:
    words = _WORD_RE.findall(text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def extract_ngram_counts(items: List[str], max_n: int = 2) -> Dict[str, int]:
    """Count how many distinct items (documents) each 1-gram/2-gram
    appears in -- i.e. document frequency, not raw token frequency.

    This matters in practice: a single long article that happens to
    repeat a word many times (e.g. a horoscope piece repeating "moon")
    would otherwise fake a spike on its own. Document frequency
    answers the question we actually care about -- "how many separate
    articles are talking about this?" -- which is the right proxy for
    editorial attention/trend velocity.
    """
    counts: Counter = Counter()
    for text in items:
        words = tokenize(text)
        terms_in_doc = set(words)
        if max_n >= 2:
            bigrams = {f"{words[i]} {words[i+1]}" for i in range(len(words) - 1)}
            terms_in_doc |= bigrams
        counts.update(terms_in_doc)
    return dict(counts)


def detect_spikes(
    today_counts: Dict[str, int],
    baseline_lookup,  # callable: (term) -> float baseline avg
    min_count: int = 3,
    min_ratio: float = 3.0,
    baseline_floor: float = 0.5,
) -> List[Spike]:
    """Flag terms whose today_count is a large multiple of their
    historical baseline. `baseline_lookup` is injected so this function
    stays independent of the storage layer (easier to unit test).

    - min_count: ignore terms that barely appear today (noise floor).
    - baseline_floor: avoids division-by-zero / wild ratios for terms
      with no or near-zero history (a term that appeared once in 14
      days shouldn't be flagged as a 20x spike appearing 3 times).
    """
    spikes = []
    for term, today_count in today_counts.items():
        if today_count < min_count:
            continue
        baseline_avg = baseline_lookup(term)
        ratio = today_count / max(baseline_avg, baseline_floor)
        if ratio >= min_ratio:
            spikes.append(Spike(
                source="",  # filled in by caller, which knows the source
                term=term,
                today_count=today_count,
                baseline_avg=baseline_avg,
                ratio=ratio,
            ))
    spikes.sort(key=lambda s: s.ratio, reverse=True)
    return spikes
