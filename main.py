#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason - make.fun entry (v2).

Writes exactly one line (1-160 UTF-8 characters) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader container.
Deterministic, standard library only, no network.

The call: $48,000 for Friday 2026-12-18. Live data fetched 2026-12-14
20:40 CST: CoinGecko spot $46,773 (Deribit index $46,788.52 cross-check).
Deribit public book summary for the 18DEC26 expiry (76 instruments):
31,921.6 BTC total open interest, max pain $51,000 computed strike by
strike from call/put OI, heaviest near strike $50,000 (1,864 BTC), put
wall at $45,000 (1,367 puts). One mechanism only: dealer hedging into
that Friday's expiry drags spot up from $46,773 toward max pain; four
days is enough for the pin to pull price to $48,000, short of the full
$51,000 max-pain level.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Revised after first local run (149 chars, sha256 42379c54...): the exact
# $48,000 figure opens the line and repeats at the landing, so the call
# and the pin level read as one checkable number; wording unchanged.
LINE = (
    "$48,000 by Friday: 31,922 BTC of Deribit options expire Dec 18 "
    "with max pain at $51,000, so dealer hedging pulls spot up from "
    "$46,773 toward $48,000."
)


def main() -> int:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError(f"entry line must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
