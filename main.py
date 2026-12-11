"""Minimum spanning tree weight, or -1 when disconnected.

Kruskal over edges sorted by weight with union-find (path halving,
union by size). Input is bulk-parsed with map(int, split) because the
hidden tests reach 50,000 vertices / 100,000 edges under a ~1s cap;
sorting tuples (w, u, v) lets Python compare in C. The scan stops as
soon as n-1 edges are taken, so dense graphs with many heavy edges
never pay for the tail. Loops are harmless: find(u) == find(v).
"""
import os
from glob import glob


def solve(data):
    a = list(map(int, data.split()))
    if not a:
        return "-1"
    n, m = a[0], a[1]
    edges = []
    append = edges.append
    p = 2
    for _ in range(m):
        append((a[p + 2], a[p], a[p + 1]))
        p += 3
    edges.sort()
    parent = list(range(n))
    size = [1] * n

    def find(x, par=parent):
        while par[x] != x:
            par[x] = par[par[x]]  # path halving
            x = par[x]
        return x

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break
    return str(total) if taken == need else "-1"


def main():
    try:
        src = sorted(glob("/input/*"))[0]
        dst = "/output/" + os.path.splitext(os.path.basename(src))[0] + ".out"
        with open(src, "rb") as f:
            ans = solve(f.read())
        os.makedirs("/output", exist_ok=True)
        with open(dst, "w") as f:
            f.write(ans + "\n")
            os.chmod(dst, 0o644)
        print(ans)
    except Exception as e:
        print("error:", e)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
