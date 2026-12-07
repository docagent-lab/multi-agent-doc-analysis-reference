"""Placeholder analyze agent.

Extracts key points from a source document. This stub does not call a model.
"""

from __future__ import annotations


def analyze(text: str) -> list[str]:
    """Return a placeholder list of key points extracted from ``text``.

    A later implementation would send the document to a foundation model
    and return extracted points. This stub returns a short static list so
    the pipeline can be exercised without credentials or network access.
    """
    stripped = (text or "").strip()
    if not stripped:
        return []
    return [
        "[placeholder] Key point 1 derived from the source text.",
        "[placeholder] Key point 2 derived from the source text.",
        "[placeholder] Key point 3 derived from the source text.",
    ]
