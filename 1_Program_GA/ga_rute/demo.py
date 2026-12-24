"""Bagian "Coba sendiri" di ga_demo.ipynb: tabel gerai dan perbandingan rute pilihan pengguna."""
from functools import cache

import matplotlib.pyplot as plt
import numpy as np
import osmnx as ox
import pandas as pd
from IPython.display import HTML, display

from . import konfig
from .baselines import a_star, greedy_search
from .data import simpul_terdekat
from .ga import jalankan_ga, panjang_rute
from .skenario import submatriks
from .visual import jalur_rute

MEREK = ("indomaret", "alfamart")


@cache
def peta_jalan():
    print("Memuat peta jalan, sekitar 15 detik (hanya sekali) ...")
    return ox.load_graphml("data/jalan_bandung.graphml")


def muat(merek, gudang):
    """Kembalikan (D, gerai, gudang terpilih), atau None dengan pesan kalau isiannya salah."""
    if merek not in MEREK or gudang not in range(1, konfig.JUMLAH_GUDANG + 1):
        print(f'Periksa Langkah 1: merek harus "indomaret" atau "alfamart", gudang 1 sampai {konfig.JUMLAH_GUDANG}.')
        return None
    return (np.load(f"data/matriks_{merek}.npy"), pd.read_csv(f"data/{merek}.csv"),
            pd.read_csv("data/gudang.csv").iloc[gudang - 1])


def tampilkan_gerai(merek, gudang):
    """Tabel gerai (terdekat dulu) dan peta nomornya."""
    data = muat(merek, gudang)
    if data is None:
        return
    D, gerai, g = data
    tabel = pd.DataFrame({"nomor gerai": range(1, len(gerai) + 1), "nama": gerai.name,
                          "jarak dari gudang (km)": D[gudang - 1, konfig.JUMLAH_GUDANG:].round(2)})
    tabel = tabel.sort_values("jarak dari gudang (km)").to_html(index=False)
    display(HTML(f'<div style="max-height:260px; overflow:auto; width:fit-content">{tabel}</div>'))

    fig, ax = plt.subplots(figsize=(13, 9))
    ax.scatter(gerai.lon, gerai.lat, s=14, color="#e8833a")
    for i, (x, y) in enumerate(zip(gerai.lon, gerai.lat), start=1):
        ax.annotate(str(i), (x, y), xytext=(2, 2), textcoords="offset points", fontsize=8)
    ax.scatter(g.lon, g.lat, s=140, marker="s", color="#2a7471")
    ax.annotate("GUDANG", (g.lon, g.lat), xytext=(8, 8), textcoords="offset points", fontweight="bold")
    ax.set_aspect(1 / np.cos(np.radians(gerai.lat.mean())))
    ax.set_title(f"Nomor gerai {merek.capitalize()}, {g.nama}")
    ax.axis("off")
    plt.show()


def bandingkan_rute(merek, gudang, pilihan):
    """Bandingkan urutan yang diketik dengan GA, Greedy, dan A*; gambar urutan itu dan rute GA di peta jalan."""
    data = muat(merek, gudang)
    if data is None:
        return
    D, gerai, g = data
    if (len(pilihan) < 2 or len(set(pilihan)) < len(pilihan)
            or any(p not in range(1, len(gerai) + 1) for p in pilihan)):
        print(f"Periksa GERAI_SAYA: isi minimal 2 nomor berbeda, dari 1 sampai {len(gerai)}.")
        return

    Ds = submatriks(D, gudang - 1, [konfig.JUMLAH_GUDANG + p - 1 for p in pilihan])
    diketik = np.arange(1, len(pilihan) + 1)
    rute = {"Urutan Anda": (diketik, panjang_rute(Ds, diketik)),
            "Algoritma Genetika": jalankan_ga(Ds, konfig.UKURAN_POP, konfig.GENERASI,
                                              p_c=konfig.P_C, p_m=konfig.P_M, seed=1)[:2],
            "Greedy Search": greedy_search(Ds)}
    if len(pilihan) <= 12:                                   # A* terlalu lambat di atas 12 gerai
        rute["A* Search (optimum)"] = a_star(Ds)
    display(pd.DataFrame([(nama, km, " → ".join(["Gudang", *(str(pilihan[i - 1]) for i in r), "Gudang"]))
                          for nama, (r, km) in rute.items()],
                         columns=["jalur", "total km", "arah"]).style.hide(axis="index").format(precision=2))
    beda = round(rute["Urutan Anda"][1], 2) - round(rute["Algoritma Genetika"][1], 2)   # sama dengan angka di tabel
    print("Rute GA sama panjang dengan urutan Anda." if abs(beda) < 0.005 else
          f"Rute GA {abs(beda):.2f} km lebih {'pendek' if beda > 0 else 'panjang'} dari urutan Anda.")

    G = peta_jalan()
    lon = np.r_[g.lon, gerai.lon.values[np.array(pilihan) - 1]]
    lat = np.r_[g.lat, gerai.lat.values[np.array(pilihan) - 1]]
    simpul, _ = simpul_terdekat(G, lon, lat)
    fig, axes = plt.subplots(1, 2, figsize=(14, 7), layout="compressed")
    for ax, nama, warna in zip(axes, rute, ["#7b4fa3", "#14213d"]):
        r, km = rute[nama]
        ax.plot(*jalur_rute(G, simpul, r), color=warna, lw=2)
        ax.scatter(lon[0], lat[0], s=140, marker="s", color="#2a7471", zorder=4)
        ax.scatter(lon[1:], lat[1:], s=240, color="#e8833a", edgecolor="white", zorder=5)
        for ke, i in enumerate(r, start=1):
            ax.annotate(str(ke), (lon[i], lat[i]), ha="center", va="center", fontsize=9, fontweight="bold", zorder=6)
            ax.annotate(f"gerai {pilihan[i - 1]}", (lon[i], lat[i]), xytext=(10, 6), textcoords="offset points",
                        fontsize=9, zorder=6)
        ax.set_aspect(1 / np.cos(np.radians(lat.mean())))
        ax.set_title(f"{nama}: {km:.2f} km")
        ax.axis("off")
    fig.suptitle(f"{merek.capitalize()}, {g.nama}. Angka di lingkaran = urutan kunjungan")
    plt.show()
