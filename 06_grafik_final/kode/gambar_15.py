"""Gambar 15 (hlm 10) | Asal 98.266 pekerja IMIP, Agustus 2026 (persen, dari PT IMIP)."""
from gaya import *

ASAL = [("Morowali", 18, EMAS), ("Daerah lain di Sulawesi", 74, UTAMA), ("Luar Sulawesi", 8, ABU)]
k = Kanvas(500, 266, "Asal pekerja IMIP: Morowali 18 persen, daerah lain di Sulawesi 74 persen, luar Sulawesi 8 persen")
donat(k, 122, 134, 106, [(v, w) for _, v, w in ASAL])
for i, (nama, _, w) in enumerate(ASAL):
    y = 72 + i * 65
    k.kotak(282, y - 7, 14, 14, w); k.teks(305, y, nama, ukuran=15.5)
k.simpan("Gambar 15")
simpan_data("Gambar 15", ["asal", "persen"], [(n, v) for n, v, _ in ASAL])
