"""Gambar 24 (hlm 15) | Kasus pneumonia balita per 1.000 balita, 2019-2025, empat kabupaten Sulawesi Tengah."""
from gaya import *
from data import *

EMPAT = ["Morowali", "Morowali Utara", "Parigi Moutong", "Tolitoli"]
k = Kanvas(884, 370, "Kasus pneumonia balita per 1.000 balita 2019 sampai 2025", atas=30)
k.legenda(*[(WARNA[x], x) for x in EMPAT], garis=True)
garis_tren(k, {x: {t: pneu.loc[x, t] for t in range(2019, 2026)} for x in EMPAT}, WARNA, (0, 20, 40, 60, 80), tebal=("Morowali",))
k.simpan("Gambar 24")
simpan_data("Gambar 24", ["kabupaten"] + list(range(2019, 2026)), [(x, *[pneu.loc[x, t] for t in range(2019, 2026)]) for x in EMPAT])
