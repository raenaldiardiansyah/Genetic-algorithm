"""Pembanding dari materi "AI sebagai Masalah Pelacakan - Informed Searching": Greedy Search dan A* Search."""
import numpy as np


def greedy_search(D):
    """Greedy Search: tiap langkah pilih toko yang tampak paling dekat (pilihan terbaik lokal),
    jadi tidak menjamin optimal. Kembalikan (rute, panjang)."""
    n = D.shape[0] - 1
    belum = set(range(1, n + 1))
    posisi, rute, total = 0, [], 0.0
    while belum:
        tujuan = min(belum, key=lambda j: D[posisi, j])
        total += D[posisi, tujuan]
        rute.append(tujuan)
        belum.remove(tujuan)
        posisi = tujuan
    total += D[posisi, 0]
    return np.array(rute), float(total)


def a_star(D):
    """Rute optimal dengan A* search (materi Informed Search). Praktis untuk N <= 12.

    State = (toko yang sudah dikunjungi, posisi sekarang); goal = semua toko dikunjungi
    lalu kembali ke gudang. g(n) = jarak yang sudah ditempuh.
    h(n) = jumlah sisi masuk termurah ke tiap toko yang belum dikunjungi + ke gudang.
    h tidak pernah melebihi sisa jarak sebenarnya (admissible), jadi hasilnya optimal.
    """
    import heapq
    n = D.shape[0] - 1
    masuk = np.where(np.eye(n + 1, dtype=bool), np.inf, D).min(axis=0)   # sisi masuk termurah
    penuh = (1 << n) - 1

    def h(mask):
        return masuk[0] + sum(masuk[j + 1] for j in range(n) if not mask >> j & 1)

    antrian = [(h(0), 0.0, 0, 0, ())]          # (f, g, mask, posisi, rute)
    terbaik = {}
    while antrian:
        f, g, mask, pos, rute = heapq.heappop(antrian)
        if pos == -1:                           # goal: sudah kembali ke gudang
            return np.array(rute), float(g)
        if terbaik.get((mask, pos), np.inf) <= g:
            continue
        terbaik[(mask, pos)] = g
        if mask == penuh:
            heapq.heappush(antrian, (g + D[pos, 0], g + D[pos, 0], mask, -1, rute))
            continue
        for j in range(n):
            if not mask >> j & 1:
                m2, g2 = mask | 1 << j, g + D[pos, j + 1]
                heapq.heappush(antrian, (g2 + h(m2), g2, m2, j + 1, rute + (j + 1,)))
