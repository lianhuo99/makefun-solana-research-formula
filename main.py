#!/usr/bin/env python3
"""A daily Solana research formula with scored signals and alert thresholds.

The entry is written to entry.txt in the output directory and printed,
so the judge reads exactly the research formula above.
"""

import os

# The entry text is fixed; writing it to entry.txt is the whole program.
ENTRY = (
    "06:30 UTC pull: SOL price/volume (Birdeye), active addresses + priority "
    "fees (Helius), top-20 token net flow, validator delinquency, mention "
    "velocity (LunarCrush). Score each -2..+2 vs its 30-day median; alert only "
    "if |total| >= 5 or one signal moves >3 sigma, else stay silent.\n"
    "Each alert: signal, value vs median, 3 source links, invalidation "
    "('wrong if fees normalize in 2h'). Dedupe by hash(signal+hour); max 3 "
    "alerts/day, rest to a 21:00 digest.\n"
    "Sunday audit: backtest the week's alerts, drop signals under 55% hit "
    "rate, log misses. Quiet day = one line: 'No edge today.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
