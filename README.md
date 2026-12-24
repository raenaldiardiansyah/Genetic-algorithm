# Optimasi Rute Distribusi Barang ke Gerai Indomaret di Kota Bandung Menggunakan Algoritma Genetika

Tugas Besar Kecerdasan Buatan 2026–2027 · Dosen: Dr. Budhi Irawan, S.Si., M.T. · Universitas Telkom
Kelompok 10: Muhammad Nibroos Labiib · Muhammad Rafi Al Fauzan · Raenaldi Ardiansyah Sidik

Satu truk berangkat dari gudang, mengunjungi N gerai tepat satu kali, lalu kembali ke gudang. Algoritma Genetika sesuai materi kuliah *13 Algoritma Genetika* (kromosom permutasi, fitness invers, seleksi roulette wheel, one-point crossover, mutasi tukar gen; ditulis sendiri dengan numpy) mencari urutan kunjungan terpendek pada jaringan jalan asli Kota Bandung (OpenStreetMap), lalu dibandingkan dengan Greedy Search dan A\* Search dari materi kuliah.

## Isi repositori

| Folder | Isi |
|---|---|
| [`1_Program_GA/`](1_Program_GA/) | Kode Python (GA, pembanding, data, skrip eksperimen, tes, notebook demo) dan hasil eksperimen. Dokumentasi lengkap ada di [`1_Program_GA/README.md`](1_Program_GA/README.md). |
| [`2_Laporan/`](2_Laporan/) | Laporan sesuai template dosen (`.docx` dan `.pdf`) dan folder `screenshot/` berisi tangkapan layar program. |
| [`3_Presentasi/`](3_Presentasi/) | Slide presentasi 15 halaman (`.pptx` dan `.pdf`). |
| [`4_Kekurangan/`](4_Kekurangan/) | Daftar hal yang belum selesai terhadap ketentuan dosen (NIM, link Drive dan YouTube, video). |

## Menjalankan program

```
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
cd 1_Program_GA
pip install -r requirements.txt
pytest                                  # 16 passed
python scripts/demo_sintetis.py         # demo cepat tanpa internet
```

Notebook demo: buka `1_Program_GA/ga_demo.ipynb` di VS Code (ekstensi Python dan Jupyter), pilih kernel `.venv`, lalu klik **Run All**.

## Hasil utama

- 10 gerai: median penghematan GA terhadap Greedy Search 8,2% sampai 10,6% per gudang, dan mencapai optimum A\* Search di 42% sampai 65% skenario.
- 20 gerai: GA kalah dari Greedy Search di 95% sampai 100% skenario.
- 30 gerai: GA kalah dari Greedy Search di seluruh skenario. Penyebab yang paling mungkin, peluang roulette wheel dengan fitness invers hampir rata, sehingga rute pendek hampir tidak lebih sering terpilih (rincian di `1_Program_GA/README.md` bagian 9.2).

Data OpenStreetMap © OpenStreetMap contributors, lisensi ODbL.
