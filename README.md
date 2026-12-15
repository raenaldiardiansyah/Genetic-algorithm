# Optimasi Rute Distribusi Gerai Indomaret di Kota Bandung dengan Algoritma Genetika

Tugas Besar Kecerdasan Buatan 2026–2027 · Dosen: Dr. Budhi Irawan, S.Si., M.T. · Universitas Telkom
Kelompok 10: Muhammad Nibroos Labiib · Muhammad Rafi Al Fauzan · Raenaldi Ardiansyah Sidik

Satu truk berangkat dari gudang, mengunjungi N gerai tepat satu kali, lalu kembali ke gudang. Algoritma Genetika (ditulis sendiri dengan numpy) mencari urutan kunjungan terpendek pada jaringan jalan asli Kota Bandung (OpenStreetMap), lalu dibandingkan dengan Greedy Search, A\* Search, dan Hill Climbing dari materi kuliah.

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
pytest                                  # 20 passed
python scripts/demo_sintetis.py         # demo cepat tanpa internet
```

Notebook demo: buka `1_Program_GA/ga_demo.ipynb` dan jalankan semua sel dari folder `1_Program_GA`.

## Hasil utama

- GA lebih baik dari Greedy Search di seluruh 18 kombinasi merek × gudang × ukuran, dengan penghematan median 9,6% sampai 14,1%.
- Pada 10 gerai GA mencapai optimum A\* Search di 97% sampai 100% skenario.
- Pada 30 gerai GA masih kalah dari Greedy Search di 3% sampai 7% skenario (terjebak di local optimum).

Data OpenStreetMap © OpenStreetMap contributors, lisensi ODbL.
