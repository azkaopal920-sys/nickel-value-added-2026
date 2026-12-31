"""Gambar 9 (hlm 7) | Temuan utama: dari tiap tambahan Rp100 PDRB, berapa yang menjadi belanja warga (2021-2025)."""
from gaya import *
from data import *

nama = urut(P100, besar_dulu=False)
k = Kanvas(928, 325, "Belanja warga dari tiap tambahan Rp100 PDRB, 2021 sampai 2025", atas=28)
k.legenda((EMAS, "Belanja warga"), (PUCAT, "Bagian lain"))
KIRI, PANJANG = 146, 700                      # panjang batang penuh = Rp100
st = k.h / len(nama)
for i, x in enumerate(nama):
    y, t = i * st + st * .16, st * .68
    k.teks(KIRI - 11, y + t / 2, x, "kanan", 15)
    k.kotak(KIRI, y, PANJANG, t, PUCAT)
    k.kotak(KIRI, y, PANJANG * P100[x] / 100, t, EMAS)
    k.teks(KIRI + PANJANG + 9, y + t / 2, "Rp" + angka(P100[x]), ukuran=17, tebal=True)
k.garis(KIRI, 0, KIRI, k.h)
k.simpan("Gambar 09")
simpan_data("Gambar 09", ["kabupaten", "belanja_warga_per_Rp100"], [(x, P100[x]) for x in nama])
