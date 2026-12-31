"""Gambar 30 (hlm 17) | Satu ikon = satu tungku smelter GNI. 5 dari 25 masih menyala menjelang PHK."""
from gaya import *

k = Kanvas(288, 186, "Lima dari 25 tungku GNI menyala, 20 padam")
for i in range(25):
    x, y = (i % 5) * 60.7, 2 + (i // 5) * 37; menyala = i < 5
    badan, tepi, dalam = (EMAS, EMAS_TUA, "#FBE3A6") if menyala else ("#C9D3CE", "#A9B5AF", "#E6ECE9")
    for e in (12, 21, 30): k.kotak(x + e, y, 3.6, 11, tepi)                                   # tiga elektroda
    k.jalur([(x + 3, y + 15), (x + 9, y + 9), (x + 36.6, y + 9), (x + 42.6, y + 15)], isi=tepi, tebal=0, tutup=True)   # tutup
    k.kotak(x + 1, y + 15, 43.6, 13, badan, 1.5); k.kotak(x + 5, y + 20.5, 35.6, 4.4, dalam, 1.5)   # badan dan bara
k.simpan("Gambar 30")
simpan_data("Gambar 30", ["status", "tungku"], [("Menyala", 5), ("Padam", 20)])
