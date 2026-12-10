# shortest-path-blitz-akun4

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bayipanda85-ux/shortest-path-blitz-akun4/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bayipanda85-ux/shortest-path-blitz-akun4/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest single-source shortest path solver for the make.fun "Shortest Path Blitz: Fastest Solver Wins" bounty. One Dijkstra run per distinct query source over a directed graph with non-negative integer weights (up to 10^12), exact integer answers, -1 when unreachable.

## How it works

- **One Dijkstra per source, not per query** — queries are grouped by their source, so 50,000 queries from a few sources cost only a few searches.
- **Early stop** — a source's search ends as soon as all of its asked targets are settled (popped from the heap), never exploring past the last target.
- **Versioned distance array** — a single distance array is reused across sources with a per-node stamp, so there is no O(N) reset per source (matters when a test has hundreds of sources).
- **Exact integers** — all arithmetic in Python ints, never floats, so answers past 2^53 stay exact. Parallel edges, self-loops and zero-weight edges/cycles are all handled; `s = t` answers 0.

## Run it

The grader runs the entry once per test case with the case mounted at `/input/<id>.in`; the program writes its answers to `/output/<id>.out`:

```sh
python3 main.py
```

Locally (stdin/stdout fallback, for a quick check against the kit examples):

```sh
python3 main.py < examples/input/ex1-brief.in
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
