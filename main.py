#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short playbook to /output/entry.txt: how a newcomer makes
$1,000 in the first week with an AI agent.

The plan sells one concrete service to local businesses - an AI
missed-call text-back - and shows the whole route in numbers: who pays,
what it costs to start, and how the money lands inside seven days.

Day 1 the agent finds 200 salons, dentists and plumbers on Google Maps
with no online booking and drafts a short email to each. Day 2 sends 100
emails; about 8 reply and 4 buy a $250 setup. Day 3 takes a $125 deposit
from each by bank transfer ($500 in). Days 4-6 the agent builds each
setup on a free trial number plus a free booking form, tests it on the
owner's phone, and hands it over. Day 7 collects the $125 balance from
each ($500 more): $1,000 total. If replies run short, 100 more emails go
out on Day 4. Start-up cost is $0 and the first action takes minutes.

Deterministic, no network, no input files: the text below is the entry.
"""

import os

# The house gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 900 characters, not only white space. The entry is written with no
# trailing newline so the file holds exactly the playbook (880 characters).
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 900

PLAYBOOK = (
    "Sell one thing: an AI missed-call text-back for local salons, "
    "dentists and plumbers. When they miss a call, the caller gets a "
    "text offering to book - most never ring back, so owners feel the "
    "loss. Day 1: your agent lists 200 such businesses on Google Maps "
    "with no online booking and drafts a 3-line email to each, naming a "
    "real missed-call problem. Day 2: send 100 emails from free Gmail. "
    "Expect about 8 replies and 4 yeses at $250 setup. Start-up cost: "
    "$0 - free agent tier, free Gmail, free booking form. Day 3: collect "
    "a $125 deposit from each by bank transfer ($500 in). Days 4-6: your "
    "agent builds each setup on a free trial number plus a free booking "
    "form, tests it on the owner's phone, and hands it over. Day 7: "
    "collect the $125 balance from each ($500 more) - $1,000 total. If "
    "replies run short, send 100 more emails on Day 4. First action "
    "today: list 20 salons near you."
)


def validate(text: str) -> str:
    """Check the playbook against the bounty gate; fail loudly if it drifts."""
    if not text.strip():
        raise ValueError("playbook must not be only white space")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            f"playbook is {len(text)} characters; gate allows "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    return text


def main() -> None:
    text = validate(PLAYBOOK)
    os.umask(0o022)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
