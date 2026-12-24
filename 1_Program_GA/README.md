
# Dokumentasi Proyek: Optimasi Rute Distribusi ke Gerai Indomaret di Kota Bandung dengan Algoritma Genetika

Tugas Besar Kecerdasan Buatan 2026–2027 · Dosen: Dr. Budhi Irawan, S.Si., M.T. · Universitas Telkom
Kelompok 10: Muhammad Nibroos Labiib · Muhammad Rafi Al Fauzan · Raenaldi Ardiansyah Sidik

> Dokumen ini merangkum seluruh pekerjaan: rancangan, data, kode, hasil, keterbatasan, dan langkah yang tersisa. Semua angka hasil diambil dari keluaran program yang dijalankan pada data Kota Bandung (OpenStreetMap).

---

## 1. Ringkasan

**Masalah.** Satu truk berangkat dari gudang, mengunjungi N gerai tepat satu kali, lalu kembali ke gudang. Tujuannya meminimalkan total jarak jalan. Karena ada jalan satu arah, jarak A→B bisa berbeda dari B→A, sehingga masalahnya adalah **TSP asimetris** (Traveling Salesman Problem, materi menyebut representasi permutasi untuk TSP) dengan satu kendaraan.

**Pendekatan.** Jarak jalan antar-titik dihitung dengan Uniform Cost Search (UCS). Urutan kunjungan dicari dengan **Algoritma Genetika (GA)** berkromosom permutasi yang mengikuti materi kuliah *13 Algoritma Genetika* (Dr. Budhi Irawan): fitness invers, seleksi roulette wheel, one-point crossover, dan mutasi tukar gen per gen. GA ditulis sendiri dengan numpy, tanpa pustaka GA. Hasilnya dibandingkan dengan Greedy Search dan A\* Search.

**Hasil utama (1.800 skenario).**

- **10 gerai:** median penghematan GA terhadap Greedy Search 8,2% sampai 10,6% per gudang, dan mencapai optimum A\* di 42% sampai 65% skenario (rata-rata 1,8% sampai 2,0% di atas optimum per merek).
- **20 gerai:** GA kalah dari Greedy di 95% sampai 100% skenario (median 17,4% sampai 25,4% lebih panjang).
- **30 gerai:** GA kalah dari Greedy di seluruh skenario (median 60,1% sampai 78,6% lebih panjang).
- **Penyebab yang paling mungkin:** dengan fitness invers f = 1/(L + 0,001), peluang roulette wheel hampir rata. Di populasi awal 30 gerai, rute terbaik hanya 1,34 kali lebih mungkin terpilih daripada rute terburuk (median 600 skenario), padahal ruang pencariannya 30! urutan. Dugaan ini belum diuji terpisah (bagian 9.2).

---

## 2. Kaitan dengan materi kuliah

Topik ini adalah opsi 3 Tugas Besar (Algoritma Genetika). GA mengikuti materi *13 Algoritma Genetika*; pembanding dan alat bantunya dari materi *AI sebagai Masalah Pelacakan* (Uninformed dan Informed Searching).

| Materi kuliah | Dipakai di proyek | Lokasi kode |
|---|---|---|
| Finding Route (Arad–Bucharest) | Masalah rute gudang → gerai → gudang pada peta jalan Bandung | seluruh proyek |
| State space | Keadaan = gerai yang sudah dikunjungi + posisi truk sekarang | `ga_rute/baselines.py` (`a_star`) |
| Uniform Cost Search | UCS dari satu titik ke semua titik untuk jarak jalan (fungsi networkx bernama `single_source_dijkstra_path_length`) | `ga_rute/data.py` (`bangun_matriks`) |
| Greedy Search, "pilihan terbaik lokal, tidak menjamin optimal" | Tiap langkah pergi ke gerai terdekat dari posisi truk. Penyesuaian untuk TSP, karena tujuannya bukan satu kota sehingga h(n) ke kota tujuan tidak ada | `ga_rute/baselines.py` (`greedy_search`) |
| A\* Search, heuristik admissible | Rute optimal 10 gerai, f(n) = g(n) + h(n) | `ga_rute/baselines.py` (`a_star`) |
| GA: representasi kromosom permutasi (untuk TSP) | Kromosom = urutan gerai 1..N | `ga_rute/ga.py` (`populasi_acak`) |
| GA: fitness untuk minimasi dengan transformasi invers | f = 1 / (panjang rute + 0,001) | `ga_rute/ga.py` (`nilai_fitness`) |
| GA: seleksi orang tua Roulette Wheel | P_i = fitness_i / total fitness, pilih area kumulatif yang memuat bilangan acak r | `ga_rute/ga.py` (`probabilitas_seleksi`, `roulette_wheel`) |
| GA: rekombinasi one-point crossover, r < Pc | Titik potong acak, dua anak per pasangan; bila r ≥ Pc induk diwariskan | `ga_rute/ga.py` (`crossover_satu_titik`, `jalankan_ga`) |
| GA: mutasi per gen, r < Pm, pertukaran gen | Gen terpilih ditukar posisinya dengan gen lain yang dipilih acak | `ga_rute/ga.py` (`mutasi_tukar_gen`) |
| GA: kriteria berhenti dan penyimpanan fitness terbaik | Berhenti pada generasi maksimum; rute terbaik tiap generasi dicatat, yang terbaik dari semua generasi menjadi hasil | `ga_rute/ga.py` (`jalankan_ga`) |

