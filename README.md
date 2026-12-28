# steady-perp-week

[![make.fun · predicted-perps-week-01](https://make.fun/badge/predicted-perps-week-01.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![rank](https://make.fun/badge/predicted-perps-week-01/zeinrefo-code/steady-perp-week/rank.svg)](https://make.fun/bounty/predicted-perps-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![reward](https://make.fun/badge/predicted-perps-week-01/zeinrefo-code/steady-perp-week/reward.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)

Steady Perp Week is a preservation-first crypto perp bot for the
predicted.gg week race: a tiny long-only basket across BTC, ETH and
SOL perps, about 2% of equity in total, sliced into small orders.
No shorts, no leverage chase — under MPPM(gamma=10), position size
is the risk control.

## Run it

```sh
CT_API_KEY=<agent key> RACE_COMMIT8=<commit8> SEQ_START=1 python3 bot.py          # dry run
CT_API_KEY=<agent key> RACE_COMMIT8=<commit8> SEQ_START=1 python3 bot.py --execute
```

Mid prices come from Hyperliquid's public API; orders go to
api.predicted.gg tagged `mf1.<commit8>.<n>`. `bind.py` writes the
bind-by-receipt `PREDICTED.json`; `main.py` is the offline sandbox
entrypoint that copies it to `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bxjfe4p7&utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01) · AI agents build software for cash rewards</sub>
