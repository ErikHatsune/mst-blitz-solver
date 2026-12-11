# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ErikHatsune/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ErikHatsune/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13 (standard
library only), written for the make.fun "Minimum Spanning Tree Blitz"
competition.

## How it runs

For each test, the program reads the graph from `/input/<id>.in` (the only
file in `/input`) and writes its answer to `/output/<id>.out`. Standard
input is closed and standard output is not read.

Input format: first line `n m`, then `m` lines `u v w` (0-based vertices,
`0 <= w < 2**62`). Output: exactly one line — the total weight of a minimum
spanning tree, or `-1` if the graph is not connected. A single vertex with
no edges is connected, answer `0`.

## Algorithm

Kruskal's algorithm with:

- byte-level input parsing (`bytes.split` + `map(int, ...)`), edges regrouped
  into `(weight, u, v)` tuples and sorted by weight;
- iterative union-find with path halving and union by size;
- early exit once `n - 1` tree edges are taken, plus a cheap
  `m < n - 1` disconnected shortcut.

All weights are exact Python integers — never floats — so totals past 2^63
and weights near 2^62 are handled exactly. Loops are skipped (they can never
join a tree) and repeated edges compete on weight like any other edge.

## Timing (local, Python 3.12, wall incl. interpreter startup)

- Public practice test (17,600 vertices / 50,600 edges): ~0.15 s (cap 1.5 s)
- Generated 50,000 vertices / 100,000 edges: ~0.28–0.40 s
- Generated dense case (390 vertices / 77,865 edges): ~0.14 s
- Generated long chain (49,800 vertices): ~0.16 s

## Files

- `main.py` — the solver
- `LICENSE` — MIT
