"""Gambar 7 (hlm 6) | Porsi belanja warga dalam PDRB Halmahera Tengah, 2019 dan 2025 (harga berlaku)."""
from gaya import *
from data import *

k = Kanvas(448, 226, "Porsi belanja warga Halmahera Tengah tahun 2019 dan 2025", atas=26)
k.legenda((EMAS, "Belanja warga"), (UTAMA, "Bagian lain dari ekonomi"))
for x, t in [(112, 2019), (336, 2025)]:
    v = porsi.loc["Halmahera Tengah", t]
    donat(k, x, 118, 84, [(v, EMAS), (100 - v, UTAMA)], lambda v: angka(v) + "%", 15.5)
    k.teks(x, 217, t, "tengah", 16, tebal=True)
k.simpan("Gambar 07")
simpan_data("Gambar 07", ["tahun", "belanja_warga_persen_pdrb"], [(t, porsi.loc["Halmahera Tengah", t]) for t in (2019, 2025)])
