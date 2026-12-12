import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    m = nums[1]
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    if n <= 450 and m > 20 * n:
        # Dense small graph: Prim O(n^2) on a min-edge matrix beats sorting.
        inf = float("inf")
        adj = [[inf] * n for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            if u != v and w < adj[u][v]:
                adj[u][v] = w
                adj[v][u] = w
        dist = adj[0][:]
        dist[0] = -1
        total = 0
        for _ in range(n - 1):
            best = min(d for d in dist if d >= 0)
            if best == inf:
                return -1
            bu = dist.index(best)
            dist[bu] = -1
            total += best
            row = adj[bu]
            dist = [d if d <= w else w for d, w in zip(dist, row)]
        return total
    # Kruskal: sort edge indices by weight (key cache, no packing pass);
    # weights stay exact ints (never float).
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(str(ans).encode() + b"\n")


if __name__ == "__main__":
    main()
