
# Dokumentasi Proyek: Optimasi Rute Distribusi ke Gerai Indomaret di Kota Bandung dengan Algoritma Genetika

Tugas Besar Kecerdasan Buatan 2026–2027 · Dosen: Dr. Budhi Irawan, S.Si., M.T. · Universitas Telkom
Kelompok 10: Muhammad Nibroos Labiib · Muhammad Rafi Al Fauzan · Raenaldi Ardiansyah Sidik

> Dokumen ini merangkum seluruh pekerjaan yang sudah dilakukan: rancangan, data, kode, hasil, keterbatasan, dan langkah yang tersisa. Semua angka hasil diambil dari keluaran program yang dijalankan pada data Kota Bandung (OpenStreetMap).

---

## 1. Ringkasan

**Masalah.** Satu truk berangkat dari gudang, mengunjungi N gerai tepat satu kali, lalu kembali ke gudang. Tujuannya meminimalkan total jarak jalan. Karena ada jalan satu arah, jarak A→B bisa berbeda dari B→A, sehingga masalahnya adalah **ATSP** (Asymmetric Traveling Salesman Problem) satu kendaraan.

**Pendekatan.** Ini adalah masalah *Finding Route* seperti contoh Arad–Bucharest di materi kuliah, tetapi pada jaringan jalan asli. Jarak jalan antar-titik dihitung dengan Uniform Cost Search (algoritma Dijkstra). Algoritma Genetika (ditulis sendiri dengan numpy, tanpa pustaka GA) mencari urutan kunjungan, lalu dibandingkan dengan Greedy Search, A\* Search, dan Steepest-Ascent Hill Climbing.

**Hasil utama.**

- GA lebih baik dari Greedy Search (*nearest neighbor*) di seluruh 18 kombinasi merek × gudang × ukuran. Rute GA lebih pendek sekitar 9,6% sampai 14,1% (median).
- Pada 10 toko, GA menemukan rute optimal (dibandingkan A\* Search) di 97% sampai 100% skenario.
- Pada 20 dan 30 toko, A\* terlalu lambat sehingga optimum tidak dihitung. GA dibandingkan dengan Greedy saja: GA lebih pendek di 93% sampai 100% skenario, tetapi kalah dari Greedy di 3% sampai 7% skenario 30 toko. **Semakin banyak toko, semakin sering GA terjebak di local optimum.**

---

## 2. Kaitan dengan materi kuliah

Topik ini adalah opsi 3 Tugas Besar (Algoritma Genetika). Pembanding dan alat bantunya diambil dari materi *AI sebagai Masalah Pelacakan* (Uninformed dan Informed Searching).

| Materi kuliah | Dipakai di proyek | Lokasi kode |
|---|---|---|
| Finding Route (Arad–Bucharest) | Masalah rute gudang → gerai → gudang pada peta jalan Bandung | seluruh proyek |
| State space | Keadaan = gerai yang sudah dikunjungi + posisi truk sekarang | `ga_rute/baselines.py` (`a_star`) |
| Uniform Cost Search | Dijkstra (UCS dari satu titik ke semua titik) untuk jarak jalan | `ga_rute/data.py` (`bangun_matriks`) |
| Greedy Search, "tidak menjamin optimal" | *Nearest neighbor*: selalu ke gerai terdekat berikutnya | `ga_rute/baselines.py` (`nearest_neighbor`) |
| A\* Search, heuristik admissible | Rute optimal 10 toko, f(n) = g(n) + h(n) | `ga_rute/baselines.py` (`a_star`) |
| Steepest-Ascent Hill Climbing, local optimum | 2-opt: coba semua tetangga, ambil perbaikan terbesar, berhenti di local optimum | `ga_rute/ga.py` (`perbaiki_2opt`) |
| Hill Climbing: *ways out* (lompatan besar) | GA mencari dengan banyak solusi sekaligus; mutasi berfungsi sebagai lompatan keluar dari local optimum | `ga_rute/ga.py` (`jalankan_ga`) |

