"""Gambar 14 (hlm 10) | Diagram: rantai ekspor tersambung penuh, UMKM setempat hanya lewat garis tipis."""
from gaya import *

TAHAP = [("Tambang", "Bijih digali di\nSulawesi dan Malut"), ("Smelter", "Diolah menjadi\nbahan baku baja"),
         ("Pelabuhan", "Dikirim dari dermaga\nkawasan industri"), ("Pembeli", "Dipakai pabrik baja\ndan baterai")]
k = Kanvas(928, 230, "Alur tambang, smelter, pelabuhan, pembeli, dengan UMKM lokal tersambung garis putus-putus")
for i, (judul, isi) in enumerate(TAHAP):
    x = i * 242
    k.kotak(x, 1, 202, 96, LATAR, 8, MUDA, 1.6)
    k.teks(x + 101, 24, judul, "tengah", 18, TUA, True)
    k.teks(x + 101, 62, isi, "tengah", spasi=1.4)
    if i < 3: k.panah(x + 206, 48, x + 238, SEDANG)
k.garis(343, 100, 343, 182, EMAS, 2.4, "5 6")
k.kotak(121, 186, 444, 44, "#F4EAD6", 8)
k.teks(343, 208, "3.000 UMKM Morowali, sekitar 30 menjadi pemasok", "tengah", 16, EMAS_TUA, True)
k.simpan("Gambar 14")
simpan_data("Gambar 14", ["ukuran", "nilai"], [("UMKM Morowali", 3000), ("Menjadi pemasok kawasan (sekitar)", 30)])
