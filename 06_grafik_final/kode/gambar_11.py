"""Gambar 11 (hlm 8) | Rata-rata sederhana bagian warga per kelompok, menurut lima periode."""
from gaya import *
from data import *

nama = [f"{a % 100}–{b % 100}" for a, b in PERIODE]
S, P = ([bagian_warga[p][L].mean() for p in PERIODE] for L in (SMELTER, PEMBANDING))
k = Kanvas(420, 222, "Rata-rata bagian warga daerah smelter dan pembanding menurut lima periode", atas=28)
k.legenda((UTAMA, "Smelter"), (ABU, "Pembanding"))
batang_tegak(k, nama, [(S, UTAMA), (P, ABU)], tulis=lambda v: angka(v, 0))
k.simpan("Gambar 11")
simpan_data("Gambar 11", ["periode", "rata_rata_smelter", "rata_rata_pembanding"], list(zip([f"{a}-{b}" for a, b in PERIODE], S, P)))
