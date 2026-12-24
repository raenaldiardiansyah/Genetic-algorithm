import itertools
import numpy as np
from ga_rute.ga import (panjang_rute, panjang_populasi, nilai_fitness, probabilitas_seleksi,
                        roulette_wheel, crossover_satu_titik, mutasi_tukar_gen,
                        jalankan_ga, generasi_capai)
from ga_rute.baselines import greedy_search, a_star


def matriks_acak(n_toko, seed=1):
    rng = np.random.default_rng(seed)
    D = rng.uniform(1, 10, size=(n_toko + 1, n_toko + 1))  # asimetris
    np.fill_diagonal(D, 0)
    return D


def brute_force(D):
    n = D.shape[0] - 1
    return min(panjang_rute(D, np.array(p)) for p in itertools.permutations(range(1, n + 1)))


def permutasi_valid(baris, n):
    return sorted(baris.tolist()) == list(range(1, n + 1))


def test_fitness_invers_untuk_minimasi():
    f = nilai_fitness(np.array([0.0, 9.999, 4.999]))
    assert np.allclose(f, [1000.0, 0.1, 0.2])
    assert np.argmax(f) == 0                  # rute terpendek, fitness terbesar


def test_roulette_wheel_contoh_slide():
    # Contoh di slide: fitness 25, 10, 80, 85; random number 0,6; 0,1; 0,4; 0,8
    prob = probabilitas_seleksi(np.array([25.0, 10.0, 80.0, 85.0]))
    assert np.allclose(prob, [0.125, 0.05, 0.4, 0.425])
    pilih = roulette_wheel(prob, np.array([0.6, 0.1, 0.4, 0.8]))
    assert pilih.tolist() == [3, 0, 2, 3]     # K4, K1, K3, K4


def test_crossover_satu_titik_contoh():
    p1 = np.array([[1, 2, 3, 4, 5, 6]])
    p2 = np.array([[6, 5, 4, 3, 2, 1]])
    t = np.array([2])
    assert crossover_satu_titik(p1, p2, t).tolist() == [[1, 2, 6, 5, 4, 3]]
    assert crossover_satu_titik(p2, p1, t).tolist() == [[6, 5, 1, 2, 3, 4]]


def test_crossover_satu_titik_selalu_permutasi_valid():
    rng = np.random.default_rng(0)
    n, B = 12, 300
    p1 = np.array([rng.permutation(n) + 1 for _ in range(B)])
    p2 = np.array([rng.permutation(n) + 1 for _ in range(B)])
    t = rng.integers(1, n, size=B)
    anak = crossover_satu_titik(p1, p2, t)
    for i in range(B):
        assert permutasi_valid(anak[i], n)
        assert anak[i, :t[i]].tolist() == p1[i, :t[i]].tolist()   # kepala dari induk 1


def test_mutasi_tukar_gen():
    rng = np.random.default_rng(4)
    pop = np.array([rng.permutation(10) + 1 for _ in range(50)])
    assert (mutasi_tukar_gen(pop, 0.0, rng) == pop).all()           # Pm = 0: tidak berubah
    for p_m in (0.05, 1.0):
        hasil = mutasi_tukar_gen(pop, p_m, rng)
        assert all(permutasi_valid(r, 10) for r in hasil)
    assert (mutasi_tukar_gen(pop, 1.0, rng) != pop).any()


def test_panjang_populasi_sama_dengan_satu_per_satu():
    D = matriks_acak(6)
    rng = np.random.default_rng(3)
    pop = np.array([rng.permutation(6) + 1 for _ in range(5)])
    assert np.allclose(panjang_populasi(D, pop), [panjang_rute(D, r) for r in pop])


def test_a_star_sama_dengan_brute_force():
    D = matriks_acak(7)
    rute, total = a_star(D)
    assert np.isclose(total, brute_force(D))
    assert np.isclose(panjang_rute(D, rute), total)


def test_nn_tidak_lebih_baik_dari_optimal():
    D = matriks_acak(8)
    _, opt = a_star(D)
    _, nn = greedy_search(D)
    assert nn >= opt - 1e-9


def test_ga_hasil_valid_dan_rute_terbaik_disimpan():
    D = matriks_acak(8)
    _, opt = a_star(D)
    rute, hasil, riwayat = jalankan_ga(D, ukuran_pop=50, generasi=200, seed=5)
    assert permutasi_valid(rute, 8)
    assert np.isclose(panjang_rute(D, rute), hasil)
    assert len(riwayat) == 201                       # populasi awal + 200 generasi
    assert np.isclose(hasil, riwayat.min())          # hasil = terbaik dari semua generasi
    rng = np.random.default_rng(0)
    acak = np.mean([panjang_rute(D, rng.permutation(8) + 1) for _ in range(1000)])
    assert opt - 1e-9 <= hasil < acak                # tidak lebih baik dari optimum, lebih baik dari acak


def test_ga_deterministik_dengan_seed_sama():
    D = matriks_acak(9, seed=2)
    a = jalankan_ga(D, 40, 60, seed=3)
    b = jalankan_ga(D, 40, 60, seed=3)
    assert a[0].tolist() == b[0].tolist() and a[1] == b[1]


def test_callback_tidak_mengubah_hasil_dan_mencatat_per_generasi():
    D = matriks_acak(10, seed=8)
    catatan = []
    a = jalankan_ga(D, 50, 40, seed=2)
    b = jalankan_ga(D, 50, 40, seed=2, callback=lambda g, r, km: catatan.append((g, km)))
    assert a[0].tolist() == b[0].tolist() and a[1] == b[1]
    assert [g for g, _ in catatan] == list(range(41))
    assert np.allclose([k for _, k in catatan], b[2])


def test_generasi_capai():
    riwayat = np.array([12.0, 11.5, 10.0, 10.0])
    assert generasi_capai(riwayat, 10.0) == 2
    assert generasi_capai(riwayat, 9.0) == -1
