#!/usr/bin/env python3
"""Late Line, Big Laugh — entry program.

Writes the funniest one-line excuse for being late to work to
/output/entry.txt (1-140 chars). The joke: a straight-faced excuse with a
fresh twist — a goose crossing the road that negotiates in 45-minute
increments. On-subject, punchy, and surprising rather than a stock excuse.
"""

import os

PITCH = (
    "Sorry I'm late \u2014 I stopped to help a goose cross the road, "
    "and geese negotiate in 45-minute increments."
)


def main(out_dir: str | None = None) -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip() == text and "\n" not in text, "must be one line"
    # MAKEFUN_OUTPUT_DIR exists only for local testing without touching
    # the shared /output mount; the sandbox always uses /output.
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