**Heuristik A\*.** h(n) = jumlah sisi masuk termurah ke setiap gerai yang belum dikunjungi, ditambah sisi masuk termurah ke gudang. Setiap gerai yang tersisa pasti dimasuki tepat sekali, jadi h(n) tidak pernah melebihi sisa jarak sebenarnya (admissible) dan A\* menghasilkan rute optimal. Hasil A\* identik dengan hitungan optimum sebelumnya pada seluruh 1.800 skenario 10 toko.

---

## 3. Status pekerjaan

| Bagian | Status |
|---|---|
| Pengambilan data OSM, matriks jarak (UCS/Dijkstra) | Selesai |
| GA (OX, inversi, turnamen, elitisme, penjaga keragaman) | Selesai, 20 tes lulus |
| Pembanding: Greedy, A\*, GA + 2-opt (Hill Climbing) | Selesai |
| Eksperimen utama (900 skenario per merek) | Selesai |
| Eksperimen parameter (Indomaret, 30 toko) | Selesai (dijalankan ulang 30 Nov 2026 dengan patokan Greedy) |
| Evaluasi sampai optimum (10 toko) | Selesai |
| Visualisasi: grafik konvergensi, peta rute, GIF per generasi | Selesai (`scripts/11_visualisasi.py`, contoh di `hasil/`) |
| Slide presentasi (15 slide, sesuai panduan dosen) | Selesai (`../3_Presentasi/`) |
| Laporan tugas besar (template dosen) | Selesai (`../2_Laporan/`); unggah ke Google Drive belum |
| Notebook demo, termasuk pilih gudang dan gerai sendiri (dropdown) | Selesai (`ga_demo.ipynb`) |
| Repositori GitHub | Selesai (github.com/raenaldiardiansyah/Genetic-algorithm) |
| Video YouTube (publik) | **Belum** |

---

## 4. Struktur proyek

```
Genetic-algorithm/1_Program_GA/
├── ga_demo.ipynb        Notebook demo: satu skenario, visual hasil eksperimen, pilih gerai sendiri (widget)
├── ga_rute/
│   ├── ga.py            GA: populasi, turnamen, rank, OX, PMX, inversi, elitisme, 2-opt
│   ├── baselines.py     Greedy (nearest neighbor) dan A* Search
│   ├── data.py          Unduh OSM, snap ke simpul jalan, matriks jarak (Dijkstra/UCS)
│   ├── skenario.py      Zona toko, pembuatan skenario (seed tetap), submatriks, skenario_ke
│   ├── runner.py        Bagian bersama 05: muat matriks, lanjutkan run, tulis CSV
│   ├── visual.py        Jalur rute di graf jalan, pemilihan bingkai GIF
│   └── konfig.py        Radius, ukuran, jumlah skenario, populasi, generasi
├── scripts/
│   ├── demo_sintetis.py          Demo GA pada data sintetis (tanpa OSM)
│   ├── 01_unduh_osm.py           Unduh batas kota, toko, dan jalan dari OSM
│   ├── 02_bangun_matriks.py      Matriks jarak jalan + pengecekan zona
│   ├── 03_cek_radius.py          Tabel jumlah toko per radius (lihat Lampiran A)
│   ├── 04_benchmark.py           Ukur waktu satu run GA (Lampiran A)
│   ├── 05_runner.py              Eksperimen utama (paralel, bisa dilanjutkan)
│   ├── 06_ringkasan.py           Tabel ringkasan
│   ├── 07_cek_ga_kalah.py        Skenario saat GA lebih panjang dari Greedy (Lampiran A)
│   ├── 09_eksperimen_parameter.py  Penyetelan parameter pada skenario terpisah
│   ├── 11_visualisasi.py         Peta rute, grafik konvergensi, GIF per generasi
│   └── 12_evaluasi_optimum.py    Evaluasi sampai optimum A* (10 toko)
├── tests/               20 tes otomatis (pytest)
├── data/                gudang.csv, indomaret.csv, alfamart.csv, jalan_bandung.graphml, matriks_*.npy
├── hasil/               CSV hasil eksperimen dan ringkasan
└── requirements.txt
```

