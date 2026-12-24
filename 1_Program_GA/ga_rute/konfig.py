"""Pengaturan eksperimen di satu tempat."""
RADIUS_KM = 8            # zona toko di sekitar gudang (jarak jalan, km)
UKURAN = (10, 20, 30)    # jumlah toko per skenario
JUMLAH_GUDANG = 3
JUMLAH_SKENARIO = 100    # per kombinasi merek x gudang x ukuran
UKURAN_POP = 50           # contoh ukuran populasi di materi: 10, 20, 50; dipilih lewat 09_eksperimen_parameter
GENERASI = 2000          # 50 x 2000 = 100.000 evaluasi
P_C = 0.6                # probabilitas crossover (materi: umumnya 0,6-0,9); dipilih lewat 09_eksperimen_parameter
P_M = 0.01               # probabilitas mutasi per gen (materi: 0,01-0,05 dan tidak melebihi 1/jumlah gen kromosom)
