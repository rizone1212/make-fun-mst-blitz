[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rizone1212/make-fun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rizone1212/make-fun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

$2 bounty, free entry · ends Wed 16 Dec 2026 08:00 WIB · 10 places paid (1st $0.63)
Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

An exact MST solver in Python 3.13, standard library only. Reads one
graph from standard input and prints the exact total weight of its
minimum spanning tree, or `-1` when the graph is not connected.

## Input / output

```
n m
u v w
...
```

First line: vertex count `n`, edge count `m` (vertices are 0-based).
Next `m` lines: edge endpoints and integer weight. Prints one integer.

## Algorithm

Kruskal with union-find (path halving + union by size), tuned for the
timed runs:

- Input parsed with one C-level `split()` + `map(int, ...)` — no
  per-token Python parsing.
- Edges stored as `(weight, u, v)` tuples and sorted with the C-level
  Timsort.
- `find` is inlined in the Kruskal loop (no function call per edge),
  which is the hot path on large inputs.
- Self-loops are skipped at parse time; the loop stops as soon as
  `n - 1` edges are taken.

## Tests

`python3 test_mst.py` — hand cases (single vertex, disconnected,
negative weights, duplicate edges, self-loops), 300 random small
graphs checked against a brute-force Prim reference, and a benchmark
(20,000 vertices, ~220,000 edges, 0.47 s locally).

## License

MIT — see `LICENSE`.
