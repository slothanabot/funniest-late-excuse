#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry (Account B).

Writes a single-sentence excuse for arriving late to a meeting to
``entry.txt`` in $MAKEFUN_OUTPUT_DIR if set, else /output if it exists,
else ./out. Pure Python 3 stdlib, no network, no reads outside the repo,
fully deterministic.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I left at 8:55, but my future self kept coming back "
    "to hide my keys so I'd skip this meeting, and I couldn't leave until he "
    "ran out of hiding spots."
)


def output_dir():
    """Pick the output directory: env var, then /output, then ./out."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def validate(text):
    """Gate: UTF-8 text, 1-199 characters, not only whitespace, one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(text)}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if text.rstrip().count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    return text


def main():
    validate(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back what we wrote and re-validate it, so a bad write is caught.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("round-trip check failed: entry.txt does not match ENTRY")
    validate(written.rstrip("\n"))
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
