"""Gambar 13 (hlm 9) | Isi tiap tambahan Rp100 di lima daerah smelter, batang bertumpuk.
Nilai minus yang sangat kecil (lainnya di Halmahera Selatan) tidak bisa digambar, jadi ditulis nol dan panjangnya disesuaikan."""
from gaya import *
from data import *

BAGIAN = [("belanja", EMAS, "Belanja warga"), ("investasi", MUDA, "Investasi"), ("ekspor_neto", SEDANG, "Ekspor neto"), ("lainnya", ABU, "Lainnya")]
nama = urut(isi100.belanja, SMELTER, False)
k = Kanvas(928, 285, "Isi tiap tambahan Rp100 di lima daerah smelter", atas=26)
k.legenda(*[(w, t) for _, w, t in BAGIAN])
st = k.h / 5
for i, x in enumerate(nama):
    r = isi100.loc[x].clip(lower=0); posisi = 146; y = i * st + 7
    k.teks(135, i * st + st / 2, x, "kanan", 15)
    for kolom, warna, _ in BAGIAN:
        v = r[kolom]; p = 782 * v / r.sum()
        k.kotak(posisi, y, p, st - 14, warna)
        if v > 5.5: k.teks(posisi + p / 2, i * st + st / 2, angka(v, 0), "tengah", 15.5, GELAP, True)
        posisi += p
    if r.belanja <= 5.5: k.teks(146 + 782 * r.belanja / r.sum() + 7, i * st + st / 2, angka(r.belanja), ukuran=15, tebal=True)   # batangnya terlalu tipis
k.garis(146, 0, 146, k.h)
k.simpan("Gambar 13")
simpan_data("Gambar 13", ["kabupaten"] + [t for _, _, t in BAGIAN], [(x, *[isi100.loc[x, c] for c, _, _ in BAGIAN]) for x in nama])
