"""Demo langkah 1: GA vs Greedy Search vs A* pada matriks jarak sintetis (tanpa OSM)."""
import sys, os, pathlib
RAKIT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAKIT))
os.chdir(RAKIT)
import numpy as np
import matplotlib
matplotlib.use("Agg")      # hanya menyimpan gambar, tidak perlu jendela
import matplotlib.pyplot as plt
from ga_rute import konfig
from ga_rute.ga import jalankan_ga
from ga_rute.baselines import greedy_search, a_star

rng = np.random.default_rng(42)
N = 10
D = rng.uniform(1, 10, size=(N + 1, N + 1))
np.fill_diagonal(D, 0)

_, opt = a_star(D)
_, nn = greedy_search(D)
rute, ga, riwayat = jalankan_ga(D, konfig.UKURAN_POP, 300, p_c=konfig.P_C, p_m=konfig.P_M, seed=0)

print(f"A* (optimal)       : {opt:.2f}")
print(f"Greedy Search      : {nn:.2f}")
print(f"GA                 : {ga:.2f}  (gap {100*(ga-opt)/opt:.2f}%)")
print("Rute GA            : G ->", " -> ".join(f"T{t}" for t in rute), "-> G")

plt.plot(riwayat, label="GA: rute terbaik per generasi")
plt.axhline(opt, color="green", linestyle="--", label="optimal (A*)")
plt.xlabel("Generasi")
plt.ylabel("Panjang rute terbaik")
plt.title("Konvergensi GA")
plt.legend()
plt.savefig("hasil/konvergensi_demo.png", dpi=150)
print("Grafik disimpan di hasil/konvergensi_demo.png")
