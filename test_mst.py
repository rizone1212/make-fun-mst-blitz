"""Tests for main.py: brute-force reference (Prim, O(V^2)) on random
small graphs, plus hand cases and a large sparse benchmark."""

import random
import subprocess
import sys
import time


def run_solver(inp: str) -> str:
    p = subprocess.run(
        [sys.executable, "main.py"], input=inp.encode(),
        capture_output=True, cwd="/home/hatch/workspace/make-fun-mst-blitz",
    )
    assert p.returncode == 0, p.stderr.decode()
    return p.stdout.decode().strip()


def reference(n: int, edges) -> int:
    if n <= 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if u == v:
            continue
        adj[u].append((v, w))
        adj[v].append((u, w))
    INF = float("inf")
    dist = [INF] * n
    used = [False] * n
    dist[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        best = INF
        for i in range(n):
            if not used[i] and dist[i] < best:
                best = dist[i]
                u = i
        if u == -1:
            return -1
        used[u] = True
        total += best
        for v, w in adj[u]:
            if not used[v] and w < dist[v]:
                dist[v] = w
    return total


def to_input(n, edges):
    lines = [f"{n} {len(edges)}"]
    lines += [f"{u} {v} {w}" for u, v, w in edges]
    return "\n".join(lines) + "\n"


def test_random(trials=300):
    rng = random.Random(12345)
    for t in range(trials):
        n = rng.randint(1, 12)
        edges = []
        for _ in range(rng.randint(0, 30)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(-5, 20)
            edges.append((u, v, w))
        got = run_solver(to_input(n, edges))
        want = reference(n, edges)
        assert int(got) == want, (t, n, edges, got, want)
    print(f"random: {trials} cases OK")


def test_hand():
    cases = [
        ("1 0\n", "0"),
        ("2 1\n0 1 7\n", "7"),
        ("2 0\n", "-1"),
        ("3 3\n0 1 1\n1 2 2\n0 2 10\n", "3"),
        ("3 3\n0 1 -4\n1 2 -2\n0 2 5\n", "-6"),
        ("4 2\n0 1 1\n2 3 1\n", "-1"),
        ("3 4\n0 1 5\n0 1 2\n1 2 3\n0 0 99\n", "5"),
    ]
    for inp, want in cases:
        got = run_solver(inp)
        assert got == want, (inp, got, want)
    print("hand cases OK")


def bench():
    rng = random.Random(7)
    n, m = 20000, 200000
    edges = set()
    while len(edges) < m:
        u = rng.randrange(n)
        v = rng.randrange(n)
        if u != v:
            edges.add((u, v, rng.randint(1, 10 ** 6)))
    edges = list(edges)
    # ensure connectivity: a chain
    for i in range(n - 1):
        edges.append((i, i + 1, rng.randint(1, 100)))
    inp = to_input(n, edges)
    t0 = time.time()
    out = run_solver(inp)
    dt = time.time() - t0
    print(f"bench: n={n} m={len(edges)} -> {out} in {dt:.2f}s")


if __name__ == "__main__":
    test_hand()
    test_random()
    bench()