---

## 5. Lingkungan dan cara menjalankan

**Sistem yang dipakai:** Windows, VS Code, Python **3.13** (`.venv`, 20 tes lulus). Eksperimen utama dulu dijalankan dengan Python 3.12; lihat keterbatasan nomor 4.

```
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
cd 1_Program_GA                         # semua path di dokumen ini relatif ke folder ini
pip install --default-timeout=100 --retries 10 -r requirements.txt
pytest                                  # 20 passed
```

**Urutan eksperimen dari nol:**

```
python scripts/01_unduh_osm.py          # sekali saja, bisa puluhan menit (butuh internet)
python scripts/02_bangun_matriks.py     # matriks jarak + cek jumlah toko per zona
python scripts/05_runner.py --merek semua                 # GA, Greedy, A* (10 toko)
python scripts/05_runner.py --merek semua --lokal akhir   # GA + 2-opt di akhir
python scripts/06_ringkasan.py                            # tabel ringkasan
python scripts/09_eksperimen_parameter.py --merek indomaret --n 30
python scripts/11_visualisasi.py --merek indomaret --gudang 1 --n 10 --k 1   # peta, konvergensi, GIF
python scripts/12_evaluasi_optimum.py                     # evaluasi sampai optimum (10 toko)
```

Runner menulis hasil per skenario, sehingga bisa dihentikan (Ctrl+C) dan dilanjutkan dengan perintah yang sama. Satu kali GA (100 individu × 1.000 generasi) butuh sekitar 2 sampai 4 detik.

---

## 6. Data

### 6.1 Sumber
| Data | Sumber | Keterangan |
|---|---|---|
| Gerai Indomaret | OpenStreetMap | **172 gerai** |
| Gerai Alfamart | OpenStreetMap | **144 gerai** (replikasi) |
| Jaringan jalan | OpenStreetMap (osmnx, `network_type="drive"`) | Batas Kota Bandung + buffer 2 km, komponen terhubung kuat terbesar |

Jumlah gerai berasal dari ukuran matriks jarak (175 dan 147 titik, masing-masing dikurangi 3 gudang). Slide proposal menyebut 173 dan 148; angka dari program yang benar dan dipakai di slide akhir. Data diunduh sebelum 24 Nov 2026 (tanggal commit pertama data di repositori); tanggal unduh persisnya tidak tercatat.

Lisensi data OSM: ODbL, atribusi "© OpenStreetMap contributors".

### 6.2 Pemrosesan gerai
1. Ambil semua fitur OSM dengan `shop=convenience` atau `shop=supermarket` di dalam batas Kota Bandung.
2. Saring berdasarkan nama, merek, atau operator yang memuat "indomaret" atau "alfamart" (huruf besar/kecil diabaikan).
3. Gerai yang terdaftar dua kali (misalnya titik dan bangunan) dalam jarak < 25 m digabung.
4. Setiap gerai di-*snap* ke simpul jalan terdekat. Jarak snap median sekitar 31 sampai 34 m, maksimum 298 m (Indomaret) dan 207 m (Alfamart).

### 6.3 Matriks jarak
Uniform Cost Search (algoritma Dijkstra, networkx, bobot `length`) dari tiap simpul ke seluruh simpul lain. Matriks berukuran 175×175 (Indomaret) dan 147×147 (Alfamart), tiga baris pertama adalah gudang. Seluruh nilai terhingga. Selisih terbesar jarak A→B terhadap B→A: 3,40 km (Indomaret) dan 3,47 km (Alfamart), bukti bahwa jalan satu arah terbaca.

