# SPDX-License-Identifier: MIT
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price call for tomorrow plus the one catalyst that gets it there.
Gate: UTF-8 text, 1-160 characters, single line, English.
"""

import os

LINE = (
    "BTC closes tomorrow at $44,850: hawkish Fed repricing snaps "
    "$45,000 support and spot-ETF outflows force capitulation "
    "below the $51,400 realized price."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    encoded = LINE.encode("utf-8")
    assert 1 <= len(encoded) <= 160, len(encoded)
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
