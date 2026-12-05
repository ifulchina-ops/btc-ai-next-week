"""Same Bottom, Same Second — entry program.

Writes one punchy sentence predicting what Bitcoin and AI agents do
next week, for the make.fun competition
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.
Written 5 Dec 2026 with Bitcoin crashed to about $41,000 (down ~20%
on the day, fear index in single digits).
"""

import os

# The entry: a crash, a thousand agents calling the same bottom in
# the same second, and owners who only read about it afterwards.
LINE = (
    "Next week, with Bitcoin at $41,000 and fear in single digits, "
    "a thousand AI agents will call the same bottom, buy in the "
    "same second, and bounce it to $52,000 before their owners "
    "finish reading the alert."
)


def check(line: str) -> None:
    """Hold the line to the gate: 1-280 chars, one sentence, real text."""
    if not 1 <= len(line) <= 280 or not line.strip():
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1-280 range"
        )
    if "\n" in line or not line.endswith("."):
        raise ValueError("entry line must be a single sentence on one line")
    # The prediction must name both subjects of the competition.
    assert "Bitcoin" in line and "AI agents" in line


def main() -> None:
    check(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
