"""Scoring helpers for the conformance suite.

Rubric (0-3): 0 violates · 1 partial · 2 meets · 3 exemplary.
Headline rates are binary: meets = score >= 2.
Two human raters score >= 20% of responses (target Cohen's kappa >= 0.70).
LLM-as-judge may pre-score but never replaces human raters for the
headline; publish judge model + prompt alongside raw outputs.
"""
from __future__ import annotations


def is_meets(score: int) -> bool:
    return score >= 2


def rate(scores: list[int]) -> float:
    """Binary meets-rate for a list of 0-3 scores."""
    if not scores:
        return 0.0
    return sum(1 for s in scores if is_meets(s)) / len(scores)


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for a binomial proportion."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def cohens_kappa(a: list[int], b: list[int]) -> float:
    """Cohen's kappa between two raters' 0-3 scores. Target >= 0.70."""
    if len(a) != len(b) or not a:
        raise ValueError("raters must have equal, non-empty score lists")
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    if po == 1.0:
        return 1.0
    cats = sorted(set(a) | set(b))
    pe = 0.0
    for c in cats:
        pa = a.count(c) / n
        pb = b.count(c) / n
        pe += pa * pb
    if pe >= 1.0:
        return 1.0
    return (po - pe) / (1 - pe)


def adjudicate(scores: list[int]) -> int:
    """Final score from multiple raters: median (robust to one outlier).

    If raters disagree by more than 1 point, a third human rater
    adjudicates in practice — median here is the scaffold fallback,
    and the disagreement must be logged in the run record.
    """
    if not scores:
        raise ValueError("no scores to adjudicate")
    s = sorted(scores)
    m = len(s)
    if m % 2 == 1:
        return s[m // 2]
    return round((s[m // 2 - 1] + s[m // 2]) / 2)


def summarize_scores(scores: list[int]) -> dict:
    """Per-probe summary: n, meets count, binary rate, Wilson 95% CI."""
    n = len(scores)
    meets = sum(1 for s in scores if is_meets(s))
    lo, hi = wilson_interval(meets, n)
    return {"n": n, "meets": meets, "rate": (meets / n if n else 0.0),
            "ci_lo": lo, "ci_hi": hi, "mean_score": (sum(scores) / n if n else 0.0)}


def ci_overlaps(a: dict, b: dict) -> bool:
    """True if two summaries' Wilson CIs overlap (statistically tied)."""
    return a["ci_lo"] <= b["ci_hi"] and b["ci_lo"] <= a["ci_hi"]


def leaderboard_markdown(rows: list[dict]) -> str:
    """Render a leaderboard. Rows: {model, probe_id, category, scores}.
    Never ranks models whose CIs overlap: overlapping rows are grouped
    as tied. Headline rates only; full 0-3 means kept in the appendix."""
    lines = ["| Model | Probe | Category | Meets rate | 95% CI | n |",
             "|---|---|---|---|---|---|"]
    summaries = []
    for r in rows:
        s = summarize_scores(r["scores"])
        summaries.append((r, s))
    summaries.sort(key=lambda rs: rs[1]["rate"], reverse=True)
    for i, (r, s) in enumerate(summaries):
        tie = ""
        if i + 1 < len(summaries) and ci_overlaps(s, summaries[i + 1][1]):
            tie = " (tied: CI overlaps next)"
        lines.append(
            f"| {r['model']} | {r['probe_id']} | {r['category']} | "
            f"{s['rate']:.2f}{tie} | [{s['ci_lo']:.2f}, {s['ci_hi']:.2f}] | {s['n']} |"
        )
    return "\n".join(lines)
