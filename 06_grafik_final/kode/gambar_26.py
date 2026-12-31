"""Gambar 26 (hlm 16) | Emisi empat produsen nikel (juta ton), dari IEEFA 2024. Angka 2023 adalah batas atas."""
from gaya import *

k = Kanvas(448, 262, "Emisi empat produsen nikel: 15 juta ton pada 2023, 38,5 juta ton pada 2028 (perkiraan)")
batang_tegak(k, ["2023", "2028 (perkiraan)"], [([15, 38.5], [MUDA, UTAMA])], tulis=lambda v: angka(v, 1 if v % 1 else 0), ukuran=17, isi=.6)
k.simpan("Gambar 26")
simpan_data("Gambar 26", ["tahun", "juta_ton"], [(2023, 15), (2028, 38.5)])
