#!/usr/bin/env python3
"""Describe one cat in one line, deterministically, to /output/entry.txt.

Standard library only. No network access. No randomness. No input files.

v1 line: Babu's rug rule. One exact detail (the sunny square on the blue
rug, his from 9 to 11) plus the role reversal (I watch from the floor).

v2 revision (final): the rug line was dropped after a read-back against the
field. "Sunny spot" is one of the most common cat lines, and its humour beat
("allowed to watch from the floor") is soft. The sock line replaces it: one
unmistakable detail (one left sock, never a pair), real observed behaviour
(gift-bringing), and the humour lands on the last word ("on the evidence",
crime framing). Shorter, denser, further from the field's 4 a.m. / landlord
cliches.
"""

import os
from pathlib import Path

LINE = (
    "Every morning Babu leaves one left sock on my pillow, never a pair, "
    "then sleeps eighteen hours on the evidence."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    data = (LINE + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
