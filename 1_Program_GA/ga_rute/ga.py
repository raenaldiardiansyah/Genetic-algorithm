"""Algoritma Genetika untuk TSP asimetris satu truk, mengikuti materi kuliah
"13 Algoritma Genetika" (Dr. Budhi Irawan). Alurnya flowchart SGA di materi; kromosomnya
representasi permutasi, yang oleh materi disebut cocok untuk TSP (SGA di materi selalu biner):
fitness invers (masalah minimasi), seleksi orang tua roulette wheel,
rekombinasi one-point crossover dengan probabilitas Pc, dan mutasi per gen
(pertukaran gen) dengan probabilitas Pm. Iterasi berhenti pada generasi maksimum.

Konvensi:
- D adalah matriks jarak (N+1) x (N+1). Indeks 0 = gudang, 1..N = toko.
- Kromosom = representasi permutasi toko 1..N (gudang tidak dikodekan).
- Panjang rute = D[0,t1] + sum D[tk,tk+1] + D[tN,0]  (boleh asimetris).
"""
import numpy as np


def panjang_rute(D, rute):
    """Panjang satu rute (array berisi indeks toko)."""
    total = D[0, rute[0]] + D[rute[-1], 0]
    total += D[rute[:-1], rute[1:]].sum()
    return total


def panjang_populasi(D, pop):
    """Panjang semua rute sekaligus. pop berukuran (P, N)."""
    awal = D[0, pop[:, 0]]
    akhir = D[pop[:, -1], 0]
    tengah = D[pop[:, :-1], pop[:, 1:]].sum(axis=1)
    return awal + tengah + akhir


def populasi_acak(n_toko, ukuran, rng):
    """Inisialisasi populasi: kromosom dibangkitkan secara acak."""
    return np.array([rng.permutation(n_toko) + 1 for _ in range(ukuran)])


def nilai_fitness(panjang):
    """Tujuan meminimalkan panjang rute, jadi dipakai transformasi invers f = 1 / (h + 0,001)."""
    return 1.0 / (np.asarray(panjang, dtype=float) + 0.001)


def probabilitas_seleksi(fitness):
    """Roulette wheel: P_i = fitness_i / total fitness."""
    return fitness / fitness.sum()


def roulette_wheel(prob, r):
    """Pilih kromosom yang area probabilitas kumulatifnya memuat bilangan acak r di [0, 1]."""
    kumulatif = np.cumsum(prob)
    return np.minimum(np.searchsorted(kumulatif, r, side="right"), len(prob) - 1)


def crossover_satu_titik(p1, p2, titik):
    """One-point crossover untuk kromosom permutasi (banyak pasangan sekaligus).

    Gen sebelum titik potong diambil dari induk 1. Sisanya diisi gen induk 2 menurut
    urutannya, melewati toko yang sudah ada, supaya setiap toko tetap muncul sekali.
    p1, p2: (B, N). titik: (B,) bernilai 1..N-1.
    """
    n = p1.shape[1]
    pos = np.arange(n)[None, :]
    posisi_di_p1 = np.argsort(p1, axis=1)                     # kolom g-1 = posisi toko g di p1
    di_kepala = np.take_along_axis(posisi_di_p1, p2 - 1, axis=1) < titik[:, None]
    sisa = np.take_along_axis(p2, np.argsort(di_kepala, axis=1, kind="stable"), axis=1)
    geser = np.take_along_axis(sisa, (pos - titik[:, None]) % n, axis=1)
    return np.where(pos < titik[:, None], p1, geser)


def mutasi_tukar_gen(pop, p_m, rng):
    """Mutasi per gen: tiap gen diberi bilangan acak r; bila r < Pm, gen itu ditukar
    posisinya dengan gen lain yang dipilih acak."""
    hasil = pop.copy()
    n = pop.shape[1]
    baris, kolom = np.nonzero(rng.random(pop.shape) < p_m)
    lawan = (kolom + rng.integers(1, n, size=len(kolom))) % n     # posisi lain, selalu berbeda
    for i, a, b in zip(baris, kolom, lawan):
        hasil[i, a], hasil[i, b] = hasil[i, b], hasil[i, a]
    return hasil


def generasi_capai(riwayat, target, tol=1e-6):
    """Indeks pertama di riwayat yang panjangnya <= target (+tol), atau -1 bila tidak pernah."""
    capai = np.flatnonzero(np.asarray(riwayat) <= target + tol)
    return int(capai[0]) if len(capai) else -1


def jalankan_ga(D, ukuran_pop=50, generasi=2000, p_c=0.6, p_m=0.01, seed=0, callback=None):
    """Jalankan GA. Kembalikan (rute_terbaik, panjang_terbaik, riwayat).

    Tiap generasi: hitung fitness, seleksi orang tua dengan roulette wheel (diputar sebanyak
    ukuran populasi), pasangkan berurutan, crossover satu titik bila r < Pc (bila tidak,
    kedua induk diwariskan apa adanya), lalu mutasi tukar gen per gen bila r < Pm.
    Generasi baru menggantikan seluruh populasi lama.
    riwayat[g] = panjang rute terbaik di generasi g (g = 0 adalah populasi awal).
    Rute terbaik dari semua generasi disimpan dan menjadi hasil akhir.
    callback(generasi, rute_terbaik_generasi, panjang): opsional, untuk visualisasi.
    """
    rng = np.random.default_rng(seed)
    n = D.shape[0] - 1
    pop = populasi_acak(n, ukuran_pop, rng)
    m = ukuran_pop // 2                                          # jumlah pasangan orang tua
    terbaik, panjang_terbaik = None, np.inf
    riwayat = []

    for gen in range(generasi + 1):
        panjang = panjang_populasi(D, pop)
        i = int(np.argmin(panjang))
        riwayat.append(float(panjang[i]))
        if panjang[i] < panjang_terbaik:
            terbaik, panjang_terbaik = pop[i].copy(), float(panjang[i])
        if callback is not None:
            callback(gen, pop[i].copy(), float(panjang[i]))
        if gen == generasi:
            break

        prob = probabilitas_seleksi(nilai_fitness(panjang))
        induk = pop[roulette_wheel(prob, rng.random(ukuran_pop))]
        p1, p2 = induk[0:2 * m:2], induk[1:2 * m:2]
        titik = rng.integers(1, n, size=m)
        silang = (rng.random(m) < p_c)[:, None]
        anak = induk.copy()
        anak[0:2 * m:2] = np.where(silang, crossover_satu_titik(p1, p2, titik), p1)
        anak[1:2 * m:2] = np.where(silang, crossover_satu_titik(p2, p1, titik), p2)
        pop = mutasi_tukar_gen(anak, p_m, rng)

    return terbaik, panjang_terbaik, np.array(riwayat)
