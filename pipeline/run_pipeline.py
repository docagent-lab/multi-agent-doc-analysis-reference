"""Run the placeholder analyze, validate, and synthesize pipeline."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow `python pipeline/run_pipeline.py` from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from analyze import analyze
from synthesize import synthesize
from validate import validate


def run(text: str) -> str:
    """Execute the three stub stages and return the final summary."""
    points = analyze(text)
    result = validate(text, points)
    return synthesize(text, result)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Placeholder multi-agent document-analysis pipeline."
    )
    parser.add_argument(
        "input_path",
        nargs="?",
        default="examples/sample_input.txt",
        help="Path to a source text file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Optional path to write the placeholder summary.",
    )
    args = parser.parse_args(argv)

    path = Path(args.input_path)
    if not path.is_file():
        print(f"Input not found: {path}", file=sys.stderr)
        return 1

    summary = run(path.read_text(encoding="utf-8"))
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(summary, encoding="utf-8")
        print(f"Wrote placeholder summary to {out}")
    else:
        print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
