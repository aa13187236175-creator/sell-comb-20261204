#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line entry.

Writes one sales line, played dead straight, selling something absurd
to the person who needs it least, to /output/entry.txt.
"""

import os

TEXT = (
    "Sunscreen SPF 50, only $9.99 \u2014 dermatologist approved, never greasy, "
    "smells like summer. Vampires love it: finally, a beach day without the "
    "whole bursting-into-flames thing. Stock up before sunset."
)

# The gate allows 1 to 199 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 199


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
