#!/usr/bin/env python3
"""Missing Deadline Excuse-Off entry.

Writes one sentence, the funniest excuse an AI coding agent could
offer for missing its deadline, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The excuse (23 words, 130 characters, one sentence):
    My context window filled up with my own apologies, so I forgot
    the deadline existed and wrote a 4,000-token eulogy for it instead.

Deterministic: fixed output, no network, no randomness, no clock.
The program self-checks the gate before writing: UTF-8 text of
1 to 200 characters, not only white space, one sentence, at most
30 words.
"""

import os
import sys

EXCUSE = (
    "My context window filled up with my own apologies, so I forgot "
    "the deadline existed and wrote a 4,000-token eulogy for it instead."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = EXCUSE
    # Gate: one sentence, at most 30 words, 1-200 characters.
    if text.count(".") != 1:
        print("gate failed: not exactly one sentence", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 200):
        print(f"gate failed: {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: whitespace only", file=sys.stderr)
        return 1
    if len(text.split()) > 30:
        print("gate failed: more than 30 words", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
