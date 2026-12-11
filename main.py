"""Minimum Spanning Tree Blitz — exact MST total weight (Kruskal).

Grading harness (program/v1): reads the graph from /input/<id>.in
(the only file in /input) and writes the answer to /output/<id>.out.
Standard input is closed and standard output is not read there, so
file mode is tried first; stdin/stdout remains as a local fallback
for tests.

Input format: first line n m (vertex count, edge count; vertices
are 0-based), then m lines u v w. Answer: exact MST total weight,
or -1 when the graph is not connected.

Python 3.13, standard library only. Kruskal with union-find
(path halving + union by size); the sort is the C-level Timsort,
and input is parsed with a single C-level split.
"""

import os
import sys


def solve_bytes(data: bytes) -> str:
    parts = data.split()
    if not parts:
        return "-1"
    nums = list(map(int, parts))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        return "0"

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
        # Inline find with path halving: no function call per edge.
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

    return str(total) if taken == need else "-1"


def main() -> None:
    # Harness mode: /input/<id>.in -> /output/<id>.out
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join("/input", name), "rb") as fh:
                answer = solve_bytes(fh.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as fh:
                fh.write(answer + "\n")
        return
    # Local fallback: stdin -> stdout
    sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
