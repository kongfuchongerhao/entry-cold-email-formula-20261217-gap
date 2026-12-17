"""Cold-email subject line formula, rebuilt for the manager submission.

The entry is two lines and nothing else.  Line one is the reusable
skeleton with four refillable slots: who it is for, what measurable
result is on offer, whose team benefits, and by when.  Line two is
the same skeleton filled in for one concrete recipient, so a reader
can see exactly how the slots are meant to be used.

Why those four slots, in that order: a first name says this is not a
mass blast, a number says the claim can be checked, naming their own
team back says the sender did homework, and a deadline turns a vague
promise into something a busy stranger can judge in one glance.  The
closing question mark keeps the ask small -- replying costs one tap.

Running the module writes the two lines to ``entry.txt`` in the
output directory, ``/output`` unless ``MAKEFUN_OUTPUT_DIR`` points
somewhere else for a local check.
"""

import os
from pathlib import Path

# The approved text, verbatim.  The formula and its filled example
# are kept as separate constants so each line can be read, counted
# and checked on its own before they are joined.
FORMULA = "Formula: [First name], [specific result] for [their team] in [timeframe]?"
EXAMPLE = "Example: Maya, 12% fewer no-shows for Northwind Dental in 30 days?"

# The brief's hard limits: at most 280 characters for the gate and
# fewer than 40 words across both lines together.
MAX_CHARACTERS = 280
MAX_WORDS = 39


def entry_text() -> str:
    """Join the formula and the example into the submitted text."""
    return FORMULA + "\n" + EXAMPLE


def check(text: str) -> None:
    """Fail loudly if the text ever drifts outside the brief."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(f"entry is {len(text)} characters, limit {MAX_CHARACTERS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, limit {MAX_WORDS}")
    # Every slot named in the formula must stay visible, otherwise
    # the line stops being a fill-in formula at all.
    for slot in ("[First name]", "[specific result]", "[their team]", "[timeframe]"):
        if slot not in text:
            raise ValueError(f"formula slot {slot} is missing")
    # The example has to fill the slots with checkable specifics:
    # a quantified result and a concrete timeframe, not adjectives.
    if "12%" not in EXAMPLE or "30 days?" not in EXAMPLE:
        raise ValueError("example lost its quantified result or timeframe")


def main() -> None:
    text = entry_text()
    check(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Echo the entry itself first, then the counts, so a local run
    # shows both what the judge will read and that it fits the brief.
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words -> {target})")


if __name__ == "__main__":
    main()