### 6.4 Gudang (simulasi)
Tiga titik, dipakai bersama oleh kedua merek agar perbandingan adil. **Bukan lokasi pusat distribusi asli perusahaan.**

| No | Nama | Lintang | Bujur |
|---|---|---|---|
| 1 | Gudang Timur (area Gedebage) | -6.9355 | 107.6855 |
| 2 | Gudang Barat (area Kopo) | -6.9478 | 107.5861 |
| 3 | Gudang Utara (area Setiabudi) | -6.8781 | 107.6033 |

**Alasan pemilihan lokasi.** Lokasi pusat distribusi Indomaret dan Alfamart di Bandung tidak dipublikasikan: tidak ada di OpenStreetMap maupun dataset terbuka (misalnya Kaggle), dan direktori publik hanya mencantumkan alamat kantor cabang yang belum tentu gudang. Karena itu tiga gudang dibuat sebagai titik simulasi:

- **Menyebar di tiga sisi kota** (timur, barat, utara) agar zona 8 km tiap gudang tidak bertumpuk dan menguji pola sebaran gerai yang berbeda.
- **Dekat jalan utama dan kawasan yang cocok untuk gudang:** Gedebage (kawasan pergudangan dan akses tol di timur), Kopo (jalur arteri ke selatan-barat), Setiabudi (jalur utama ke utara).
- **Cukup gerai di sekitarnya:** setiap gudang punya 61 sampai 103 gerai dalam 8 km (tabel 6.5), cukup untuk skenario 30 toko.
- **Sama untuk kedua merek,** agar perbandingan Indomaret dan Alfamart adil.

Akibatnya angka jarak tidak mewakili operasi nyata perusahaan; yang diuji adalah kinerja GA pada jaringan jalan asli. Jika koordinat gudang diganti, jalankan ulang `02_bangun_matriks.py` dan seluruh eksperimen (skrip 02 menolak jalan bila jumlah gudang tidak sama dengan `JUMLAH_GUDANG`).

### 6.5 Zona dan skenario
- **Zona:** gerai dengan jarak jalan ≤ **8 km** dari gudang (diambil nilai terkecil dari kedua arah). Radius dipilih dari tabel jumlah toko per radius (target ≥ 45 toko per sel). Pada 6 km, sebagian sel hanya berisi 36 toko, terlalu sedikit untuk skenario 30 toko.

| | Gudang 1 | Gudang 2 | Gudang 3 |
|---|---|---|---|
| Indomaret dalam 8 km | 67 | 67 | 103 |
| Alfamart dalam 8 km | 61 | 72 | 85 |

- **Skenario:** N toko (10, 20, atau 30) dipilih acak tanpa pengembalian dari zona. Seed = `no_gudang × 100000 + N × 1000 + k`, dengan k = 1..100 (evaluasi) dan k = 101..120 (penyetelan parameter, gudang bergilir). Total: 3 ukuran × 3 gudang × 100 skenario = **900 per merek**.

---

## 7. Algoritma Genetika

| Komponen | Pengaturan |
|---|---|
| Kromosom | Permutasi toko 1..N (gudang tidak dikodekan) |
| Fungsi biaya | Panjang rute = d(G,t₁) + Σ d(tₖ,tₖ₊₁) + d(t_N,G), asimetris |
| Populasi | 100 individu acak |
| Generasi | 1.000 (anggaran 100.000 evaluasi) |
| Seleksi | Turnamen k = 3 (pembanding: rank-based, tekanan 1,5) |
| Crossover | Order Crossover (OX), peluang 0,9; anak = induk 1 bila tidak di-crossover (pembanding: PMX) |
| Mutasi | Inversi satu potongan, **peluang 0,2 per individu** |
| Elitisme | 2 individu terbaik lolos langsung |
| Penjaga keragaman | Anak kembar dari individu yang sudah ada dimutasi (maks. 10 percobaan) sampai unik |
| Varian | GA + 2-opt (Hill Climbing) pada hasil akhir (`lokal="akhir"`) |

