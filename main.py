import os
import sys
from heapq import heapify, heappop, heappush


def solve() -> None:
    inp = os.environ.get("MAKEFUN_INPUT_DIR")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    data = None
    out_path = None
    if inp:
        try:
            for name in os.listdir(inp):
                if name.endswith(".in"):
                    data = open(os.path.join(inp, name), "rb").read()
                    if out:
                        out_path = os.path.join(out, name[:-3] + ".out")
                    break
        except OSError:
            pass
    if data is None:
        try:
            for name in os.listdir("/input"):
                if name.endswith(".in"):
                    data = open("/input/" + name, "rb").read()
                    out_path = "/output/" + name[:-3] + ".out"
                    break
        except OSError:
            pass
    if data is None:
        data = sys.stdin.buffer.read()

    a = list(map(int, data.split()))
    p = 0
    t = a[p]
    p += 1
    lines = []
    INF = 1 << 62
    pop = heappop
    push = heappush
    for _ in range(t):
        n = a[p]
        m = a[p + 1]
        s = a[p + 2]
        p += 3
        hubs = a[p:p + s]
        p += s

        if m == 0:
            lines.append(f"{s} 0")
            continue
        if s == n:
            p += 3 * m
            lines.append(f"{n} 0")
            continue

        adj = [[] for _ in range(n)]
        q = p
        for _ in range(m):
            u = a[q]
            adj[u].append((a[q + 2] << 13) | a[q + 1])
            q += 3
        p = q

        dist = [INF] * n
        done = bytearray(n)
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heap.append(h)
        heapify(heap)
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            done[u] = 1
            count += 1
            total += d
            for e in adj[u]:
                v = e & 8191
                if not done[v]:
                    nd = d + (e >> 13)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        lines.append(f"{count} {total}")

    text = ("\n".join(lines) + "\n").encode()
    if out_path is not None:
        with open(out_path, "wb") as f:
            f.write(text)
    else:
        sys.stdout.buffer.write(text)


if __name__ == "__main__":
    solve()
