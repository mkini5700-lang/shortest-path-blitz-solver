#!/usr/bin/env python3
"""Shortest Path Blitz: fastest exact solver.

For each query (s, t) of one case, write the least total weight of a
directed path from s to t, or -1 when t is unreachable.

The case is read from /input/<id>.in (the only file in /input) and the
answers are written to /output/<id>.out. Standard input and output are
not used. Weights are non-negative integers up to 10^12, so exact
integer Dijkstra with a binary heap is correct, including zero-weight
edges and zero-weight cycles; no floats anywhere, so answers past 2^53
stay exact.

Speed strategy (the bounty is scored on least CPU time among entries
that pass every hidden test):
- Parse the whole input at once with one bytes.split() + map(int, ...):
  far faster than per-line parsing for up to 60,000 edges and 50,000
  queries.
- Group queries by source and run Dijkstra once per distinct source,
  never once per query (the repeated-pairs test has 50,000 queries over
  only 25 pairs; the many-sources test has 291 sources, each still run
  once).
- Stop each Dijkstra as soon as every distinct target asked from that
  source is settled: a source's targets are usually a small slice of
  its reach, so the search never walks the graph past the last answer
  it owes.
- Skip the search entirely where the answer is already known: a source
  whose only target is itself answers 0 for every query, and a source
  with no outgoing edges (that is not itself asked) answers -1.
- Keep the distance array as a plain list of ints and bind heapq's
  push/pop locally; adjacency as a list of (neighbour, weight) lists.
  No per-node objects, no dict lookups on the hot path.

Usage (grading): python3 main.py            (reads /input, writes /output)
Usage (local):   python3 main.py <in> <out> (explicit files, for tests)
"""

import heapq
import os
import sys

INF = 10 ** 30


def dijkstra_until_settled(adj, n, s, targets):
    """Exact Dijkstra from s, stopping once every target is settled.

    Returns the distance list (INF where unreachable). Zero-weight
    edges and cycles are handled by plain Dijkstra: a stale heap entry
    (d != dist[u]) is skipped, and a node is only relaxed from its
    final distance. The search never walks past the last target it
    owes, so a source's targets — usually a small slice of its reach —
    bound the work.
    """
    heappush = heapq.heappush
    heappop = heapq.heappop
    INF = 10 ** 30

    dist = [INF] * n
    dist[s] = 0
    pending = set(targets)
    heap = [(0, s)]
    while heap and pending:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if u in pending:
            pending.discard(u)
            if not pending:
                break
        du = d
        for v, w in adj[u]:
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    return dist


def solve_case(numbers):
    """numbers: all ints of one case, flat. Returns answer lines."""
    it = iter(numbers)
    n = next(it)
    m = next(it)
    q = next(it)

    # Adjacency: adj[u] is a list of (v, w). Parallel edges are kept as
    # separate entries; Dijkstra naturally takes the lightest, and
    # keeping them all is what the edge-case tests require (first, last
    # or middle parallel edge may be the lightest).
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group query indices by source so each source is searched once.
    # by_source[s] = list of (query_index, target).
    by_source = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        group = by_source.get(s)
        if group is None:
            by_source[s] = [(qi, t)]
        else:
            group.append((qi, t))

    answers = [""] * q

    for s, group in by_source.items():
        # Distinct targets for this source. A query with s == t is
        # answered 0 by the search itself: dist[s] starts at 0 and s
        # is popped first.
        targets = set()
        for _, t in group:
            targets.add(t)

        if targets == {s}:
            # Every query from s asks for s itself: the empty path,
            # distance 0 — no search needed at all.
            for qi, _ in group:
                answers[qi] = "0"
            continue
        if not adj[s] and s not in targets:
            # No outgoing edges and the source itself is not asked:
            # nothing else is reachable from s.
            for qi, _ in group:
                answers[qi] = "-1"
            continue

        dist = dijkstra_until_settled(adj, n, s, targets)

        for qi, t in group:
            dt = dist[t]
            answers[qi] = str(dt) if dt != INF else "-1"

    return answers


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = argv[1] if len(argv) >= 2 else "/input"
        out_dir = "/output"
        names = sorted(os.listdir(in_dir))
        in_name = names[0]
        case_id = in_name[:-3] if in_name.endswith(".in") else in_name
        in_path = os.path.join(in_dir, in_name)
        out_path = os.path.join(out_dir, case_id + ".out")

    with open(in_path, "rb") as fh:
        data = fh.read()
    numbers = list(map(int, data.split()))

    answers = solve_case(numbers)

    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
