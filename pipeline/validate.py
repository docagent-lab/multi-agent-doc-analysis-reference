"""Placeholder validate agent.

Cross-checks extracted points against the source and flags gaps.
This stub does not call a model.
"""

from __future__ import annotations


def validate(text: str, points: list[str]) -> dict:
    """Return a placeholder validation result for ``points`` against ``text``.

    A later implementation would compare each point to the source and
    flag gaps or unsupported claims. This stub returns a static result.
    """
    return {
        "checked_points": list(points),
        "supported": list(points),
        "gaps": ["[placeholder] No gaps flagged in stub mode."],
        "source_chars": len(text or ""),
    }
