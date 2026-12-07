"""Placeholder synthesize agent.

Writes a final summary from validated points. This stub does not call a model.
"""

from __future__ import annotations


def synthesize(text: str, validation: dict) -> str:
    """Return a placeholder final summary.

    A later implementation would draft a concise summary from validated
    points. This stub returns static markdown so the pipeline can be
    exercised without credentials or network access.
    """
    del text  # reserved for a later implementation
    points = validation.get("supported") or validation.get("checked_points") or []
    lines = [
        "# Placeholder Summary",
        "",
        "This is sample output from the reference stub. It is not a real analysis.",
        "",
        "## Key points",
        "",
    ]
    for point in points:
        lines.append(f"- {point}")
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Generated in stub mode; no model was called.",
            "",
        ]
    )
    return "\n".join(lines)
