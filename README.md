# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Vins1206/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Vins1206/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,933 bytes of Python 3.13 stdlib: bitboard move
generation (compulsory captures, multi-jumps, crowning ends the move),
alpha-beta with a transposition table, history ordering and capture
extension, and the house's material + piece-square evaluation. It plays
the house ladder through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`), searching to a fixed node budget per move, never a clock,
so every trial replays move for move.

Run it with `MAKEFUN_ENV_URL` set: `python3 main.py`.
