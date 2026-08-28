"""Reporter: turns a list of detected spikes into a short, readable
plain-text writeup.

v0 uses a deterministic template (no LLM call, no cost, no
variability) rather than an LLM. Decision: synthesizing across
multiple spikes into prose is where an LLM would add real value over
a template, but that's a deliberate future enhancement, not needed to
prove the pipeline end to end. See generate_report_llm() below, kept
but unused for now, for that future path.
"""

import os
from typing import List

from detector.keyword_trend import Spike


def generate_report(spikes: List[Spike]) -> str:
    """Deterministic, free, plain-text report. No external calls."""
    if not spikes:
        raise ValueError("generate_report called with no spikes -- caller should "
                          "skip report generation entirely when there's nothing to report")

    lines = [f"Trend Radar report -- {len(spikes)} spike(s) detected\n"]
    for s in spikes:
        lines.append(
            f"- \"{s.term}\" ({s.source}): {s.today_count} mentions today vs. "
            f"a {s.baseline_avg:.1f} baseline average ({s.ratio:.1f}x increase)"
        )
    return "\n".join(lines)


def generate_report_llm(
    spikes: List[Spike],
    domain: str = "Fashion & Beauty",
    context: str = None
) -> str:
    """LLM-based synthesis across spikes (Anthropic API, real cost).

    Requires ANTHROPIC_API_KEY set in a project-local .env file.
    
    Args:
        spikes: List of detected Spike objects
        domain: Domain name (e.g., "Fashion & Beauty", "Fantasy Premier League")
        context: Optional custom context to guide LLM interpretation
    """
    from anthropic import Anthropic
    from dotenv import load_dotenv

    model = "claude-3-5-haiku-latest"

    load_dotenv()
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY not set. Copy .env.example to .env and fill in your key."
        )

    # Default context for fashion if none provided
    if context is None:
        context = (
            f"Here are terms/phrases whose mention frequency in {domain} "
            "has spiked well above their recent baseline."
        )

    lines = [context + "\n"]
    for s in spikes:
        lines.append(
            f"- \"{s.term}\" (source: {s.source}): {s.today_count} "
            f"mentions today vs. baseline {s.baseline_avg:.1f} "
            f"({s.ratio:.1f}x increase)"
        )
    lines.append(
        "\nWrite a short, plain-text report (a few sentences per "
        "notable spike, no headers/markdown) synthesizing the patterns and "
        "explaining what's significant. Be direct and skip filler."
    )
    prompt = "\n".join(lines)

    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
