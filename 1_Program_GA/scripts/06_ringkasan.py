"""Ringkasan hasil: GA vs Greedy Search dan gap ke optimum A* (10 toko)."""
import sys, os, pathlib
RAKIT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAKIT))
os.chdir(RAKIT)
import numpy as np
import pandas as pd


frames = []
for merek in ("indomaret", "alfamart"):
    p = pathlib.Path(f"hasil/hasil_{merek}.csv")
    if p.exists():
        frames.append(pd.read_csv(p))
if not frames:
    sys.exit("Belum ada hasil. Jalankan scripts/05_runner.py dulu.")
df = pd.concat(frames, ignore_index=True)

baris = []
for (merek, gudang, n), g in df.groupby(["merek", "gudang", "n"]):
    d = (g["nn_km"] - g["ga_km"]).values          # > 0 berarti GA lebih pendek
    item = dict(merek=merek, gudang=gudang, n=n, jumlah=len(g),
                ga_rata_km=g["ga_km"].mean(), nn_rata_km=g["nn_km"].mean(),
                hemat_median_pct=float(np.median(100 * d / g["nn_km"].values)),
                ga_lebih_baik_pct=100 * float((d > 1e-9).mean()),
                ga_sama_pct=100 * float((np.abs(d) <= 1e-9).mean()),
                ga_kalah_pct=100 * float((d < -1e-9).mean()))
    if n <= 10 and g["astar_km"].notna().all():
        gap = 100 * (g["ga_km"] - g["astar_km"]) / g["astar_km"]
        item["gap_astar_rata_pct"] = float(gap.mean())
        item["optimal_pct"] = 100 * float((gap <= 1e-6).mean())
    baris.append(item)

ring = pd.DataFrame(baris)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
print(ring.round(3).to_string(index=False))
ring.round(4).to_csv("hasil/ringkasan.csv", index=False)
print("\nDisimpan di hasil/ringkasan.csv")

