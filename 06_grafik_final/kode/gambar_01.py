"""Gambar 1 (hlm 2) | Ekonomi daerah dan belanja per orang, kenaikan riil 2021 ke 2025.
Batang mendatar, diurutkan dari terbesar. Skala kedua grafik berbeda, dan itu ditulis di subjudulnya."""
from gaya import *
from data import *

LEGENDA = [(UTAMA, "Kabupaten smelter"), (ABU, "Pembanding tanpa smelter")]
for berkas, nilai, ket in [("Gambar 01a", naik_pdrb, "Kenaikan PDRB riil 2021 ke 2025"),
                           ("Gambar 01b", naik_belanja_orang, "Kenaikan belanja riil per orang 2021 ke 2025")]:
    nama = urut(nilai)
    k = Kanvas(448, 205, ket, atas=30)
    k.legenda(*LEGENDA)
    batang_mendatar(k, nama, [([nilai[x] for x in nama], [ABU if x in PEMBANDING else UTAMA for x in nama])], tulis=lambda v: angka(v, 0) + "%")
    k.simpan(berkas)
    simpan_data(berkas, ["kabupaten", "kenaikan_persen"], [(x, nilai[x]) for x in nama])
