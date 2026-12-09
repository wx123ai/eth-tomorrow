#!/usr/bin/env python3
"""Write the sharpest one-to-two sentence ETH call for the next trading day.

Writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.

The call (194 characters, 2 sentences): direction down, one checkable
catalyst (the Federal Reserve's December 9 rate decision), and one exact
invalidation price ($1,500). Grounded 2026-12-09 ~11:00 CST: ETH traded
at $1,414.88 (CoinGecko), down ~15% on the week after the
post-quantum cryptography scare, having bounced off a weekend low of
$1,247 and briefly touched $1,500 on Monday before slipping back;
support sits at $1,407, resistance at $1,535.
"""
import os
from pathlib import Path

ENTRY = (
    "ETH falls tomorrow: the Fed's December 9 rate decision keeps risk "
    "appetite frozen after the quantum-scare selloff, and ETH rolls over "
    "from $1,415 toward $1,350. Wrong if ETH closes above $1,500."
)


def main():
    if not 1 <= len(ENTRY) <= 240 or ENTRY.count(".") != 2:
        raise SystemExit("entry must be one or two sentences of 1-240 characters")
    # The call must name its prices: where ETH is, where it is headed,
    # and the exact level that proves it wrong.
    if ENTRY.count("$") != 3:
        raise SystemExit("entry must name three dollar prices")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: what landed on disk must be byte-identical
    # to the entry, so a partial or corrupted write fails loudly.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
