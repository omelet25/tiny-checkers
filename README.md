# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/omelet25/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/omelet25/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single Python file of at most 4,096 bytes: alpha-beta search with iterative deepening under a fixed node budget, capture extension and a transposition table, playing the house ladder through the trial env. Fully deterministic — the search never reads a clock and uses no randomness, so a replayed trial plays out identically.

## Run it

```sh
MAKEFUN_ENV_URL=<trial env url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=plucky-fox-59-3524&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
