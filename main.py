"""Minimum Spanning Tree Blitz — exact MST total weight (Kruskal).

Reads one graph from standard input:
  first line: n m   (vertex count, edge count; vertices are 0-based)
  next m lines: u v w   (edge endpoints and integer weight)
Prints the exact total weight of the minimum spanning tree, or -1
when the graph is not connected.

Python 3.13, standard library only. Kruskal with union-find
(path compression + union by size); the sort is the C-level
Timsort, and input is parsed with a single C-level split.
"""

import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        sys.stdout.write("0")
        return

    # Parse edges straight from the int list: avoids per-edge
    # iterator/next overhead on million-edge inputs.
    edges = []
    append = edges.append
    idx = 2
    for _ in range(m):
        if idx + 2 >= len(nums):
            break
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if u != v:
            append((w, u, v))

    edges.sort()

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Inline find with path halving: no function call per edge,
        # which is the hot path on large inputs.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    sys.stdout.write(str(total) if taken == need else "-1")


if __name__ == "__main__":
    solve()
