"""Gambar 22 (hlm 14) | Harga belanja rumah tangga, 2021 = 100.
Harga = belanja harga berlaku dibagi belanja harga konstan (deflator implisit)."""
from gaya import *
from data import *

k = Kanvas(928, 370, "Indeks harga belanja rumah tangga 2021 sampai 2025", atas=30)
k.legenda(*[(WARNA[x], x) for x in SEMUA], garis=True, jarak=14)
garis_tren(k, {x: {t: harga.loc[x, t] for t in range(2021, 2026)} for x in SEMUA}, WARNA, (100, 105, 110, 115, 120), tulis=angka, tebal=("Morowali", "Morowali Utara"))
k.simpan("Gambar 22")
simpan_data("Gambar 22", ["kabupaten", 2021, 2022, 2023, 2024, 2025], [(x, *[harga.loc[x, t] for t in range(2021, 2026)]) for x in SEMUA])
