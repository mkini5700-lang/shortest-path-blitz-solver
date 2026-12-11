# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mkini5700-lang/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mkini5700-lang/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights — fast enough to win on CPU time, not just to pass.

For each query (s, t) it writes the least total weight of a directed path from s to t, or -1 when t is unreachable. Exact integers throughout (no floats), so answers past 2^53 stay exact; zero-weight edges and cycles are handled by Dijkstra, and parallel edges are all kept so the lightest always wins.

## How it is fast

- The whole case is parsed in one pass (`bytes.split()` + `map(int, ...)`).
- Queries are grouped by source: Dijkstra runs once per distinct source, never once per query (50,000 queries over 25 pairs cost 6 searches, not 50,000).
- Each search stops the moment every distinct target asked from that source is settled — it never walks the graph past the last answer it owes.
- Plain lists, local heap bindings, no per-node objects on the hot path.

## Run it

```sh
python3 main.py            # grading mode: reads /input/<id>.in, writes /output/<id>.out
python3 main.py in.txt out.txt   # local test mode
```

## Measured locally (this VM, Python 3.12)

All 4 public examples byte-identical to the kit reference. Practice test (13,003 nodes, 27,207 edges, 10,000 queries, 3 sources): 0.12 s. Stress cases built to mirror the hidden tests — 20,000-node chain with 10^11–10^12 weights, 21,003-node fan-out, 15,000-node sparse graph, 50,000 repeated-pair queries, zero-weight grid, 291-source many-graph case, no-edge case — all match an independent reference implementation and run in 0.04–0.20 s, against caps of 0.6–1.65 s.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mwmnmqpc&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
