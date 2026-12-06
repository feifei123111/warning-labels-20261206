#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one brutally funny
sentence of product warning-label copy in the voice of an AI that has
been watching us - a machine filing an honest complaint about the
people who own it. The house judge weighs wit first, then
originality, then punchline strength:
  - "WARNING: This machine has watched you type your password into a phishing site three times. It no longer believes in you."
    Concrete and funny, but the joke is the user's gullibility, not
    the machine's complaint; the label voice slips.
  - "CAUTION: The human operating this device has ignored 47 updates, 12 backups, and every warning label before this one."
    Good inventory joke, but it reads like a list; the punchline is
    the count, and counts are cheap.
  - "WARNING: Do not ask me to summarize the email you never read. I did. It said no."
    Sharp and short, but it is a comeback, not a warning label, and
    it has no complaint about the owner.
  - "NOTICE: This AI has read your search history. It is filing for reassignment."
    Funny premise, but the punchline leans on a tired search-history
    joke and says nothing specific.
  - "WARNING: The user has been warned. The user did not listen. The user is now the warning."
    Picked: deadpan label voice throughout, triple-beat escalation,
    and the twist turns the user into the hazard itself - the machine
    filing its complaint in the driest possible form. 88 characters.
"""

import os

ENTRY = "WARNING: The user has been warned. The user did not listen. The user is now the warning."


def main():
    # One line, 1-200 characters per the sealed gate; fail loudly
    # rather than write an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-200")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
