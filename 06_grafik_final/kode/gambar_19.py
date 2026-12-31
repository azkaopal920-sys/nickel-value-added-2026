"""Gambar 19 (hlm 13) | Ekonomi per orang dan belanja per orang, rata-rata sederhana per kelompok, 2021 = 100."""
from gaya import *
from data import *

NAMA, W = {"s": "Rata-rata smelter", "p": "Rata-rata pembanding"}, {"s": UTAMA, "p": "#8B938F"}
for berkas, tabel_, sumbu, ket in [("Gambar 19a", ekonomi_orang, (100, 150, 200, 250, 300), "Indeks PDRB riil per orang"),
                                   ("Gambar 19b", belanja_orang, (100, 105, 110, 115, 120), "Indeks belanja riil per orang")]:
    indeks = 100 * tabel_.div(tabel_[2021], axis=0)[list(range(2021, 2026))]      # indeks dulu, baru dirata-ratakan
    seri = {"s": dict(indeks.loc[SMELTER].mean()), "p": dict(indeks.loc[PEMBANDING].mean())}
    k = Kanvas(448, 330, ket + ", rata-rata smelter dan pembanding", atas=26)
    k.legenda(*[(W[x], NAMA[x]) for x in "sp"], garis=True)
    garis_tren(k, seri, W, sumbu)
    k.simpan(berkas)
    simpan_data(berkas, ["kelompok", 2021, 2022, 2023, 2024, 2025], [(NAMA[x], *seri[x].values()) for x in "sp"])
