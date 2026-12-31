"""Gambar 10 (hlm 8) | Uji ketahanan: rumus yang sama dihitung ulang dengan lima periode.
Semua kabupaten memakai satu skala. Batang pertama adalah periode utama, 2021-2025."""
from gaya import *
from data import *

k = Kanvas(878, 262, "Belanja warga dari tiap tambahan Rp100 menurut lima periode", atas=28)
ABU_G, ABU_M = "#6E7673", "#C3CBC6"
k.legenda((UTAMA, "Smelter, 2021–2025"), (MUDA, "Smelter, periode lain"), (ABU_G, "Pembanding, 2021–2025"), (ABU_M, "Pembanding, periode lain"))
KIRI, CELAH, dasar = 32, 24, k.h - 64
st = (k.w - KIRI - CELAH) / 7; bt = st * .8 / 5
Y = lambda v: dasar - v / 80 * (dasar - 36)
for v in range(0, 81, 20):
    k.garis(KIRI, Y(v), k.w, Y(v), SUMBU if v == 0 else GRID, 1.4 if v == 0 else 1.2); k.teks(KIRI - 9, Y(v), v, "kanan", 14, ABU_TUA)
nama = urut(P100, SMELTER, False) + urut(P100, PEMBANDING, False)
for i, x in enumerate(nama):
    smelter = x in SMELTER; nilai = [bagian_warga[p][x] for p in PERIODE]; x0 = KIRI + i * st + (0 if smelter else CELAH)
    for j, v in enumerate(nilai):
        k.kotak(x0 + st * .1 + j * bt, Y(v), bt - 1.5, dasar - Y(v), (UTAMA if j == 0 else MUDA) if smelter else (ABU_G if j == 0 else ABU_M))
    k.teks(x0 + st * .1 + (2.5 * bt if smelter else bt / 2), Y(max(nilai) if smelter else nilai[0]) - 11, angka(nilai[0]), "tengah", tebal=True)
    k.teks(x0 + st / 2, dasar + 22, x.replace(" ", "\n"), "tengah", 14)
    k.teks(x0 + st / 2, dasar + 53, f"{angka(min(nilai))}–{angka(max(nilai))}", "tengah", 13.5, ABU_TUA)
k.teks(KIRI + 2.5 * st, 10, "Daerah smelter", "tengah", 15.5, tebal=True)
k.teks(KIRI + 6 * st + CELAH, 10, "Pembanding", "tengah", 15.5, tebal=True)
k.simpan("Gambar 10")
simpan_data("Gambar 10", ["kabupaten"] + [f"{a}-{b}" for a, b in PERIODE], [(x, *[bagian_warga[p][x] for p in PERIODE]) for x in nama])
