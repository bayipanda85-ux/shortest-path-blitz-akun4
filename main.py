#!/usr/bin/env python3
"""Shortest Path Blitz — solver Dijkstra per sumber, Akun 4.

Membaca satu kasus dari /input/<id>.in dan menulis jawaban ke
/output/<id>.out. Tiap query (s, t) dijawab dengan bobot total terkecil
dari jalur berarah s -> t, atau -1 bila t tak terjangkau.

Strategi kecepatan:
- Satu kali Dijkstra per sumber yang berbeda (bukan per query), dan
  berhenti begitu semua target sumber itu sudah pasti (settled).
- Jarak disimpan dalam satu larik yang dipakai ulang antar sumber
  dengan cap (stamp) versi, jadi tidak ada reset O(N) per sumber.
- Query yang berulang untuk pasangan (s, t) yang sama dijawab dari
  satu kali hitung lewat pengelompokan per sumber.
"""

import os
import sys
from heapq import heappop, heappush


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency list: graph[u] = [(v, w), ...]; sisi paralel dipertahankan.
    graph = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        graph[u].append((v, w))

    # Kelompokkan query per sumber: src -> {target: [indeks, ...]}.
    by_src = {}
    for i in range(q):
        s, t = nums[pos], nums[pos + 1]
        pos += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    dist = [0] * n          # jarak sementara; berlaku bila stamp[u] == token
    stamp = [0] * n         # cap versi per node
    token = 0

    for s, targets in by_src.items():
        # Query s -> s selalu 0; pisahkan supaya tidak perlu jalan.
        self_idx = targets.pop(s, None)
        if self_idx is not None:
            for i in self_idx:
                ans[i] = 0
        if not targets:
            continue
        if not graph[s]:
            continue  # sumber tanpa sisi keluar: sisanya -1

        token += 1
        dist[s] = 0
        stamp[s] = token
        heap = [(0, s)]
        push = heappush
        pop = heappop
        pending = set(targets)  # target yang belum settled
        remaining = len(pending)
        dist_l = dist
        stamp_l = stamp
        graph_l = graph

        while heap and remaining:
            du, u = pop(heap)
            if stamp_l[u] != token or du != dist_l[u]:
                continue
            if u in pending:
                # Jarak u sudah final saat keluar heap: tulis jawabannya
                # langsung, tanpa putaran kedua atas semua target.
                pending.discard(u)
                remaining -= 1
                for i in targets[u]:
                    ans[i] = du
                if remaining == 0:
                    break
            for v, w in graph_l[u]:
                if v == u:
                    continue  # self-loop tak pernah memperbaiki jarak u
                nd = du + w
                if stamp_l[v] != token or nd < dist_l[v]:
                    dist_l[v] = nd
                    stamp_l[v] = token
                    push(heap, (nd, v))

    return "\n".join(str(a) for a in ans) + "\n"


def main() -> None:
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, os.path.splitext(name)[0] + ".out")
        with open(out_path, "w") as f:
            f.write(result)
    else:
        # Cadangan untuk uji lokal: baca stdin, tulis stdout.
        result = solve(sys.stdin.buffer.read())
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
