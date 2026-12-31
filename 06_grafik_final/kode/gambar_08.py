"""Gambar 8 (hlm 6) | Porsi belanja warga dalam PDRB, 2019 dibanding 2025. Diurutkan dari penurunan terdalam."""
from gaya import *
from data import *

nama = urut(porsi[2019] - porsi[2025])
k = Kanvas(520, 355, "Porsi belanja warga dalam PDRB tujuh kabupaten, 2019 dan 2025", atas=28)
k.legenda((MUDA, "2019"), (UTAMA, "2025"))
batang_mendatar(k, nama, [([porsi[2019][x] for x in nama], MUDA), ([porsi[2025][x] for x in nama], UTAMA)], kiri=146,
                tulis=lambda v: angka(v, 0) + "%", ukuran=14.5, isi=.72)
k.simpan("Gambar 08")
simpan_data("Gambar 08", ["kabupaten", 2019, 2025, "selisih_poin_persen"], [(x, porsi[2019][x], porsi[2025][x], porsi[2025][x] - porsi[2019][x]) for x in nama])
