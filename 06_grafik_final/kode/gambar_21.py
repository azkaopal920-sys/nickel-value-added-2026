"""Gambar 21 (hlm 13) | Kenaikan pengeluaran riil per orang tiap tahun, 2021-2025, menurut survei Susenas (komponen IPM)."""
from gaya import *
from data import *

nama = urut(laju_survei)
k = Kanvas(448, 246, "Kenaikan pengeluaran riil per orang per tahun menurut survei", atas=28)
k.legenda((UTAMA, "Smelter"), (ABU, "Pembanding"))
batang_mendatar(k, nama, [([laju_survei[x] for x in nama], [ABU if x in PEMBANDING else UTAMA for x in nama])],
                tulis=lambda v: angka(v) + "%", terbesar=max(laju_pdrb.max(), laju_survei.max()))
k.simpan("Gambar 21")
simpan_data("Gambar 21", ["kabupaten", "kenaikan_per_tahun_persen"], [(x, laju_survei[x]) for x in nama])