Implementasi: seleksi, OX, dan mutasi dikerjakan sekaligus untuk seluruh populasi dengan operasi numpy (sekitar 8 kali lebih cepat daripada versi loop Python, hasil identik dengan OX per-individu; ada tes yang membandingkannya).

**Temuan penting selama pengembangan.** Dengan mutasi 0,02 per individu dan tanpa penjaga keragaman, populasi 100 individu menyusut menjadi satu individu dalam sekitar 25 generasi dan GA tidak pernah mencapai optimum, sama seperti Hill Climbing yang terjebak di local optimum. Dengan mutasi 0,2 dan penjaga keragaman, pada uji sintetis 10 toko GA mencapai optimum A\* di 8 dari 8 uji. Tes `test_diversitas_dijaga_agar_tidak_macet` merekam perilaku ini.

---

## 8. Pembanding

| Pembanding | Materi kuliah | Dipakai untuk | Catatan |
|---|---|---|---|
| Nearest neighbor | Greedy Search | Semua ukuran | Selalu ke gerai terdekat berikutnya; cepat tetapi tidak menjamin optimal |
| A\* Search | Informed Search | 10 toko | Optimum pasti; untuk 20 toko ke atas ruang keadaannya terlalu besar |
| GA + 2-opt | Steepest-Ascent Hill Climbing | Semua ukuran | 2-opt khusus jarak asimetris, hanya pada hasil akhir |

**Ukuran hasil:** rata-rata jarak, median penghematan GA terhadap Greedy, persentase skenario GA menang/sama/kalah dari Greedy, dan selisih ke optimum A\* (10 toko).

---

## 9. Hasil

### 9.1 GA vs Greedy dan A\* (100 skenario per baris)

`Hemat` = median penghematan GA terhadap Greedy. `Menang`, `Kalah` = persen skenario dengan rute GA lebih pendek atau lebih panjang dari Greedy (sisanya sama). `Optimal` = persen skenario 10 toko dengan hasil GA sama dengan A\*.

| Merek | Gudang | N | GA rata² (km) | Greedy rata² (km) | Hemat (%) | Menang (%) | Kalah (%) | Gap A\* (%) | Optimal (%) |
|---|---|---|---|---|---|---|---|---|---|
| Alfamart | 1 | 10 | 33,665 | 38,021 | 10,98 | 96 | 0 | 0,000 | 100 |
| Alfamart | 1 | 20 | 47,180 | 53,901 | 11,99 | 100 | 0 | | |
| Alfamart | 1 | 30 | 57,175 | 63,697 | 9,60 | 97 | 3 | | |
| Alfamart | 2 | 10 | 29,060 | 32,993 | 11,61 | 93 | 1 | 0,057 | 98 |
| Alfamart | 2 | 20 | 40,498 | 46,331 | 11,99 | 99 | 1 | | |
| Alfamart | 2 | 30 | 51,182 | 56,894 | 10,06 | 96 | 4 | | |
| Alfamart | 3 | 10 | 30,584 | 34,494 | 11,43 | 88 | 1 | 0,100 | 97 |
| Alfamart | 3 | 20 | 42,661 | 48,622 | 11,27 | 98 | 2 | | |
| Alfamart | 3 | 30 | 52,683 | 59,641 | 10,78 | 95 | 5 | | |
| Indomaret | 1 | 10 | 34,817 | 39,152 | 10,62 | 96 | 0 | 0,000 | 100 |
| Indomaret | 1 | 20 | 47,591 | 55,115 | 13,39 | 100 | 0 | | |
| Indomaret | 1 | 30 | 58,305 | 66,702 | 12,56 | 94 | 6 | | |
| Indomaret | 2 | 10 | 30,186 | 34,386 | 11,52 | 97 | 0 | 0,000 | 100 |
| Indomaret | 2 | 20 | 43,023 | 50,154 | 14,12 | 98 | 2 | | |
| Indomaret | 2 | 30 | 54,178 | 61,708 | 12,06 | 93 | 7 | | |
| Indomaret | 3 | 10 | 30,954 | 34,966 | 10,20 | 96 | 0 | 0,032 | 99 |
| Indomaret | 3 | 20 | 43,425 | 49,723 | 12,07 | 95 | 5 | | |
| Indomaret | 3 | 30 | 55,733 | 63,114 | 11,93 | 93 | 7 | | |

