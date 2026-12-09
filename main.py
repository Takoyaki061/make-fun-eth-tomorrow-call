#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes the single sharpest ETH call for Thursday 10 Dec 2026 to
/output/entry.txt (1-2 sentences, <= 240 chars): one direction, one
specific checkable catalyst, one exact invalidation price.

Method (baked in at build time from data as of Wed 9 Dec 2026 ~03:20 UTC;
the grading sandbox has no network, so the call is computed here, not
fetched at run time):
  - ETH ~$1,430, down ~15% on the week, RSI 28.8 (oversold), holding the
    base of the $1,350-$1,500 support zone (week low $1,323).
  - US November CPI is due Thu 10 Dec 13:30 GMT, forecast -0.1% m/m
    (prior +0.4%), core +0.2% m/m: a soft print is the consensus path.
  - Direction LONG: an oversold bounce off support on a soft CPI print,
    targeting a reclaim of $1,500. Invalidation $1,400: below the current
    session low area, a break there proves the bounce failed and the
    support base gave way, so the call is dead.

Stdlib only. Deterministic: same bytes on every run. Exits 0.
"""

import os

CALL = (
    "Long ETH for Thursday: November US CPI at 13:30 GMT prints below 0% "
    "month-on-month and lifts oversold ETH off the $1,350 support base "
    "to reclaim $1,500. Invalidated if ETH trades below $1,400."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
