#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse - program/v1 entrypoint.

Writes a single line, under 160 characters, giving the funniest excuse
for being late to work, to entry.txt in the grader's output directory
($MAKEFUN_OUTPUT_DIR, or /output when unset).
"""

import os

LINE = "Sorry I'm late \u2014 I rescued a runaway goat from the motorway and the police made me fill in a form as its next of kin."


def main():
    # The sealed gate only judges entry.txt when it holds 1-159
    # characters, so refuse to write a line that cannot be judged.
    if not 1 <= len(LINE) <= 159 or "\n" in LINE:
        raise ValueError(f"excuse is {len(LINE)} chars, must be 1-159 on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
