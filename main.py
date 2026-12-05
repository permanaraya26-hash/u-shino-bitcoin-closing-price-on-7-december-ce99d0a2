#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
entry.txt. Stdlib only. Output dir honours MAKEFUN_OUTPUT_DIR, else /output.

The text is fixed at build time: the price is derived from fresh market data
fetched during the build (Coinbase public API, 6 Dec 2026 ~03:46 WIB):
spot $43,139.65; 5 Dec candle open $45,429.12 / high $45,871.34 /
low $40,810.66 / close $43,121.71; 4 Dec close $45,442.63 after a
$41,679-$53,527 range. BTC fell ~27% in four days ($59,626 close 1 Dec
to ~$43,100), so the call is a rejection at the broken support: the
5 December open ($45,429.12) is the level sellers defend, and the close
lands one dollar below it.
"""

import os

# Level the call is derived from: the 5 December 2026 daily open on Coinbase
# BTC-USD ($45,429.12), fetched live during the build. That open is the broken
# support the market must reclaim: the 5 Dec candle opened there, fell to a
# $40,810.66 low, and closed at $43,121.71 — every bounce since has been sold
# into it. The call is a rejection at that level: the 7 December close lands
# exactly one dollar below the level sellers defend.
LEVEL_OPEN_5_DEC = 45429.12

# The close follows from the level by construction: one dollar below it.
PRICE = int(LEVEL_OPEN_5_DEC) - 1  # 45428

ENTRY = (
    f"Bitcoin closes at ${PRICE:,} on 7 December, rejected a dollar below the "
    "5 December open as the broken support turns into resistance and "
    "sellers cap the bounce."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Gate: the entry must be 1-240 characters and not only whitespace,
    # and the file on disk must byte-match what we intended to write.
    if not (1 <= len(ENTRY) <= 240):
        print(f"error: entry is {len(ENTRY)} characters, must be 1-240", flush=True)
        return 1
    if not ENTRY.strip():
        print("error: entry is only whitespace", flush=True)
        return 1
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("error: read-back mismatch in entry.txt", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
