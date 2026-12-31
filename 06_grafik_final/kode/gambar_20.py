"""Gambar 20 (hlm 13) | Kenaikan belanja riil per orang tiap tahun, 2021-2025, menurut PDRB.
Skalanya sama dengan Gambar 21 supaya kedua sumber bisa dibandingkan langsung."""
from gaya import *
from data import *

nama = urut(laju_pdrb)
k = Kanvas(448, 246, "Kenaikan belanja riil per orang per tahun menurut PDRB", atas=28)
k.legenda((UTAMA, "Smelter"), (ABU, "Pembanding"))
batang_mendatar(k, nama, [([laju_pdrb[x] for x in nama], [ABU if x in PEMBANDING else UTAMA for x in nama])],
                tulis=lambda v: angka(v) + "%", terbesar=max(laju_pdrb.max(), laju_survei.max()))
k.simpan("Gambar 20")
simpan_data("Gambar 20", ["kabupaten", "kenaikan_per_tahun_persen"], [(x, laju_pdrb[x]) for x in nama])
