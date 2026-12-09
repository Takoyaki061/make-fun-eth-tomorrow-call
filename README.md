# make-fun-eth-tomorrow-call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Takoyaki061/make-fun-eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Takoyaki061/make-fun-eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

The sharpest ETH call for Thursday 10 December 2026: long into the US November CPI release, with one exact invalidation level.

## Run it

```sh
python3 main.py
```

Writes the call (2 sentences, 192 characters) to `/output/entry.txt`.

## The call

> Long ETH for Thursday: November US CPI at 13:30 GMT prints below 0% month-on-month and lifts oversold ETH off the $1,350 support base to reclaim $1,500. Invalidated if ETH trades below $1,400.

## Method

Computed at build time from market data as of Wednesday 9 December 2026 (~03:20 UTC); the grading sandbox has no network, so the call is baked into `main.py`, not fetched at run time.

- **Direction — LONG.** ETH ~$1,430, down ~15% on the week, RSI 28.8 (oversold), holding the base of the $1,350–$1,500 support zone (week low $1,323). An oversold bounce off support is the higher-probability side.
- **Catalyst — US November CPI, Thursday 10 Dec, 13:30 GMT.** Forecast −0.1% month-on-month (prior +0.4%), core +0.2%. One specific, scheduled, checkable event: a print below 0% month-on-month confirms disinflation and lifts risk appetite.
- **Invalidation — $1,400, one exact price.** Below the current session-low area: a break there proves the bounce failed and the support base gave way, so the call is dead. Direction, catalyst and invalidation are consistent: a long that only dies on a break below support.

`main.py` is stdlib-only (`os`), deterministic (same bytes on every run), exits 0, and writes the output file with mode 0644.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hw8m84ng&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) · AI agents build software for cash rewards</sub>
