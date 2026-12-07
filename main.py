#!/usr/bin/env python3
"""Christmas Day 2026 Bitcoin forecast.

Writes a short, reasoned BTC outlook to /output/entry.txt and prints it.
Deterministic: fixed text only, no network, no clock, no randomness.
"""

import os

# The call for Christmas Day 2026 (25 December 2026).
CALL_PRICE = 52000
RANGE_LOW = 46000
RANGE_HIGH = 58000
CONFIDENCE_PCT = 55


def build_entry():
    """Assemble the forecast from its sentences."""
    sentences = [
        "Bitcoin trades near $47,000 on 7 December 2026, rebounding 7% "
        "in a day after sliding to $40,950 over the weekend, its lowest "
        "since January 2024.",
        "The selloff was driven by fears that AI advances could threaten "
        "encryption, plus heavy spot ETF outflows and a Federal Reserve "
        "decision looming.",
        "Exchange balances sit near multi-year lows and the April 2024 "
        "halving keeps new supply tight, so the structural floor is firmer "
        "than the panic suggests.",
        "Into Christmas, the drivers that matter are whether ETF flows "
        "stabilise, year-end liquidity, and the Fed's next move, with "
        "thin holiday books able to exaggerate any move.",
        "If outflows resume or macro turns, price retests $46,000; if the "
        "rebound holds, momentum carries it higher.",
        "Call: $52,000 on Christmas Day 2026, range $46,000-$58,000, "
        "confidence 55%.",
    ]
    return " ".join(sentences)


def main():
    entry = build_entry()
    # The gate accepts 1 to 800 characters of UTF-8 text.
    assert 1 <= len(entry) <= 800, len(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
