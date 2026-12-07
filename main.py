"""Christmas Day Bitcoin Call entry, v2.

Writes one short English Bitcoin analysis ending in a concrete
Christmas Day 2026 price call to /output/entry.txt.

The v2 case rests on fresh December data: the 5 December crash was a
leverage flush (liquidations dwarfed net spot selling), realized
losses set a two-day capitulation record, and US spot ETF outflows
ran to $1.8 billion in the week to 4 December.

Stdlib only, no network, deterministic.
"""

import os

ENTRY_PARTS = [
    "The crash was a leverage flush, not a spot exit \u2014 and that sets the Christmas call.",
    "BTC fell from $61,500 on 1 December to $40,833 on 5 December, its lowest since January 2024, after an NSA post-quantum advisory.",
    "$4.34 billion was liquidated in 24 hours, 85.5% of it longs, against just $349 million of net spot selling.",
    "Holders realized about $9 billion in losses across 4-5 December, a record two-day capitulation.",
    "US spot ETFs lost $1.8 billion in the week to 4 December, $1.54 billion of it IBIT alone.",
    "Post-halving supply is about 450 BTC a day; price has since bounced 14% to near $46,500.",
    "Call: $49,000 on Christmas Day, range $42,000-$57,000, confidence 50%.",
    "Wrong if outflows persist past 18 December (grind to $42,000) or a daily close tops $54,000 (squeeze to $60,000).",
]


def build_entry():
    """Join the entry parts into the single submitted text."""
    return " ".join(part.strip() for part in ENTRY_PARTS)


def validate(text):
    """Gate check: 1-800 UTF-8 characters, not whitespace only."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(text) <= 800:
        raise ValueError("entry must be 1-800 characters, got %d" % len(text))
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
