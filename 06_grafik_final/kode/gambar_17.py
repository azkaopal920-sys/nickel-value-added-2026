"""Gambar 17 (hlm 12) | Pembagian royalti minerba menurut Pasal 116 UU 1/2022 (darat dan laut sampai 4 mil)."""
from gaya import *

BAGIAN = [("Kabupaten pengolah", 8, EMAS), ("Kabupaten penghasil tambang", 32, TUA), ("Pemerintah pusat", 20, ABU),
          ("Provinsi", 16, UTAMA), ("Kabupaten berbatasan", 12, SEDANG), ("Kabupaten lain di provinsi", 12, MUDA)]
assert sum(v for _, v, _ in BAGIAN) == 100
k = Kanvas(545, 237, "Pembagian royalti: pengolah 8, penghasil 32, pusat 20, provinsi 16, berbatasan 12, kabupaten lain 12 persen")
donat(k, 122, 121, 100, [(v, w) for _, v, w in BAGIAN])
for i, (nama, _, w) in enumerate(BAGIAN):
    y = 34 + i * 34
    k.kotak(302, y - 7, 14, 14, w); k.teks(325, y, nama, ukuran=15.5)
k.simpan("Gambar 17")
simpan_data("Gambar 17", ["penerima", "persen"], [(n, v) for n, v, _ in BAGIAN])
