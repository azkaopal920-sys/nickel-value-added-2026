"""Gambar 6 (hlm 5) | Pertumbuhan PDRB riil per tahun: Halmahera Tengah dibanding Tolitoli."""
from gaya import *
from data import *

TAHUN = [2022, 2023, 2024, 2025]
A, B = ([tumbuh.loc[x, t] for t in TAHUN] for x in ("Halmahera Tengah", "Tolitoli"))
k = Kanvas(448, 222, "Pertumbuhan ekonomi per tahun Halmahera Tengah dan Tolitoli", atas=28)
k.legenda((UTAMA, "Halmahera Tengah"), (ABU, "Tolitoli"))
batang_tegak(k, TAHUN, [(A, UTAMA), (B, ABU)])
k.simpan("Gambar 06")
simpan_data("Gambar 06", ["tahun", "halmahera_tengah", "tolitoli"], list(zip(TAHUN, A, B)))
