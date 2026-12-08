"""BTC Tomorrow: Sharpest Price Call Wins.

Emits one committed two-sentence call for Bitcoin on 2026-12-09.

The call is fully deterministic: every number is a fixed constant baked
into this file at build time from the live market on 2026-12-08, when BTC
traded near $47,800 after rebounding from a $40,800 low on 2026-12-06.
No network, clock, or randomness is used at run time.
"""

import os
import sys

# Market snapshot at build time (2026-12-08, morning WIB / UTC+7):
# BTC near $47,800, up from a $40,800 washout low on 2026-12-06,
# with a 24-hour range roughly $45,500-$48,750.
REFERENCE_PRICE_USD = 47800
TARGET_PRICE_USD = 50000
INVALIDATION_PRICE_USD = 45500
CALL_DATE = "2026-12-09"

CALL = (
    "Tomorrow, 9 December, Bitcoin pushes higher from near $47,800 toward "
    "$50,000 as traders front-run Wednesday's FOMC decision and the short "
    "squeeze from Saturday's $40,800 washout keeps running. "
    "The call is dead if BTC makes a daily close below $45,500, which "
    "would mean the rebound has failed and sellers are back in control."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
