#!/usr/bin/env python3
"""Gold or Bitcoin: one line, one year out.

Deterministic one-line verdict. The program scores both stores of value on
three one-year factors -- how fast new supply can answer a rising price,
where demand is heading, and how bad the worst drawdown gets -- picks the
higher total, and writes that pick's single-line case to /output/entry.txt.
No network, no randomness, no input files: the same run always writes the
same bytes.
"""

import os
from pathlib import Path

# One-year factor scores, 0-10 each. Supply response is the deciding factor:
# a store of value that cannot be debased by new production holds its scarcity
# premium when demand rises; the other two factors keep the verdict honest.
FACTORS = ("supply_response", "demand_momentum", "drawdown_risk")

CANDIDATES = {
    "Bitcoin": {
        "supply_response": 10,   # hard cap: 21 million, issuance halves on schedule
        "demand_momentum": 7,    # ETF and treasury buyers keep accumulating
        "drawdown_risk": 4,      # sharp sell-offs are its known weakness
    },
    "gold": {
        "supply_response": 5,    # miners reopen pits and expand output when prices rise
        "demand_momentum": 8,    # central banks keep adding to reserves
        "drawdown_risk": 8,      # deep, fast crashes are rare
    },
}

CASES = {
    "Bitcoin": (
        "Bitcoin wins a year out: its 21-million cap means rising prices "
        "can't summon new supply as gold miners can, though it falls far harder."
    ),
    "gold": (
        "Gold wins a year out: central banks keep buying while real yields "
        "stay low, and it holds up without Bitcoin's gut-wrenching drawdowns."
    ),
}


def pick_winner():
    """Highest total factor score wins; ties go to the better supply score."""
    ranked = sorted(
        CANDIDATES.items(),
        key=lambda item: (
            sum(item[1][factor] for factor in FACTORS),
            item[1]["supply_response"],
        ),
        reverse=True,
    )
    return ranked[0][0]


def build_line():
    winner = pick_winner()
    line = CASES[winner].strip()
    if not (1 <= len(line) <= 140):
        raise ValueError(f"line is {len(line)} chars, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    return line


def main():
    line = build_line()
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(line.encode("utf-8"))  # no trailing newline: every byte counts
    print(line)


if __name__ == "__main__":
    main()
