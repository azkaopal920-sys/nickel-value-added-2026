"""Gambar 5 (hlm 5) | Indeks PDRB riil tujuh kabupaten, 2021 = 100.
Indeks dipakai supaya daerah yang ukurannya jauh berbeda bisa dibandingkan lajunya."""
from gaya import *
from data import *

k = Kanvas(928, 300, "Indeks PDRB riil 2021 sampai 2025, 2021 = 100", atas=30)
k.legenda(*[(WARNA[x], x) for x in SEMUA], garis=True, jarak=14)
garis_tren(k, {x: {t: indeks_pdrb.loc[x, t] for t in range(2021, 2026)} for x in SEMUA}, WARNA, (100, 200, 300, 400, 500, 600), tebal=("Halmahera Tengah",))
k.simpan("Gambar 05")
simpan_data("Gambar 05", ["kabupaten", 2021, 2022, 2023, 2024, 2025], [(x, *[indeks_pdrb.loc[x, t] for t in range(2021, 2026)]) for x in SEMUA])
