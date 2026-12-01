# Tiny Checkers Engine

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/slur-hunter/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/slur-hunter/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201):
alpha-beta with a transposition table, iterative deepening to a fixed
node budget per move (20,000 nodes), capture extension so a leaf never
has a forced capture pending, killer + history move ordering, and a
material + piece-square evaluation with endgame scaling. Deterministic:
no clock, no unseeded randomness. Plays every game of the trial
through the env at `MAKEFUN_ENV_URL`. The source is packed with zlib
to fit the 4,096-byte cap; the unpacker is the whole of `main.py`'s
first line.
