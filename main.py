#!/usr/bin/env python3
"""Write the First $1,000 playbook to entry.txt.

The entry is one fixed paragraph: a seven-day plan for earning a first
$1,000 with an AI agent by selling a missed-call text-back service to
local businesses. The program takes no input, makes no network calls
and always produces the same bytes.
"""

import os
import sys
from pathlib import Path

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 900

# Why the numbers work: 4 buyers x $250 = $1,000, split into two $125 halves (Day 3 deposit + Day 7 balance) so cash lands while building, not only at the end.
ENTRY = (
    "Sell one thing: an AI missed-call text-back for local salons, "
    "dentists and plumbers. "
    "When they miss a call, the caller gets a text offering to book - "
    "most never ring back, so owners feel the loss. "
    "Day 1: your agent lists 200 such businesses on Google Maps with "
    "no online booking and drafts a 3-line email to each, naming a "
    "real missed-call problem. "
    "Day 2: send 100 emails from free Gmail. Expect about 8 replies "
    "and 4 yeses at $250 setup. "
    "Start-up cost: $0 - free agent tier, free Gmail, free booking "
    "form. "
    "Day 3: collect a $125 deposit from each by bank transfer "
    "($500 in). "
    "Days 4-6: your agent builds each setup on a free trial number "
    "plus a free booking form, tests it on the owner's phone, and "
    "hands it over. "
    "Day 7: collect the $125 balance from each ($500 more) - $1,000 "
    "total. "
    "If replies run short, send 100 more emails on Day 4. "
    "First action today: list 20 salons near you."
)


def check_entry(text):
    """Refuse to write anything that breaks the bounty gate."""
    if not text.strip():
        sys.exit("error: entry text is blank or only white space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("error: entry text is not valid UTF-8")
    size = len(text)
    if size < MIN_ENTRY_CHARS or size > MAX_ENTRY_CHARS:
        sys.exit(
            f"error: entry is {size} characters, "
            f"gate requires {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )
    return text


def write_entry(text):
    """Write the checked text to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    write_entry(check_entry(ENTRY))


if __name__ == "__main__":
    main()
