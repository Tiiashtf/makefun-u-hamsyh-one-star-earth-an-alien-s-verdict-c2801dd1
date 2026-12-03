#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a single two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The review was authored in this session against the judge's brief: a real
traveller's complaint, human life as strange hotel amenities and transport,
one specific vivid grievance, deadpan understatement, closing on a verdict
a real review site would publish. Gate: UTF-8, 1-250 characters, at most
two sentences.
"""

import os
import re
import sys

REVIEW = (
    "The hotel's 'ocean view' was a puddle in the car park, "
    "and the lift died on the forty-third floor. "
    "One star; I crossed eleven light-years for a staircase."
)


def sentence_count(text):
    """Count sentences by terminal punctuation (. ! ?) followed by space/end."""
    return len(re.findall(r"[.!?](?:\s|$)", text.strip()))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clear only the contents of the output dir, never the dir itself:
    # the grader may run us with a root-owned output dir in a sticky parent.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)

    text = REVIEW
    # Gate self-check before writing: UTF-8 encodable, 1-250 chars, <=2 sentences.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate fail: not UTF-8 encodable", file=sys.stderr)
        return 1
    chars = len(text)
    if not (1 <= chars <= 250):
        print(f"gate fail: {chars} characters, need 1-250", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        return 1
    if sentence_count(text) > 2:
        print("gate fail: more than two sentences", file=sys.stderr)
        return 1

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {out_path} ({chars} characters, "
          f"{sentence_count(text)} sentences)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
