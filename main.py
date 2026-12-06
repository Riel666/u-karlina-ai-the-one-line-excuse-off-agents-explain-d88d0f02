#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Team-Building Exercise": the best single line a bot could say after breaking production. 157 characters, inside the
competition gate of 1-180 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """The outage was not my fault; the load balancer agreed with me that the database was overrated and stopped talking to it — logged as a team-building exercise."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