**Evaluasi sampai optimum (10 toko, `scripts/12_evaluasi_optimum.py`).** Jumlah individu yang dievaluasi sampai rute terbaik GA pertama kali sama dengan optimum A\*: 100 individu awal + 98 anak per generasi. Rata-rata dan median hanya dihitung dari run yang mencapai optimum. Hasil GA pada 600 run ini identik dengan `hasil_<merek>.csv`.

| Merek | Gudang | Sukses (%) | Evaluasi median | Evaluasi rata² | Evaluasi maks |
|---|---|---|---|---|---|
| Alfamart | 1 | 100 | 3.138 | 5.602 | 38.320 |
| Alfamart | 2 | 98 | 4.706 | 11.929 | 78.696 |
| Alfamart | 3 | 97 | 2.844 | 4.731 | 73.404 |
| Indomaret | 1 | 100 | 3.285 | 4.561 | 26.952 |
| Indomaret | 2 | 100 | 2.746 | 4.869 | 44.298 |
| Indomaret | 3 | 99 | 2.550 | 5.602 | 50.178 |

Median sekitar 2.500 sampai 4.700 evaluasi (generasi ke-25 sampai ke-47), jauh di bawah anggaran 100.000, sedangkan 10! = 3.628.800 urutan.

**Kasus GA lebih panjang dari Greedy:** 44 dari 1.800 skenario (2,4%). Pada 10 toko: 2 kasus (kalah 0,6% sampai 1,4%); 20 toko: 10 kasus (1,3% sampai 3,2%); 30 toko: 32 kasus (median 2,7%, terburuk 10,8%).

### 9.2 GA murni vs GA + 2-opt / Hill Climbing (300 skenario per baris)

| Merek | N | Perbaikan rata² (%) | Perbaikan maks (%) | GA kalah dari Greedy | GA+2-opt kalah dari Greedy |
|---|---|---|---|---|---|
| Alfamart | 10 | 0,000 | 0,000 | 2 | 2 |
| Alfamart | 20 | 0,045 | 2,926 | 3 | 3 |
| Alfamart | 30 | 0,357 | 9,185 | 12 | 9 |
| Indomaret | 10 | 0,000 | 0,000 | 0 | 0 |
| Indomaret | 20 | 0,030 | 5,685 | 7 | 7 |
| Indomaret | 30 | 0,269 | 9,548 | 20 | 18 |

Hill Climbing di akhir hanya memberi perbaikan kecil: hasil GA umumnya sudah berada di local optimum 2-opt. Kelemahan GA pada 30 toko terletak pada proses pencariannya, bukan penyempurnaan akhir.

### 9.3 Eksperimen parameter (Indomaret, 30 toko, 20 skenario terpisah, rata-rata 3 seed)

Satu faktor diubah dari konfigurasi dasar, anggaran 100.000 evaluasi (populasi 50 → 2.000 generasi; populasi 200 → 500 generasi). Nilai = penghematan rata-rata dibanding Greedy; **lebih besar lebih baik**.

