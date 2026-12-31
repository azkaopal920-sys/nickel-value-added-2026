"""Gambar 4 (hlm 4) | Peta tujuh kabupaten.
Batas wilayah dari geoBoundaries ADM2, sudah dipotong dan disederhanakan oleh 03_python/07_olah_peta.py."""
import json
from gaya import *
from data import *

batas = json.loads((OLAH / "batas_kabupaten.json").read_text())     # kunci "_" berisi daratan lain
k = Kanvas(560, 455, "Peta Sulawesi dan Maluku Utara dengan lima kabupaten smelter dan dua pembanding", atas=28)
BARAT, TIMUR, UTARA = 118.75, 129.1, 2.7
skala = k.w / (TIMUR - BARAT)                                       # piksel per derajat
X = lambda bujur: (bujur - BARAT) * skala
Y = lambda lintang: (UTARA - lintang) * skala

def wilayah(kunci, warna, tepi, tebal):
    d = " ".join("M" + " L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in cincin) + " Z" for cincin in batas[kunci])
    k.tambah(f'<path fill-rule="evenodd" d="{d}" fill="{warna}" stroke="{tepi}" stroke-width="{tebal}" stroke-linejoin="round"/>')

wilayah("_", "#DDE4E0", "none", 0)
for x in SEMUA: wilayah(x, ABU if x in PEMBANDING else UTAMA, LATAR, 1.4)

# nama: (bujur tulisan, lintang tulisan, sisi, bujur titik, lintang titik)
LABEL = {"Tolitoli": (121.35, 1.5, "kiri", 120.95, 1.1), "Parigi Moutong": (121.0, -.15, "kiri", 119.98, -.25),
         "Morowali Utara": (122.75, -1.62, "kiri", 121.6, -1.75), "Morowali": (122.95, -2.6, "kiri", 121.95, -2.72),
         "Konawe": (123.35, -3.75, "kiri", 122.15, -3.8), "Halmahera Tengah": (126.9, .42, "kanan", 127.85, .42),
         "Halmahera Selatan": (126.55, -.75, "kanan", 127.75, -.75)}
for nama, (bt, lt, sisi, bp, lp) in LABEL.items():
    k.garis(X(bp), Y(lp), X(bt) + (-6 if sisi == "kiri" else 6), Y(lt), SUMBU, 1.2)
    k.titik(X(bp), Y(lp), 2.8, TEKS)
    k.teks(X(bt), Y(lt), nama, sisi, 15, tebal=True)
k.legenda((UTAMA, "Kabupaten smelter"), (ABU, "Pembanding tanpa smelter"))
k.simpan("Gambar 04")
simpan_data("Gambar 04", ["kabupaten", "kelompok", "bujur_titik", "lintang_titik"], [(x, "pembanding" if x in PEMBANDING else "smelter", LABEL[x][3], LABEL[x][4]) for x in SEMUA])
