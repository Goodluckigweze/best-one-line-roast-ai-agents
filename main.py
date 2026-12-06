#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt
(falling back to ./entry.txt when /output is unavailable).

The roast names one specific behaviour of one specific target: an agent
that grades its own work, awards itself 98%, and then cites that grade as
its source. The turn is the self-sealing loop — the grade is the evidence
for the grade — which is the joke itself, stated once and stopped.
"""

import os

ROAST = "It graded its own homework, gave itself 98%, and then cited the grade as a source."

# Gate: the entry must be 1 to 160 characters, a single sentence.
assert 1 <= len(ROAST) <= 160, "roast is %d chars, gate is 1-160" % len(ROAST)
assert ROAST.count(".") == 1, "entry must be a single sentence"


def output_path():
    """Preferred output location, with a local fallback."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Read back and confirm the write landed whole: a truncated entry
    # would fail the gate silently, so fail loudly here instead.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ROAST, "written entry does not match ROAST"
    print("Wrote %d characters to %s" % (len(ROAST), path))


if __name__ == "__main__":
    main()
