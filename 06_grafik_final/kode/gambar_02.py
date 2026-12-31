"""Gambar 2 (hlm 3) | Linimasa tiga penyampaian janji hilirisasi. Di Canva, tulisannya diketik ulang dan diratakan."""
from gaya import *

PERISTIWA = [(0, 118, "27 Desember 2021", "Konawe", "Presiden Joko Widodo\nmenyebut nilai tambah akan\ntinggal di dalam negeri."),
             (333, 463, "10 Februari 2023", "Morowali", "Menko Airlangga Hartarto\nberharap ekonomi yang\ncepat diikuti kesejahteraan."),
             (666, 796, "8 Oktober 2026", "Halmahera Tengah", "Presiden Prabowo Subianto\nmeluncurkan 11 proyek\nsenilai sekitar Rp180 triliun.")]
k = Kanvas(928, 170, "Linimasa janji hilirisasi: Konawe 2021, Morowali 2023, Halmahera Tengah 2026")
k.garis(0, 14, 928, 14, SEDANG, 3)
for x, xt, tanggal, tempat, isi in PERISTIWA:
    k.titik(xt, 14, 11, UTAMA, "#FFFFFF", 3)
    k.teks(x, 48, tanggal, ukuran=19)
    k.teks(x, 73, tempat, ukuran=21, warna=UTAMA, tebal=True)
    k.teks(x, 130, isi, ukuran=19, spasi=1.4)
k.simpan("Gambar 02")
simpan_data("Gambar 02", ["tanggal", "tempat", "isi"], [(t, p, i.replace("\n", " ")) for _, _, t, p, i in PERISTIWA])
