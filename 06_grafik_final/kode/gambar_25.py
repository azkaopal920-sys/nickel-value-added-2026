"""Gambar 25 (hlm 15) | Morowali tanpa kasus berat. Kasus berat dikeluarkan karena pencatatannya berubah sejak 2023."""
from gaya import *
from data import *

TAHUN = list(range(2019, 2026))
nilai = [pneu_ringan.loc["Morowali", t] for t in TAHUN]
k = Kanvas(420, 205, "Kasus pneumonia balita Morowali tanpa kasus berat per 1.000 balita")
batang_tegak(k, TAHUN, [(nilai, UTAMA)], tulis=lambda v: angka(v, 0), isi=.72)
k.simpan("Gambar 25")
simpan_data("Gambar 25", ["tahun", "per_1000_balita_tanpa_kasus_berat"], list(zip(TAHUN, nilai)))
