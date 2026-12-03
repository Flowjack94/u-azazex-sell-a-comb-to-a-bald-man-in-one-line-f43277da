#!/usr/bin/env python3
"""Sell a comb to a bald man, in one line.

The pitch works because it never pretends the comb will comb hair:
it sells the comb on the three things it can still do for a bald man,
and closes by turning the baldness itself into the guarantee.
"""

import os

ENTRY = (
    # One line, 1-199 chars: hook (price + three uses) -> close (the
    # baldness itself is the guarantee). Humour comes from the mismatch,
    # not from a punchline bolted on at the end.
    "This $7 comb doubles as a back scratcher, a beard comb, and a scalp "
    "massager \u2014 the only hair tool guaranteed never to snag, because "
    "there's nothing left to snag."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
