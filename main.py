#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single warm sentence to /output/entry.txt: Indonesia through
its people — a stranger who invites you to eat before asking your name,
rain like applause, and a goodbye that feels like leaving family.
"""

import os

ENTRY = (
    "Indonesia is where a stranger invites you to eat before asking "
    "your name, the rain falls like applause, and leaving feels like "
    "saying goodbye to family you only just met."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
