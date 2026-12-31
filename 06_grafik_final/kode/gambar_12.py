"""Gambar 12 (hlm 9) | Air terjun: tambahan Rp100 ekonomi Morowali dipecah menjadi komponennya."""
from gaya import *
from data import *

m = isi100.loc["Morowali"]
LANGKAH = [("Tambahan\nekonomi", 100, UTAMA), ("Ekspor\nneto", m.ekspor_neto, SEDANG), ("Pabrik dan\nmesin", m.investasi, MUDA),
           ("Lainnya", m.lainnya, ABU), ("Belanja\nwarga", m.belanja, EMAS)]
k = Kanvas(520, 385, "Isi tambahan Rp100 ekonomi Morowali 2021 sampai 2025")
dasar, LEBAR, JARAK = k.h - 48, 84, 108
Y = lambda v: dasar - v / 100 * (dasar - 30)
sisa = 100                                     # tinggi awal batang berikutnya
for i, (nama, v, warna) in enumerate(LANGKAH):
    x = i * JARAK
    k.kotak(x, Y(sisa), LEBAR, max(3, Y(sisa - v) - Y(sisa)), warna)
    k.teks(x + LEBAR / 2, Y(sisa) - 13, "Rp" + angka(v, 1 if v < 10 else 0), "tengah", 16, tebal=True)
    k.teks(x + LEBAR / 2, k.h - 20, nama, "tengah")
    if i > 0: sisa -= v                        # batang pertama adalah total, jadi belum mengurangi
    if i < 4: k.garis(x + LEBAR, Y(sisa), x + JARAK, Y(sisa), ABU, 1.2, "3 4")
k.garis(0, dasar, 516, dasar)
k.simpan("Gambar 12")
simpan_data("Gambar 12", ["komponen", "rupiah"], [(n.replace("\n", " "), float(v)) for n, v, _ in LANGKAH])
