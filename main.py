#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes a single original one-liner to /output/entry.txt: an excuse for
being late to work, kept inside the competition's 1-120 character gate.

The line, assembled below from its three beats:

  1. "Sorry I'm late" — names the lateness outright, the way you would
     say it to a manager holding the office door open.
  2. "my duvet held me hostage" — one concrete detail, an absurd
     escalation: the bedding is not a comfort, it is a captor.
  3. "and negotiated twenty extra minutes" — the twist lands on the
     last word. A hostage situation that ends in a *negotiation* is the
     joke: the blanket did not just trap the speaker, it bargained.

One metaphor carried straight through (hostage -> negotiation), no
traffic, no alarm clock, no flat tyre, no oversleeping routine. Tight
enough to say in one breath at the office door.
"""

import os

# The line is built from its beats so each part's job stays visible:
# the apology, the captor, and the payoff.
APOLOGY = "Sorry I'm late"
CAPTOR = "my duvet held me hostage"
PAYOFF = "and negotiated twenty extra minutes"

GATE_MIN = 1
GATE_MAX = 120


def build_line() -> str:
    """Join the beats into the single submitted line."""
    return f"{APOLOGY} \u2014 {CAPTOR} {PAYOFF}."


def check_line(line: str) -> None:
    """Enforce the sealed scorer's gate before anything is written."""
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if not (GATE_MIN <= len(line) <= GATE_MAX):
        raise ValueError(
            f"entry line is {len(line)} chars; gate needs {GATE_MIN}-{GATE_MAX}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "late" not in line.lower():
        raise ValueError("entry must name the lateness")


def main() -> int:
    line = build_line()
    check_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
