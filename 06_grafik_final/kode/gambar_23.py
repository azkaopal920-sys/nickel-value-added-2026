"""Gambar 23 (hlm 14) | Peringkat kenaikan belanja per orang menurut tiga cara hitung. Hanya dua kabupaten yang disorot."""
from gaya import *
from data import *

KOLOM = [(155, "PDRB\n2021–2025", laju_pdrb), (320, "Survei\n2021–2025", laju_survei), (485, "Survei\n2019–2025", laju_survei_panjang)]
peringkat = [nilai.rank(ascending=False).astype(int) for _, _, nilai in KOLOM]
SOROT = {"Morowali": (EMAS, "#DDBB82"), "Halmahera Selatan": (TUA, "#8DB5A3")}      # warna kotak, warna pita
k = Kanvas(640, 331, "Peringkat kenaikan belanja per orang menurut PDRB dan survei")
Y = lambda r: 64 + (r - 1) * 41
for x, judul, _ in KOLOM: k.teks(x, 18, judul, "tengah", tebal=True)
urutan = sorted(SEMUA, key=lambda q: (q in SOROT, q == "Morowali"))                 # yang disorot digambar paling akhir
for nama in urutan:
    warna = SOROT.get(nama, ("", "#DDE3E0"))[1]; tebal = 20 if nama in SOROT else 13
    titik = [(KOLOM[i][0], Y(peringkat[i][nama])) for i in range(3)]
    for (a, y), (b, z) in zip(titik, titik[1:]):
        a, b = a + 13, b - 13; m = (a + b) / 2; d = f"M{a} {y}C{m} {y} {m} {z} {b} {z}"
        k.tambah(f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{tebal + 4}"/><path d="{d}" fill="none" stroke="{warna}" stroke-width="{tebal}"/>')
for nama in urutan:
    warna = SOROT.get(nama, ("#A9B2AD",))[0]
    for (x, _, _), r in zip(KOLOM, peringkat):
        k.kotak(x - 13, Y(r[nama]) - 14, 26, 28, warna); k.teks(x, Y(r[nama]), r[nama], "tengah", 15, "#FFFFFF" if warna == TUA else GELAP, True)
    k.teks(KOLOM[0][0] - 22, Y(peringkat[0][nama]), nama, "kanan", tebal=nama in SOROT)
    k.teks(KOLOM[2][0] + 22, Y(peringkat[2][nama]), nama, tebal=nama in SOROT)
k.simpan("Gambar 23")
simpan_data("Gambar 23", ["kabupaten", "peringkat_pdrb_2021_2025", "peringkat_survei_2021_2025", "peringkat_survei_2019_2025", "persen_pdrb", "persen_survei_2125", "persen_survei_1925"],
            [(x, *[int(r[x]) for r in peringkat], *[v[x] for _, _, v in KOLOM]) for x in urut(laju_pdrb)])