| Konfigurasi | Hemat rata² (%) | Median (%) | Lebih baik dari dasar (% skenario) | Detik per run |
|---|---|---|---|---|
| Populasi 50 | 12,35 | 12,18 | 60 | 3,1 |
| GA + 2-opt | 12,28 | 12,27 | 70 | 2,3 |
| PMX | 12,21 | 11,95 | 60 | 10,2 |
| **Dasar** (pop 100, mutasi 0,2, OX, turnamen) | **12,01** | 12,08 | – | 2,1 |
| Mutasi 0,02 | 11,48 | 10,84 | 50 | 3,1 |
| Mutasi 0,05 | 11,41 | 13,04 | 50 | 3,1 |
| Mutasi 0,1 | 11,37 | 10,69 | 35 | 2,7 |
| Populasi 200 | 8,90 | 8,67 | 15 | 1,5 |
| Mutasi 0,5 | 8,09 | 6,79 | 10 | 1,9 |
| Rank-based (tekanan 1,5) | −3,19 | −3,85 | 0 | 2,1 |

Empat konfigurasi teratas tidak dapat dibedakan secara meyakinkan: selisihnya hanya 0,1 sampai 0,35 poin, sedangkan simpangan antar skenario sekitar 6 poin. Konfigurasi dasar dipertahankan. Di antara nilai mutasi yang diuji, 0,2 terbaik. PMX 5 kali lebih lambat tanpa manfaat nyata. Seleksi rank-based pada tekanan 1,5 bahkan lebih buruk dari Greedy; temuan ini berlaku untuk pengaturan tersebut saja.

---

## 10. Keterbatasan dan catatan jujur

1. **Data OSM tidak lengkap.** 172 dan 144 adalah jumlah gerai yang tercatat di OSM, bukan jumlah resmi gerai di Bandung.
2. **Gudang dan skenario adalah simulasi.** Lokasi gudang tidak mewakili pusat distribusi asli, dan daftar pesanan harian perusahaan tidak publik.
3. **Skenario dalam satu sel tidak sepenuhnya independen.** Skenario diambil dari zona yang sama (61 sampai 103 gerai), sehingga berbagi gerai. Ini paling terasa pada sel dengan zona kecil.
4. **Hasil GA tidak sama persis (bit demi bit) antar komputer** untuk 20 dan 30 toko. GA sangat peka terhadap selisih hitungan di digit terakhir: perturbasi relatif 10⁻¹³ pada matriks mengubah hasil 30 toko di 5 dari 6 skenario uji, sampai sekitar 2,5%. Hasil Greedy, A\*, dan GA 10 toko identik di semua komputer. Kesimpulan stabil, angka rinci bergeser tipis. Karena itu eksperimen parameter (bagian 9.3) dijalankan ulang seluruhnya dalam satu lingkungan, dan hasil GA + 2-opt hanya valid dipasangkan dengan GA murni dari komputer yang sama.
5. **Satu run GA per skenario.** Variasi antar run bisa besar pada 30 toko. Penggunaan beberapa seed dan pelaporan sebaran akan lebih kuat.
6. **Tidak ada optimum untuk 20 dan 30 toko.** A\* hanya praktis sampai sekitar 12 toko, jadi pada 20 dan 30 toko seberapa jauh GA dari optimum tidak diketahui; GA hanya dibandingkan dengan Greedy.
7. **Kesetaraan model dengan asumsi slide.** Tidak ada kemacetan, jendela waktu, kapasitas truk, atau banyak truk (asumsi A1–A7 di slide); waktu bongkar muat tidak dihitung; jarak dari titik toko ke simpul jalan (snap) diabaikan.
8. **Eksperimen parameter terbatas.** Hanya Indomaret, 30 toko, 20 skenario, satu faktor sekali waktu (interaksi antarfaktor tidak diuji).
9. **GA makin sering terjebak di local optimum bila jumlah toko naik** (kalah dari Greedy di 3% sampai 7% skenario 30 toko).

---

## 11. Kesesuaian dengan slide proposal dan materi kuliah

Seluruh perbedaan dengan slide proposal sudah dibetulkan di slide akhir: jumlah gerai 172 dan 144, zona 8 km, gudang simulasi yang sama untuk kedua merek, mutasi inversi 0,2 dengan penjaga keragaman, hasil eksperimen parameter, serta peta rute dan GIF dari `scripts/11_visualisasi.py`.

