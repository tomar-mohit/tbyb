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


# TODO(v0): kappa computation + adjudication workflow + leaderboard export.
