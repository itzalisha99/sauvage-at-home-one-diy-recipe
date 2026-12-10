#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — writes the recipe to /output/entry.txt.

Deterministic: no clock, no randomness, no network. The text is fixed.
"""

import os

ENTRY = """Sauvage at Home \u2014 30 mL eau de parfum, ~17%.
CONCENTRATE (100 drops \u2248 5 mL) in amber glass:
Top: Calabrian bergamot FCF 28 drops.
Heart: lavender 18, Sichuan-pepper tincture 12, star anise 4.
Base: ambroxan 10% 24, vanilla absolute 14.
Bergamot opens bright, pepper lifts the lavender, ambroxan and vanilla hold the dry-down.
Tincture first: 1 tsp crushed Sichuan pepper in 10 mL perfumer's alcohol, 24 h, strain.
1. Blend oils top \u2192 heart \u2192 base; swirl. 2. Rest concentrate 48 h, dark and cool.
3. Add 25 mL perfumer's alcohol (95%). 4. Rest 7 days, shake daily; filter if cloudy.
Wear: 1\u20132 sprays on pulse points; lasts 4\u20136 h.
SAFETY: patch-test the diluted blend on your inner arm, wait 24 h. Alcohol is flammable \u2014 no flame or heat, mix by an open window. Bergamot FCF skips sun sensitivity; still wait 30 min before strong sun. Store in dark glass, cool, away from children."""


def verify_written():
    """Read the file back and check the competition gate: UTF-8 text,
    1 to 1000 characters, not only white space, byte-identical to ENTRY."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(text) <= 1000, "entry.txt is %d chars, gate is 1-1000" % len(text)
    assert text.strip(), "entry.txt is only white space"
    print("verified: /output/entry.txt is %d chars, %d bytes, gate OK"
          % (len(text), len(raw)))


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))
    verify_written()


if __name__ == "__main__":
    main()