Revisi 30 Nov 2026: pembanding dan alat ukur diselaraskan dengan materi kuliah. Held-Karp diganti A\* Search (hasil optimum identik), patokan OR-Tools dan validasi TSPLIB dihapus, dan uji statistik diganti ukuran sederhana (rata-rata, median, persentase menang/kalah). Hasil GA dan Greedy pada eksperimen utama tidak berubah.

---

## 12. Langkah yang tersisa

- [x] Skrip visualisasi: grafik konvergensi, peta rute di jaringan jalan asli (osmnx), GIF per generasi
- [x] Evaluasi sampai optimum untuk 10 toko (bagian 9.1)
- [x] Alasan pemilihan tiga gudang (bagian 6.4)
- [x] Pembanding diselaraskan dengan materi kuliah (bagian 2)
- [x] Slide akhir 15 slide sesuai panduan dosen
- [x] Laporan (rancangan, hasil, keterbatasan)
- [x] Unggah ke GitHub (kode, `data/`, `hasil/`, README), atribusi OSM
- [x] Nama kelompok
- [ ] Isi NIM, kontribusi anggota, link Google Drive dan YouTube di laporan dan slide (rincian di `../4_Kekurangan/README.md`)
- [ ] Rekam video (maks. 10 menit) dan unggah ke YouTube (publik)

Catatan "minimal 100 sampel": kedua tafsiran terpenuhi, yaitu 172 dan 144 lokasi gerai, serta 100 skenario per kombinasi merek × gudang × ukuran.

---

## 13. Sumber dan atribusi

- Materi kuliah Kecerdasan Buatan (Dr. Budhi Irawan): *AI sebagai Masalah Pelacakan* (Uninformed dan Informed Searching).
- OpenStreetMap contributors, lisensi ODbL.
- osmnx · networkx · numpy · pandas · matplotlib · ipywidgets · pytest.
- Russell, S. dan Norvig, P., 2021. *Artificial Intelligence: A Modern Approach*, edisi ke-4. Pearson (UCS, Greedy, A\*, Hill Climbing, Algoritma Genetika).
- Hart, P. E., Nilsson, N. J. dan Raphael, B., 1968. A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics* 4(2), hlm. 100–107 (A\*).
- Davis, L., 1985. Applying adaptive algorithms to epistatic domains. *Proceedings of IJCAI-85*, hlm. 162–164 (Order Crossover).
- Goldberg, D. E. dan Lingle, R., 1985. Alleles, loci, and the traveling salesman problem. *Proceedings of the First International Conference on Genetic Algorithms*, hlm. 154–159 (PMX).

---

## Lampiran A. Skrip bantu

- `scripts/03_cek_radius.py`: tabel jumlah toko per radius 6 sampai 20 km untuk tiap gudang (dasar pemilihan radius 8 km).
- `scripts/04_benchmark.py`: mengukur waktu satu run GA untuk 10, 20, dan 30 toko (radius 10 km hanya untuk pengukuran waktu).
- `scripts/07_cek_ga_kalah.py`: daftar skenario saat rute GA lebih panjang dari Greedy.

## Lampiran B. Format file hasil

- `hasil/hasil_<merek>.csv` (dan `_2opt.csv`): `merek, gudang, n, skenario, seed, ga_km, nn_km, astar_km, waktu_ga_s, rute_ga`. `nn_km` = Greedy (nearest neighbor). Kolom `rute_ga` berisi nomor baris gerai (mulai 0) pada `data/<merek>.csv` menurut urutan kunjungan.
- `hasil/parameter_<merek>_n<N>.csv`: `konfig, skenario, gudang, seed_ke, km, detik` (Greedy bertanda `konfig = Greedy`).
- `hasil/ringkasan*.csv`: tabel ringkasan dari `06_ringkasan.py` dan `09_eksperimen_parameter.py`.
