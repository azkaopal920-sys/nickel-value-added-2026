"""Gambar 18 (hlm 12) | DBH minerba 2021 dan 2025, ditambah dua baris angka: kelipatan dan porsi terhadap PDRB 2025.
Garis bantu diputus di sekitar angka supaya tidak menabrak tulisan."""
from gaya import *
from data import *

nama = urut(dbh_total[2025], besar_dulu=False)
k = Kanvas(948, 312, "DBH minerba 2021 dan 2025, kelipatan, dan porsinya terhadap PDRB")
KIRI, dasar, puncak, BANTU = 92, 212, 50, "#DDE3E0"
st = (k.w - KIRI) / 7; bt = st * .62 / 2
Y = lambda v: dasar - v / 800 * (dasar - puncak)
tengah = lambda i: KIRI + st * (i + .5)
for v in range(0, 801, 200):
    if v:
        celah = sorted((tengah(i) - bt + j * bt + bt / 2) for i, x in enumerate(nama) for j, t in enumerate((2021, 2025)) if abs(Y(dbh_total[t][x]) - 12 - Y(v)) < 10)
        awal = 0
        for c in celah: k.garis(awal, Y(v), c - 19, Y(v), BANTU, 1.2); awal = c + 19
        k.garis(awal, Y(v), k.w, Y(v), BANTU, 1.2)
    k.teks(0, Y(v) - 9, v, ukuran=13.5, warna="#6B756F")
for i, x in enumerate(nama):
    m = tengah(i)
    for j, (t, warna) in enumerate([(2021, MUDA), (2025, UTAMA)]):
        v = dbh_total[t][x]; k.kotak(m - bt + j * bt, Y(v), bt - 1.5, dasar - Y(v), warna)
        k.teks(m - bt + (j + .5) * bt - .7, Y(v) - 12, angka(v, 0), "tengah", 15, tebal=True)
    k.teks(m, dasar + 22, x.replace(" ", "\n"), "tengah")
    k.teks(m, dasar + 61, angka(kali_dbh[x]) + "×", "tengah", 15, tebal=True)
    k.teks(m, dasar + 88, angka(dbh_pdrb[x]) + "%", "tengah", 15, "#8A5F12", True)
k.garis(0, dasar, k.w, dasar)
for y in (dasar + 47, dasar + 75): k.garis(0, y, k.w, y, BANTU, 1.2)
k.teks(0, dasar + 61, "Kelipatan"); k.teks(0, dasar + 88, "Porsi PDRB")
k.kotak(2, 6, 13, 13, MUDA); k.teks(22, 13, "2021"); k.kotak(76, 6, 13, 13, UTAMA); k.teks(96, 13, "2025")
k.simpan("Gambar 18")
simpan_data("Gambar 18", ["kabupaten", "dbh_2021_miliar", "dbh_2025_miliar", "kelipatan", "persen_pdrb_2025"],
            [(x, dbh_total[2021][x], dbh_total[2025][x], kali_dbh[x], dbh_pdrb[x]) for x in nama])
