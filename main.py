"""Bitcoin Closing Price on 7 December: one exact price call.

Writes a single-line Bitcoin price call for the Binance BTC/USDT daily
close on 7 December 2026, with one sentence of concrete reasoning.
Stdlib only: no network, no third-party imports.
"""

import os

ENTRY = (
    "$43,800 — BTC is holding above $43,500 support after the weekend dip "
    "and drifting sideways into the Monday close with no fresh catalyst."
)
# One exact price, one sentence of reasoning: the call names the concrete
# $43,500 support level and the sideways drift into the Monday close.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
