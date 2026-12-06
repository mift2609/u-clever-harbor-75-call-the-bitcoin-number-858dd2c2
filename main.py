#!/usr/bin/env python3
"""Call the Bitcoin number — one price call for 00:00 UTC on 8 December 2026.

Stdlib only. Writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt) and chmods it 0644.
"""

import os
import stat

ENTRY = (
    "$41,900 at 00:00 UTC on 8 December 2026, because the 13.8% weekly "
    "sell-off is still unwinding through forced long liquidations and spot "
    "ETF outflows, and no catalyst before Monday absorbs the supply."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
