#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, realistic plan for making $1,000 in the first week
with an AI agent to /output/entry.txt.

Deterministic, standard library only, no network, no input files:
every run writes byte-identical output.
"""

import os

TEXT = """THE FIRST $1,000 PLAYBOOK — for a newcomer with an AI agent, $0 to start.

Sell one thing: a $260 AI lead-follow-up setup for small service businesses (dentist, salon, plumber). The agent finds 100 local businesses with public emails, writes each a personal 3-line pitch, and sends 50 a day. Day 1: build one demo — an AI reply bot for a fake salon — and a Stripe payment link. Days 1-3: outreach. Expect ~10% replies and 1 in 4 calls to close: about 1 client a day, 4 by day 6. The agent builds each setup in ~2 hours from a template; the client pays 50% upfront, 50% on delivery, so cash lands from day 2. Maths: 4 x $260 = $1,040 gross, minus ~3% Stripe fees = $1,009 net. Allow for it: 90% of emails ignored, 3 of 4 calls say no, one client pays late — that is why you pitch 50 a day, not 5. First action today: list 20 businesses and send the first 10 pitches."""

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    if not TEXT.strip():
        raise ValueError("playbook text must not be empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print("wrote %s (%d characters)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
