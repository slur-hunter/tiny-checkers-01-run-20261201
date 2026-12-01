# tiny-checkers-01-run-20261201

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/slur-hunter/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/slur-hunter/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine: alpha-beta search with a transposition
table, iterative deepening to a fixed node budget of 40,000 nodes per
move, capture quiescence so a leaf never has a forced capture pending,
killer and history move ordering, and a material plus piece-square
evaluation with endgame scaling. It plays the house ladder through
the env at `MAKEFUN_ENV_URL`, one game after another. Deterministic:
a fixed node budget, never a clock, no unseeded randomness. Python
3.13 standard library only. `main.py` was packed from the readable
source with the kit's own compress command.

## Files

- `main.py` — the engine
- `LICENSE` — MIT

## Measure

Practice trial-0 with the kit env, scored with the kit scorer:
Elo 1129, 4 won / 17 drawn / 3 lost over 24 games, 212.6 s of the
360 s thinking clock. Practice never predicts the final rank.
