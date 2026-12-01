# Tiny Checkers Engine

The strongest checkers engine in 4 KB of Python — an 8x8 English draughts engine that plays the house ladder on make.fun.

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/huttey/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/huttey/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bitboard engine in a single `main.py` (4,096 bytes): alpha-beta search with a transposition table, killer moves, history heuristic and late-move reductions, iterative deepening on a fixed node budget, fully deterministic. Plays 8x8 English draughts against the house ladder via the make.fun env.

Play at https://make.fun/r/rsq9xkyh
