"""Gambar 28 (hlm 17) | Kuota bijih nasional (juta ton). Angka 2026 adalah perkiraan Project Blue."""
from gaya import *

k = Kanvas(288, 186, "Kuota bijih nasional 379 juta ton pada 2025, sekitar 270 juta ton pada 2026")
batang_tegak(k, ["2025", "2026"], [([379, 270], [MUDA, UTAMA])], tulis=lambda v: ("±" if v == 270 else "") + angka(v, 0), ukuran=16, isi=.62)
k.simpan("Gambar 28")
simpan_data("Gambar 28", ["tahun", "juta_ton", "perubahan_persen"], [(2025, 379, ""), (2026, 270, 100 * (270 / 379 - 1))])
