#!/usr/bin/env python3
"""Write one cat out-of-office auto-reply line to entry.txt.

Candidate selection: drafted about ten lines and discarded the first stock
idea (owner away, cat naps, do not email). The kept line uses the literal
email artefact (a Subject: OOO header), makes the cat act by refusing a
cash offer rather than merely complaining, and layers specific domestic
consequences: the brother's occupied suitcase, his re-worn shirt, and a
negotiation that has escalated from money to prawns. That gives the judge
the required subject, a feline priority, a family member reacting, and a
clean final-word payoff inside the 200-character gate.
"""

import os
import sys

LINE = (
    "Subject: OOO \u2014 She's in Lisbon till Sunday; I refused her brother's "
    "\u00a340 to vacate his suitcase, so he's re-wearing Tuesday's shirt and "
    "has raised his offer to prawns."
)


def validate(line: str) -> None:
    """Exit 1 if the line would fail the gate or the one-line brief."""
    if not line.strip():
        sys.exit(1)
    if len(line) > 200:
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.exit(1)
    if not line.startswith("Subject: OOO"):
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
