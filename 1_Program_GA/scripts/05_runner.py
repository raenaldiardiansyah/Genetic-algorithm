"""Langkah 4: jalankan GA, Greedy Search (dan A* untuk 10 toko)
pada semua skenario. Memakai banyak core CPU dan bisa DILANJUTKAN: hasil ditulis
per skenario ke hasil/hasil_<merek>.csv, skenario yang sudah ada dilewati.

Contoh:
    python scripts/05_runner.py --merek indomaret --jumlah 2     # uji cepat
    python scripts/05_runner.py --merek semua                    # eksperimen penuh
"""
import sys, os, pathlib, time, argparse
RAKIT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAKIT))
os.chdir(RAKIT)

from ga_rute import konfig
from ga_rute.ga import jalankan_ga
from ga_rute.baselines import greedy_search, a_star
from ga_rute.skenario import skenario_ke
from ga_rute.runner import muat_matriks, sudah_selesai, jalankan_dan_tulis

KOLOM = ["merek", "gudang", "n", "skenario", "seed", "ga_km", "nn_km", "astar_km",
         "waktu_ga_s", "rute_ga"]


def kerjakan(tugas):
    merek, g, n, k = tugas
    Ds, toko, seed = skenario_ke(muat_matriks(merek), g, n, k)
    t = time.time()
    rute, ga_km, _ = jalankan_ga(Ds, konfig.UKURAN_POP, konfig.GENERASI,
                                 p_c=konfig.P_C, p_m=konfig.P_M, seed=seed)
    waktu = time.time() - t
    _, nn_km = greedy_search(Ds)
    astar_km = round(a_star(Ds)[1], 4) if n <= 10 else ""
    urutan = toko[rute - 1] - konfig.JUMLAH_GUDANG      # nomor baris di data/<merek>.csv
    return dict(merek=merek, gudang=g + 1, n=n, skenario=k, seed=seed,
                ga_km=round(ga_km, 4), nn_km=round(nn_km, 4), astar_km=astar_km,
                waktu_ga_s=round(waktu, 2), rute_ga=" ".join(map(str, urutan)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--merek", default="semua", choices=["indomaret", "alfamart", "semua"])
    ap.add_argument("--jumlah", type=int, default=konfig.JUMLAH_SKENARIO)
    ap.add_argument("--proses", type=int, default=os.cpu_count())
    a = ap.parse_args()
    merek_list = ["indomaret", "alfamart"] if a.merek == "semua" else [a.merek]
    os.makedirs("hasil", exist_ok=True)

    for merek in merek_list:
        path = pathlib.Path(f"hasil/hasil_{merek}.csv")
        selesai = sudah_selesai(path)
        tugas = [(merek, g, n, k)
                 for g in range(konfig.JUMLAH_GUDANG)
                 for n in konfig.UKURAN
                 for k in range(1, a.jumlah + 1)
                 if (merek, g + 1, n, k) not in selesai]
        total = len(tugas)
        print(f"\n[{merek}] {len(selesai)} sudah selesai, {total} tersisa, {a.proses} proses")
        if not total:
            continue
        jalankan_dan_tulis(path, tugas, kerjakan, KOLOM, a.proses)
    print("\nSelesai. Hasil ada di folder hasil/.")


if __name__ == "__main__":
    main()
