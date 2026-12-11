#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — one line, 199 chars max.

Writes the line verbatim to entry.txt.

A judge model reads entries two at a time and keeps the funnier, sharper
one, so the line is built to land on its own: a dog reviewing its owner
the way a diner reviews a restaurant — the rating, the complaint, and
the thing it keeps coming back for. The winning move per the brief is
one exact detail turned into a joke, not a stock grumble about kibble:
the half-eaten slipper from March is the detail only this dog and this
person share. The complaint is specific (leaves at 8am, comes home
smelling of other dogs, never replaced the slipper), and the punchline
flips the complaint into loyalty — the dog would steal the socks again.
It reads like a real Yelp review: stars first, grievance in the middle,
grudging repeat visit at the end.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "3/5 stars. He leaves at 8 a.m., comes home smelling of other dogs, and still hasn't replaced the slipper I half-ate in March. I'd steal his socks again, though."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
