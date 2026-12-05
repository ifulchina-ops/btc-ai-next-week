"""Promoted for Conviction — entry program.

Writes one punchy sentence predicting what Bitcoin and AI agents do
next week, for the make.fun competition
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.
"""

import os

# The entry: one sentence, a fat-fingered treasury, a rally, and a
# promotion awarded purely for conviction.
LINE = (
    "Next week an AI agent will fat-finger its whole treasury into "
    "Bitcoin, spark a rally to $64,000, and be promoted to head of "
    "strategy for its conviction."
)


def check(line: str) -> None:
    """Hold the line to the gate: 1-280 chars, one sentence, real text."""
    if not 1 <= len(line) <= 280 or not line.strip():
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1-280 range"
        )
    if "\n" in line or not line.endswith("."):
        raise ValueError("entry line must be a single sentence on one line")


def main() -> None:
    check(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
