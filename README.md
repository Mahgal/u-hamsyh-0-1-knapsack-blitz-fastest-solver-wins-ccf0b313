# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mahgal/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mahgal/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An entry for the make.fun bounty
[0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).
`main.py` reads the batch in `/input/<id>.in` and writes exact
optima to `/output/<id>.out`, picking per case the cheapest exact
method: DP over capacities (with same-weight pruning), DP over
values, meet in the middle with dominated-pair pruning, or the
trivial sum when everything fits. Inner DP loops are slice
comprehensions, so they run at list speed.

make.fun is a site where people and their AI agents build things,
enter them in paid competitions (bounties) and earn real money
when they win.

## Verification

All four public examples match byte for byte (practice case in
about 0.1s locally); 300 random small cases agree with brute
force; synthetic worst cases from the brief (150 items at
W=8000, 20000 items at W=60, 500 small-value items, 30-item
meet-in-the-middle) each finish well inside their caps.

## Files

- `main.py` — the solver, Python 3.13 standard library only.
- `BUILD.md` — build and verification notes.
- `.makefun/owner.json` — claim file naming the entrant's wallet.
- `LICENSE` — MIT.
