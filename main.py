#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes -- entry program.

Writes a single patch-note line to /output/entry.txt.

The line is a fixed string: the entry is the joke itself, so the program
is deterministic by design -- no input, no randomness, no network. Running
it twice produces byte-identical output.
"""

import os

ENTRY = (
    "Fixed: humans now spawn with the tutorial enabled; "
    "previous players received no instructions, and it showed."
)


def main() -> None:
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
