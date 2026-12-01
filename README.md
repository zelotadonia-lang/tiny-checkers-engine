# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zelotadonia-lang/tiny-checkers-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zelotadonia-lang/tiny-checkers-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in 4,096 bytes of
Python, standard library only, built for the make.fun competition
[tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: bitboard move generator (compulsory capture,
multi-jump, crowning ends the move), alpha-beta search with a transposition
table, killer moves, capture-first ordering and quiescence through all forced
captures, plus a material + piece-square evaluation. It searches to a fixed
node budget per phase (3,000 / 5,000 / 16,000 nodes), never to a clock, so
every trial replays deterministically. It talks to the env alone
(`POST /game`, `POST /move`) and makes no model calls.

Practice trial-0 (local, kit env): Elo ~1250, 4 wins / 17 draws / 3 losses
over 24 games against the house ladder.