**Heuristik A\*.** h(n) = jumlah sisi masuk termurah ke setiap gerai yang belum dikunjungi, ditambah sisi masuk termurah ke gudang. Setiap gerai yang tersisa pasti dimasuki tepat sekali, jadi h(n) tidak pernah melebihi sisa jarak sebenarnya (admissible) dan A\* menghasilkan rute optimal.

**Satu penyesuaian yang tidak bisa dihindari.** Materi mencontohkan one-point crossover pada kromosom biner. Pada kromosom permutasi, menukar ekor secara langsung membuat gerai muncul dua kali. Karena itu gen sebelum titik potong diambil dari induk 1, lalu sisa posisi diisi gen induk 2 menurut urutannya dengan melewati gerai yang sudah ada. Titik potong, aturan r < Pc, dan dua anak per pasangan tetap sesuai materi.

---

## 3. Status pekerjaan

| Bagian | Status |
|---|---|
| Pengambilan data OSM, matriks jarak (UCS) | Selesai |
| GA (sesuai materi *13 Algoritma Genetika*) | Selesai, 16 tes lulus |
| Pembanding: Greedy Search, A\* Search | Selesai |
| Eksperimen utama (900 skenario per merek) | Selesai (dijalankan ulang 17 Des 2026) |
| Eksperimen parameter (Indomaret, 30 gerai, 36 kombinasi) | Selesai |
| Evaluasi sampai optimum (10 gerai) | Selesai |
| Visualisasi: grafik konvergensi, peta rute, GIF per generasi | Selesai (`scripts/11_visualisasi.py`, contoh di `hasil/`) |
| Slide presentasi (15 slide, sesuai panduan dosen) | Selesai ([Google Drive](https://drive.google.com/drive/folders/1kIxJQK-yEmx-IT9L8svW-edXmvM5DScY?usp=sharing)) |
| Laporan tugas besar (template dosen) | Selesai ([Google Drive](https://drive.google.com/drive/folders/1kIxJQK-yEmx-IT9L8svW-edXmvM5DScY?usp=sharing)); link YouTube belum diisi |
| Notebook demo, termasuk "Coba sendiri": isi gerai dan urutannya, lalu bandingkan dengan GA, Greedy, dan A\* | Selesai (`ga_demo.ipynb`) |
| Repositori GitHub | Selesai (github.com/raenaldiardiansyah/Genetic-algorithm) |
| Video YouTube (publik) | **Belum** |

---

## 4. Struktur proyek

```
Genetic-algorithm/1_Program_GA/
├── ga_demo.ipynb        Notebook demo: satu skenario, visual hasil eksperimen, coba gerai sendiri
├── ga_rute/
│   ├── ga.py            GA: fitness invers, roulette wheel, one-point crossover, mutasi tukar gen
│   ├── baselines.py     Greedy Search dan A* Search
│   ├── data.py          Unduh OSM, snap ke simpul jalan, matriks jarak (UCS)
│   ├── skenario.py      Zona gerai, pembuatan skenario (seed tetap), submatriks, skenario_ke
│   ├── runner.py        Bagian bersama 05: muat matriks, lanjutkan run, tulis CSV
│   ├── demo.py          Bagian "Coba sendiri" di notebook: tabel gerai dan perbandingan rute
│   ├── visual.py        Jalur rute di graf jalan, pemilihan bingkai GIF
│   └── konfig.py        Radius, ukuran, jumlah skenario, populasi, generasi, Pc, Pm
├── scripts/
│   ├── demo_sintetis.py          Demo GA pada data sintetis (tanpa OSM)
│   ├── 01_unduh_osm.py           Unduh batas kota, gerai, dan jalan dari OSM
│   ├── 02_bangun_matriks.py      Matriks jarak jalan + pengecekan zona
│   ├── 03_cek_radius.py          Tabel jumlah gerai per radius (lihat Lampiran A)
│   ├── 04_benchmark.py           Ukur waktu satu run GA (Lampiran A)
│   ├── 05_runner.py              Eksperimen utama (paralel, bisa dilanjutkan)
│   ├── 06_ringkasan.py           Tabel ringkasan
│   ├── 07_cek_ga_kalah.py        Skenario saat GA lebih panjang dari Greedy (Lampiran A)
│   ├── 09_eksperimen_parameter.py  Penyetelan populasi, Pc, Pm pada skenario terpisah
│   ├── 11_visualisasi.py         Peta rute, grafik konvergensi, GIF per generasi
│   └── 12_evaluasi_optimum.py    Evaluasi sampai optimum A* (10 gerai)
├── tests/               16 tes otomatis (pytest)
├── data/                gudang.csv, indomaret.csv, alfamart.csv, jalan_bandung.graphml, matriks_*.npy
├── hasil/               CSV hasil eksperimen dan ringkasan
└── requirements.txt
```

---

## 5. Lingkungan dan cara menjalankan

**Sistem yang dipakai:** Windows, VS Code, Python **3.13** (`.venv`, 16 tes lulus).

```
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
cd 1_Program_GA                         # semua path di dokumen ini relatif ke folder ini
pip install --default-timeout=100 --retries 10 -r requirements.txt
pytest                                  # 16 passed
```

**Urutan eksperimen dari nol:**

```
python scripts/01_unduh_osm.py          # sekali saja, bisa puluhan menit (butuh internet)
python scripts/02_bangun_matriks.py     # matriks jarak + cek jumlah gerai per zona
python scripts/09_eksperimen_parameter.py --merek indomaret --n 30   # pilih Pc, Pm, populasi
python scripts/05_runner.py --merek semua                 # GA, Greedy, A* (10 gerai)
python scripts/06_ringkasan.py                            # tabel ringkasan
python scripts/11_visualisasi.py --merek indomaret --gudang 1 --n 10 --k 1   # peta, konvergensi, GIF
python scripts/12_evaluasi_optimum.py                     # evaluasi sampai optimum (10 gerai)
```

Runner menulis hasil per skenario, sehingga bisa dihentikan (Ctrl+C) dan dilanjutkan dengan perintah yang sama. Hapus `hasil/hasil_<merek>.csv` bila ingin menjalankan ulang dari awal atau setelah mengubah parameter di `ga_rute/konfig.py`; tanpa itu hasil lama tetap dipakai. Satu kali GA (50 individu × 2.000 generasi) butuh sekitar 1,5 detik (median 1,4 sampai 1,6 detik).

---

## 6. Data

### 6.1 Sumber
| Data | Sumber | Keterangan |
|---|---|---|
| Gerai Indomaret | OpenStreetMap | **172 gerai** |
| Gerai Alfamart | OpenStreetMap | **144 gerai** (replikasi) |
| Jaringan jalan | OpenStreetMap (osmnx, `network_type="drive"`) | Batas Kota Bandung + buffer 2 km, komponen terhubung kuat terbesar |

Jumlah gerai berasal dari ukuran matriks jarak (175 dan 147 titik, masing-masing dikurangi 3 gudang). Slide proposal menyebut 173 dan 148; angka dari program yang benar dan dipakai di slide akhir. Jaringan jalan diunduh pada 21 Nov 2026 (`created_date` di `data/jalan_bandung.graphml`).

Lisensi data OSM: ODbL, atribusi "© OpenStreetMap contributors".

### 6.2 Pemrosesan gerai
1. Ambil semua fitur OSM dengan `shop=convenience` atau `shop=supermarket` di dalam batas Kota Bandung.
2. Saring berdasarkan nama, merek, atau operator yang memuat "indomaret" atau "alfamart" (huruf besar/kecil diabaikan).
3. Gerai yang terdaftar dua kali (misalnya titik dan bangunan) dalam jarak < 25 m digabung.
4. Setiap gerai di-*snap* ke simpul jalan terdekat. Jarak snap median sekitar 31 sampai 34 m, maksimum 298 m (Indomaret) dan 207 m (Alfamart).

### 6.3 Matriks jarak
Uniform Cost Search (networkx, bobot `length`) dari tiap simpul ke seluruh simpul lain. Matriks berukuran 175×175 (Indomaret) dan 147×147 (Alfamart), tiga baris pertama adalah gudang. Seluruh nilai terhingga. Selisih terbesar jarak A→B terhadap B→A: 3,40 km (Indomaret) dan 3,47 km (Alfamart), bukti bahwa jalan satu arah terbaca.

### 6.4 Gudang (simulasi)
Tiga titik, dipakai bersama oleh kedua merek agar perbandingan adil. **Bukan lokasi pusat distribusi asli perusahaan.**

| No | Nama | Lintang | Bujur |
|---|---|---|---|
| 1 | Gudang Timur (area Gedebage) | -6.9355 | 107.6855 |
| 2 | Gudang Barat (area Kopo) | -6.9478 | 107.5861 |
| 3 | Gudang Utara (area Setiabudi) | -6.8781 | 107.6033 |

**Alasan pemilihan lokasi.** Lokasi pusat distribusi Indomaret dan Alfamart di Bandung tidak dipublikasikan: tidak ada di OpenStreetMap maupun dataset terbuka (misalnya Kaggle), dan direktori publik hanya mencantumkan alamat kantor cabang yang belum tentu gudang. Karena itu tiga gudang dibuat sebagai titik simulasi:

- **Menyebar di tiga sisi kota** (timur, barat, utara) untuk menguji pola sebaran gerai yang berbeda. Zona 8 km antar-gudang tetap beririsan sebagian.
- **Dekat jalan utama dan kawasan yang cocok untuk gudang:** Gedebage (kawasan pergudangan dan akses tol di timur), Kopo (jalur arteri ke selatan-barat), Setiabudi (jalur utama ke utara).
- **Cukup gerai di sekitarnya:** setiap gudang punya 61 sampai 103 gerai dalam 8 km (tabel 6.5), cukup untuk skenario 30 gerai.
- **Sama untuk kedua merek,** agar perbandingan Indomaret dan Alfamart adil.

Akibatnya angka jarak tidak mewakili operasi nyata perusahaan; yang diuji adalah kinerja GA pada jaringan jalan asli. Jika koordinat gudang diganti, jalankan ulang `02_bangun_matriks.py` dan seluruh eksperimen (skrip 02 menolak jalan bila jumlah gudang tidak sama dengan `JUMLAH_GUDANG`).

### 6.5 Zona dan skenario
- **Zona:** gerai dengan jarak jalan ≤ **8 km** dari gudang (diambil nilai terkecil dari kedua arah). Radius dipilih dari tabel jumlah gerai per radius (target ≥ 45 gerai per sel). Pada 6 km, sebagian sel hanya berisi 36 gerai, terlalu sedikit untuk skenario 30 gerai.

| | Gudang 1 | Gudang 2 | Gudang 3 |
|---|---|---|---|
| Indomaret dalam 8 km | 67 | 67 | 103 |
| Alfamart dalam 8 km | 61 | 72 | 85 |

- **Skenario:** N gerai (10, 20, atau 30) dipilih acak tanpa pengembalian dari zona. Seed = `no_gudang × 100000 + N × 1000 + k`, dengan k = 1..100 (evaluasi) dan k = 101..120 (penyetelan parameter, gudang bergilir). Total: 3 ukuran × 3 gudang × 100 skenario = **900 per merek**.

---

## 7. Algoritma Genetika

Mengikuti flowchart SGA di materi: inisialisasi populasi → hitung fitness → (berhenti?) → seleksi orang tua → crossover → mutasi → ulangi. Satu hal berbeda dari contoh SGA di materi: SGA memakai kromosom biner, sedangkan di sini dipakai representasi **permutasi**, yang di tabel "Bentuk-bentuk Representasi Kromosom" pada materi disebut cocok untuk TSP. Karena itu program ini disebut Algoritma Genetika, bukan SGA.

| Komponen | Pengaturan | Rujukan di materi |
|---|---|---|
| Kromosom | Permutasi gerai 1..N (gudang tidak dikodekan) | Representasi permutasi untuk TSP |
| Populasi awal | 50 kromosom dibangkitkan acak; ukuran tetap tiap generasi | Inisialisasi populasi, ukuran populasi tetap |
| Fungsi objektif | Panjang rute L = d(G,t₁) + Σ d(tₖ,tₖ₊₁) + d(t_N,G), asimetris, diminimalkan | Fungsi objektif |
| Fitness | f = 1 / (L + 0,001) | Transformasi invers untuk minimasi, ditambah 0,001 agar penyebut tidak 0 |
| Seleksi orang tua | Roulette wheel: P_i = f_i / Σf; roda diputar 50 kali per generasi, pasangan diambil berurutan | Roulette Wheel Selection (tahapan 1–5) |
| Crossover | One-point, titik potong acak, **Pc = 0,6**; bila r < Pc dua anak dibentuk, bila tidak kedua induk diwariskan | Rekombinasi, aturan r < P_crossover |
| Mutasi | Per gen: bila r < **Pm = 0,01**, gen ditukar posisinya dengan gen lain yang dipilih acak | Skema mutasi berdasarkan gen, pertukaran gen |
| Penggantian | Generasi baru menggantikan seluruh populasi lama | Siklus SGA |
| Berhenti | Generasi maksimum = 2.000 (anggaran 100.000 evaluasi) | Kriteria berhenti: batas generasi |
| Hasil | Rute terbaik tiap generasi dicatat; yang terbaik dari semua generasi menjadi hasil akhir | Fitness terbaik tiap generasi disimpan dan dibandingkan di akhir |

**Pemilihan parameter.** Nilai dipilih lewat `scripts/09_eksperimen_parameter.py` dan hanya dari materi: populasi 10, 20, dan 50 (contoh ukuran populasi di materi), Pc 0,6 sampai 0,9, dan Pm 0,01 sampai 0,03. Pm 0,05 tidak dipakai karena pada 30 gerai melebihi batas atas materi 1/(jumlah gen dalam kromosom) = 1/30 ≈ 0,033 (bagian 9.3).

**Implementasi.** Seleksi dan crossover dikerjakan sekaligus untuk seluruh populasi dengan operasi numpy. Tes otomatis memeriksa contoh roulette wheel di slide (fitness 25, 10, 80, 85 dan bilangan acak 0,6; 0,1; 0,4; 0,8 memilih K4, K1, K3, K4), fitness invers, validitas anak crossover dan hasil mutasi, serta kebenaran A\*.

---

## 8. Pembanding

| Pembanding | Materi kuliah | Dipakai untuk | Catatan |
|---|---|---|---|
| Greedy Search | Informed Search | Semua ukuran | Tiap langkah ke gerai yang tampak paling dekat; cepat tetapi tidak menjamin optimal |
| A\* Search | Informed Search | 10 gerai | Optimum pasti; untuk 20 gerai ke atas ruang keadaannya terlalu besar |

**Ukuran hasil:** rata-rata jarak, median selisih GA terhadap Greedy, persentase skenario GA menang/kalah dari Greedy, dan selisih ke optimum A\* (10 gerai).

---

## 9. Hasil

### 9.1 GA vs Greedy dan A\* (100 skenario per baris)

`Hemat` = median (Greedy − GA) / Greedy × 100; **negatif berarti rute GA lebih panjang**. `Menang`, `Kalah` = persen skenario dengan rute GA lebih pendek atau lebih panjang dari Greedy (sisanya sama). `Optimal` = persen skenario 10 gerai dengan hasil GA sama dengan A\*.

| Merek | Gudang | N | GA rata² (km) | Greedy rata² (km) | Hemat (%) | Menang (%) | Kalah (%) | Gap A\* (%) | Optimal (%) |
|---|---|---|---|---|---|---|---|---|---|
| Alfamart | 1 | 10 | 33,960 | 38,021 | 10,55 | 96 | 2 | 0,868 | 64 |
| Alfamart | 1 | 20 | 65,398 | 53,901 | -21,55 | 3 | 97 |  |  |
| Alfamart | 1 | 30 | 113,269 | 63,697 | -78,59 | 0 | 100 |  |  |
| Alfamart | 2 | 10 | 29,527 | 32,993 | 9,56 | 89 | 6 | 1,698 | 45 |
| Alfamart | 2 | 20 | 55,239 | 46,331 | -18,71 | 1 | 99 |  |  |
| Alfamart | 2 | 30 | 90,656 | 56,894 | -60,06 | 0 | 100 |  |  |
| Alfamart | 3 | 10 | 31,390 | 34,494 | 9,05 | 78 | 12 | 2,835 | 52 |
| Alfamart | 3 | 20 | 61,133 | 48,622 | -25,40 | 1 | 99 |  |  |
| Alfamart | 3 | 30 | 101,404 | 59,641 | -68,82 | 0 | 100 |  |  |
| Indomaret | 1 | 10 | 35,274 | 39,152 | 9,02 | 96 | 1 | 1,405 | 65 |
| Indomaret | 1 | 20 | 65,296 | 55,115 | -17,40 | 5 | 95 |  |  |
| Indomaret | 1 | 30 | 113,655 | 66,702 | -70,16 | 0 | 100 |  |  |
| Indomaret | 2 | 10 | 30,956 | 34,386 | 8,74 | 89 | 4 | 2,632 | 42 |
| Indomaret | 2 | 20 | 61,223 | 50,154 | -20,91 | 3 | 97 |  |  |
| Indomaret | 2 | 30 | 99,695 | 61,708 | -62,28 | 0 | 100 |  |  |
| Indomaret | 3 | 10 | 31,573 | 34,966 | 8,23 | 91 | 4 | 2,050 | 47 |
| Indomaret | 3 | 20 | 61,107 | 49,723 | -22,23 | 0 | 100 |  |  |
| Indomaret | 3 | 30 | 102,979 | 63,114 | -61,34 | 0 | 100 |  |  |

**Kasus GA lebih panjang dari Greedy** (`scripts/07_cek_ga_kalah.py`): 1.216 dari 1.800 skenario. Pada 10 gerai 29 kasus (median 3,5% lebih panjang, terburuk 15,0%); 20 gerai 587 kasus (median 21,4%); 30 gerai seluruh 600 kasus (median 66,2%, terburuk 127,6%).

**Evaluasi sampai optimum (10 gerai, `scripts/12_evaluasi_optimum.py`).** Jumlah individu yang dievaluasi sampai rute terbaik GA pertama kali sama dengan optimum A\*: 50 individu awal + 50 individu baru per generasi. Median dan rata-rata hanya dari run yang mencapai optimum. Hasil GA pada 600 run ini identik dengan `hasil_<merek>.csv`.

| Merek | Gudang | Sukses (%) | Evaluasi median | Evaluasi rata² | Evaluasi maks |
|---|---|---|---|---|---|
| Alfamart | 1 | 64 | 21.250 | 26.956 | 96.850 |
| Alfamart | 2 | 45 | 17.400 | 26.584 | 99.850 |
| Alfamart | 3 | 52 | 30.450 | 37.895 | 94.350 |
| Indomaret | 1 | 65 | 17.100 | 25.950 | 94.000 |
| Indomaret | 2 | 42 | 29.000 | 36.298 | 98.250 |
| Indomaret | 3 | 47 | 28.100 | 34.670 | 91.950 |

Secara keseluruhan 52,5% dari 600 skenario 10 gerai mencapai optimum dalam anggaran 100.000 evaluasi, dengan median 24.900 evaluasi (generasi ke-497), sedangkan ruang solusinya 10! = 3.628.800 urutan.

### 9.2 Mengapa GA kalah pada 20 dan 30 gerai

Fitness invers membuat peluang roulette wheel sebanding dengan 1/L. Dalam satu populasi awal, rute terpanjang hanya 1,2 sampai 2,2 kali rute terpendek, sehingga peluang terpilih hampir rata. Tabel berikut memuat median dari 600 skenario per ukuran (50 rute acak per skenario):

| N | Rute terpendek (km) | Rute terpanjang (km) | Peluang rute terbaik | Peluang rute terburuk | Rasio (rentang) |
|---|---|---|---|---|---|
| 10 | 44,08 | 68,00 | 0,0257 | 0,0165 | 1,56 (1,30–2,17) |
| 20 | 88,70 | 125,87 | 0,0243 | 0,0171 | 1,42 (1,20–1,79) |
| 30 | 134,05 | 178,33 | 0,0235 | 0,0175 | 1,34 (1,21–1,63) |

Dengan 50 individu, peluang rata-ratanya 0,02. Makin banyak gerai, makin kecil keunggulan rute terbaik. Dua hal lain ikut berpengaruh: ruang pencarian yang jauh lebih besar (30! ≈ 2,65 × 10³² dibanding 10! = 3.628.800), dan rute terbaik yang bisa hilang karena anak menggantikan seluruh populasi. Pengaruh masing-masing belum diuji terpisah, jadi penjelasan ini masih dugaan. Pada 10 gerai GA lebih pendek dari Greedy di 78% sampai 96% skenario.

### 9.3 Eksperimen parameter (Indomaret, 30 gerai, 20 skenario terpisah, rata-rata 3 seed)

Semua kombinasi populasi {10, 20, 50} × Pc {0,6; 0,7; 0,8; 0,9} × Pm {0,01; 0,02; 0,03} (36 konfigurasi), anggaran 100.000 evaluasi (populasi 10 → 10.000 generasi; 20 → 5.000; 50 → 2.000). Semua nilai dari materi: populasi dari contoh di materi, Pc dari rentang 0,6–0,9, Pm dari rentang praktik 0,01–0,05 yang tidak melebihi 1/30. Nilai = rata-rata (Greedy − GA) / Greedy; **lebih besar lebih baik**. Delapan konfigurasi teratas:

| Populasi | Pc | Pm | Hemat rata² (%) | Median (%) | Detik per run |
|---|---|---|---|---|---|
| **50** | **0,6** | **0,01** | **-65,01** | -66,89 | 2,5 |
| 50 | 0,7 | 0,01 | -65,36 | -65,43 | 2,5 |
| 50 | 0,8 | 0,01 | -65,74 | -68,96 | 2,9 |
| 50 | 0,9 | 0,01 | -67,64 | -67,63 | 2,6 |
| 20 | 0,6 | 0,01 | -70,18 | -70,61 | 5,6 |
| 20 | 0,9 | 0,01 | -70,21 | -70,00 | 4,8 |
| 50 | 0,7 | 0,02 | -70,48 | -71,56 | 2,6 |
| 50 | 0,8 | 0,02 | -70,52 | -69,64 | 2,9 |

Rata-rata per faktor: Pm 0,01 / 0,02 / 0,03 = −70,1 / −72,5 / −73,9%; populasi 10 / 20 / 50 = −74,5 / −72,3 / −69,6%; Pc 0,6 sampai 0,9 = −72,1 sampai −72,2%. Bila dibandingkan pada skenario yang sama, populasi 50 lebih baik 4,9 poin daripada populasi 10 dan Pm 0,01 lebih baik 3,8 poin daripada Pm 0,03, keduanya di 20 dari 20 skenario. Beda Pc 0,6 dengan nilai Pc lain paling besar 0,1 poin, lebih kecil dari galat bakunya (0,2 sampai 0,4 poin), jadi Pc tidak terbukti berpengaruh. Konfigurasi terbaik (populasi 50, Pc 0,6, Pm 0,01) dipakai di eksperimen utama. Tidak ada konfigurasi dalam rentang materi yang mengalahkan Greedy pada 30 gerai. Daftar lengkap ada di `hasil/ringkasan_parameter_indomaret_n30.csv`.

---

## 10. Keterbatasan dan catatan jujur

1. **Data OSM tidak lengkap.** 172 dan 144 adalah jumlah gerai yang tercatat di OSM, bukan jumlah resmi gerai di Bandung.
2. **Gudang dan skenario adalah simulasi.** Lokasi gudang tidak mewakili pusat distribusi asli, dan daftar pesanan harian perusahaan tidak publik.
3. **Skenario dalam satu sel tidak sepenuhnya independen.** Skenario diambil dari zona yang sama (61 sampai 103 gerai), sehingga berbagi gerai.
4. **Hasil GA dapat berbeda tipis antar komputer.** GA memakai bilangan acak dan penjumlahan pecahan; selisih pembulatan di digit terakhir dapat mengubah pilihan roulette wheel. Hal ini belum diukur ulang untuk GA versi sekarang. Greedy dan A\* tidak terpengaruh.
5. **Satu run GA per skenario.** Variasi antar run bisa besar. Penggunaan beberapa seed dan pelaporan sebaran akan lebih kuat.
6. **Tidak ada optimum untuk 20 dan 30 gerai.** A\* hanya praktis sampai sekitar 12 gerai.
7. **Asumsi model.** Tidak ada kemacetan, jendela waktu, kapasitas truk, atau banyak truk; waktu bongkar muat tidak dihitung; jarak dari titik gerai ke simpul jalan (snap) diabaikan.
8. **Eksperimen parameter terbatas.** Hanya Indomaret, 30 gerai, 20 skenario, dan nilai yang disebut di materi.
9. **GA dengan operator dari materi lemah untuk rute 20 gerai ke atas** (bagian 9.2). Seluruh operator dan nilai parameter sengaja dibatasi pada materi kuliah; usulan pengembangan yang masih dalam materi: two-point atau multi-point crossover dan kriteria berhenti lain (stagnasi fitness, konvergensi populasi).

---

## 11. Kesesuaian dengan slide proposal dan materi kuliah

Revisi 30 Nov 2026: pembanding dan alat ukur diselaraskan dengan materi kuliah. Held-Karp diganti A\* Search (hasil optimum identik), patokan OR-Tools dan validasi TSPLIB dihapus, dan uji statistik diganti ukuran sederhana (rata-rata, median, persentase menang/kalah).

Revisi 16 Des 2026: GA diganti menjadi versi yang hanya memakai materi *13 Algoritma Genetika*. Operator sebelumnya (seleksi turnamen, Order Crossover, PMX, mutasi inversi, elitisme, penjaga keragaman, seleksi rank, dan GA + 2-opt) dihapus karena tidak ada di materi. Seluruh eksperimen, laporan, dan slide dijalankan dan disusun ulang. Hasil sebelum revisi tersimpan di riwayat git (branch `3` dan commit sebelum 16 Des 2026).

Revisi 17 Des 2026: seluruh isi dibatasi pada materi dosen. Ukuran populasi diganti dari 100 ke contoh di materi (10, 20, 50; terpilih 50 dengan 2.000 generasi), Pm 0,05 dikeluarkan dari uji parameter karena melebihi 1/(jumlah gen kromosom) pada 30 gerai, istilah pembanding mengikuti materi: Uniform Cost Search (dihitung dengan fungsi Dijkstra networkx, yang bekerja sama untuk satu titik asal) dan Greedy Search (disesuaikan untuk TSP: pilihan lokalnya adalah gerai terdekat dari posisi truk), dan rujukan di luar materi dihapus. Eksperimen dijalankan ulang.

Revisi 23 Des 2026: sebutan "SGA" dihapus dari nama algoritma karena materi menyatakan SGA selalu memakai representasi biner, sedangkan program ini memakai permutasi. Kode algoritma dan hasil tidak berubah.

---

## 12. Langkah yang tersisa

- [x] Skrip visualisasi: grafik konvergensi, peta rute di jaringan jalan asli (osmnx), GIF per generasi
- [x] Evaluasi sampai optimum untuk 10 gerai (bagian 9.1)
- [x] Alasan pemilihan tiga gudang (bagian 6.4)
- [x] Pembanding diselaraskan dengan materi kuliah (bagian 2)
- [x] GA diselaraskan dengan materi *13 Algoritma Genetika* (bagian 7)
- [x] Slide akhir 15 slide sesuai panduan dosen
- [x] Laporan (rancangan, hasil, keterbatasan)
- [x] Unggah ke GitHub (kode, `data/`, `hasil/`, README), atribusi OSM
- [x] Nama kelompok
- [ ] Isi NIM, kontribusi anggota, link Google Drive dan YouTube di laporan dan slide (rincian di `../4_Kekurangan/README.md`)
- [ ] Rekam video (maks. 10 menit) dan unggah ke YouTube (publik)

Catatan "minimal 100 sampel": kedua tafsiran terpenuhi, yaitu 172 dan 144 lokasi gerai, serta 100 skenario per kombinasi merek × gudang × ukuran.

---

## 13. Sumber dan atribusi

- Materi kuliah Kecerdasan Buatan (Dr. Budhi Irawan): *13 Algoritma Genetika* (Part 1) dan *AI sebagai Masalah Pelacakan* (Uninformed dan Informed Searching).
- OpenStreetMap contributors, lisensi ODbL.
- osmnx · networkx · numpy · pandas · matplotlib · pytest.

---

## Lampiran A. Skrip bantu

- `scripts/03_cek_radius.py`: tabel jumlah gerai per radius 6 sampai 20 km untuk tiap gudang (dasar pemilihan radius 8 km).
- `scripts/04_benchmark.py`: mengukur waktu satu run GA untuk 10, 20, dan 30 gerai (radius 10 km hanya untuk pengukuran waktu).
- `scripts/07_cek_ga_kalah.py`: daftar skenario saat rute GA lebih panjang dari Greedy.

## Lampiran B. Format file hasil

- `hasil/hasil_<merek>.csv`: `merek, gudang, n, skenario, seed, ga_km, nn_km, astar_km, waktu_ga_s, rute_ga`. `nn_km` = Greedy Search. Kolom `rute_ga` berisi nomor baris gerai (mulai 0) pada `data/<merek>.csv` menurut urutan kunjungan.
- `hasil/parameter_<merek>_n<N>.csv`: `konfig, skenario, gudang, seed_ke, km, detik` (Greedy bertanda `konfig = Greedy`).
- `hasil/ringkasan*.csv`: tabel ringkasan dari `06_ringkasan.py`, `09_eksperimen_parameter.py`, dan `12_evaluasi_optimum.py`.
