"""Gambar 29 (hlm 17) | Kuota bijih Weda Bay Nickel (juta ton), dari Eramet dan Katadata."""
from gaya import *

k = Kanvas(288, 186, "Kuota Weda Bay Nickel 42 juta ton pada 2025, 12 juta ton pada 2026")
batang_tegak(k, ["2025", "2026"], [([42, 12], [MUDA, UTAMA])], tulis=lambda v: angka(v, 0), ukuran=16, isi=.62)
k.simpan("Gambar 29")
simpan_data("Gambar 29", ["tahun", "juta_ton", "perubahan_persen"], [(2025, 42, ""), (2026, 12, 100 * (12 / 42 - 1))])
