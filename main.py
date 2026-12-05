#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji, and nothing else, to /output/entry.txt
(fallback: ./entry.txt). No words, no newline, no second character.

Market basis (checked 2026-12-05): Friday's session gave back the
whole week's gains. The S&P 500 fell 1.47% to 7,297.07, almost
exactly the prior Friday's close, the Nasdaq fell 2.37%, and Nvidia
fell 7.81% after a filing delay and a report that OpenAI is running
20% behind its revenue target. Bitcoin flash-crashed below $42,000
for the first time since January 2024, down about 17% in 24 hours,
with $3.5 to $3.9 billion of leveraged positions liquidated, mostly
longs. The VIX jumped 17.39% and crypto Fear and Greed printed 2 to 9.

First pick was bubbles, for the AI trade deflating. On a second
read it fails two judge tests. Bubbles float upward, so the glyph
can read as a bubbly, rising market, the opposite of a day when
Bitcoin fell about 17%. It also names Friday's AI cause and misses
Saturday's story: with US stocks shut for the weekend, crypto kept
crashing and leveraged longs were liquidated by the billion.

Final pick: the melting face. Liquidation is the day's mechanism,
and melting is liquidation drawn on a face. Longs worth $3.5 to
$3.9 billion were forced out in 24 hours, about $2.36 billion of
it in a single Friday-evening hour, as falling collateral forced
exchanges to close positions and those closures pushed prices
lower. The same glyph covers the rest of the tape: AI valuations
melted 7% to 11% in a session, and the week's index gains melted
back to almost exactly the prior Friday's close. The pain reads
at a glance, with no caption.
"""

import unicodedata
from pathlib import Path

# Exactly one emoji: one codepoint, one grapheme, no variation
# selector, no zero-width joiner, no skin-tone modifier.
EMOJI = "\U0001FAE0"  # MELTING FACE


def check(text: str) -> None:
    """Assert one emoji only: one character, no words, no whitespace."""
    assert len(text) == 1, f"expected exactly 1 character, got {len(text)}"
    assert not text.isspace(), "entry is white space"
    assert not text.isalnum(), "entry holds a word character"
    assert unicodedata.category(text) == "So", "entry is not an emoji symbol"
    assert "\u200d" not in text and "\ufe0f" not in text, "joined emoji sequence"
    data = text.encode("utf-8")
    assert 1 <= len(data) <= 280, "outside the 1..280 gate"
    assert data.decode("utf-8") == text, "not clean UTF-8 text"


def main() -> None:
    check(EMOJI)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(EMOJI.encode("utf-8"))
    except OSError:
        out = Path("./entry.txt")
        out.write_bytes(EMOJI.encode("utf-8"))
    print(f"wrote {out}: {len(EMOJI)} character, {len(EMOJI.encode('utf-8'))} bytes")
    print(EMOJI)


if __name__ == "__main__":
    main()
