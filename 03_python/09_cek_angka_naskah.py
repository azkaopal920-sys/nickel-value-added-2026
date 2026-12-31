"""Mencocokkan angka di PDF final dengan hitungan dari data.
Jalankan: python 03_python/09_cek_angka_naskah.py     (butuh pandas dan pypdfium2)
Tiap baris CEK: halaman, potongan kalimat yang harus ada di halaman itu, lalu pasangan (angka tertulis, hasil hitungan, toleransi).
Toleransi mengikuti pembulatan di naskah: 0.05 untuk satu desimal, 0.5 untuk bilangan bulat.
Hasil: 05_hasil/cek/cek_angka_naskah.csv"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import pypdfium2 as pdfium
AKAR = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(AKAR/"06_grafik_final"/"kode"))
from data import *

pdf = pdfium.PdfDocument(next((AKAR/"08_tulisan").glob("*.pdf")))
rapi = lambda t: re.sub(r"\s+", " ", t.replace("\ufffe", "-").replace("\u00ad", ""))
HAL = {i + 1: rapi(p.get_textpage().get_text_range()) for i, p in enumerate(pdf)}
HT, MO, HS, MU, KO, PM, TO = "Halmahera Tengah", "Morowali", "Halmahera Selatan", "Morowali Utara", "Konawe", "Parigi Moutong", "Tolitoli"
D, S, B = .0501, .0051, .501                                       # satu desimal, dua desimal, bulat
e, b = pdrb_berlaku, belanja_berlaku; de, db_ = (e[2025] - e[2021]) / 1000, (b[2025] - b[2021]) / 1000
smel = [bagian_warga[p][x] for p in PERIODE for x in SMELTER]; banding = [bagian_warga[p][x] for p in PERIODE for x in PEMBANDING]
rentang = {x: max(bagian_warga[p][x] for p in PERIODE) - min(bagian_warga[p][x] for p in PERIODE) for x in SMELTER}
rs, rp = [bagian_warga[p][SMELTER].mean() for p in PERIODE], [bagian_warga[p][PEMBANDING].mean() for p in PERIODE]
ie = {x: 100 * x_[2025] / x_[2021] for x, x_ in [(k, ekonomi_orang.loc[k]) for k in SEMUA]}; ib = {k: 100 * belanja_orang.loc[k, 2025] / belanja_orang.loc[k, 2021] for k in SEMUA}
rata = lambda d, L: sum(d[x] for x in L) / len(L)
k25 = komponen[komponen.tahun == 2025].set_index("kabupaten").net_ekspor_adhb / 1000; k21 = komponen[komponen.tahun == 2021].set_index("kabupaten").net_ekspor_adhb
pn = pneumonia.set_index(["kabupaten", "tahun"]); ju = {x: e[2025][x] / penduduk[2025][x] for x in SEMUA}; jb = {x: b[2025][x] / penduduk[2025][x] for x in SEMUA}

CEK = [
 (2, "tumbuh 77 sampai 464 persen dalam empat tahun", [(77, naik_pdrb[SMELTER].min(), B), (464, naik_pdrb[SMELTER].max(), B)]),
 (2, "15 sampai 16 persen", [(15, naik_pdrb[TO], B), (16, naik_pdrb[PM], B)]),
 (2, "bertambah Rp0,8 sampai Rp17,8", [(.8, P100[SMELTER].min(), D), (17.8, P100[SMELTER].max(), D)]),
 (2, "Rp56,5 sampai Rp62,6", [(56.5, P100[PM], D), (62.6, P100[TO], D)]),
 (2, "dua kali lipat saat nilai ekonominya naik hampir enam kali", [(2, kali_kas[HT], .3), (6, kali_ekonomi[HT], .35)]),
 (2, "naik 3,3 persen per tahun", [(3.3, laju_pdrb[SMELTER].mean(), D)]),
 (2, "dua daerah pembanding 3,8 persen", [(3.8, laju_pdrb[PEMBANDING].mean(), D)]),
 (4, "sekitar 21 kali Tolitoli", [(21, ju[MO] / ju[TO], B)]),
 (4, "Belanja per orangnya hanya 1,7 kali", [(1.7, jb[MO] / jb[TO], D)]),
 (5, "mencapai 5,6 kali ukurannya pada 2021", [(5.6, indeks_pdrb.loc[HT, 2025] / 100, D)]),
 (5, "Selatan hampir tiga kali lipat, dan Morowali Utara lebih dari dua kali lipat", [(3, indeks_pdrb.loc[HS, 2025] / 100, .3), (2, indeks_pdrb.loc[MU, 2025] / 100, .35)]),
 (5, "Kenaikan 99 persen", [(99, naik_pdrb[MO], B)]),
 (5, "tambahan nilai Rp90 triliun", [(90, de[MO], B)]),
 (5, "tumbuh 102 persen pada 2022, tinggal 18,5 persen pada 2024, lalu 62,5 persen", [(102, tumbuh.loc[HT, 2022], B), (18.5, tumbuh.loc[HT, 2024], D), (62.5, tumbuh.loc[HT, 2025], D)]),
 (5, "bertambah 3,3 sampai 3,8 persen setiap tahun", [(3.3, tumbuh.loc[TO, [2022, 2023, 2024, 2025]].min(), D), (3.8, tumbuh.loc[TO, [2022, 2023, 2024, 2025]].max(), D)]),
 (6, "hampir lima kali Tolitoli", [(5, e.loc[HT, 2025] / e.loc[TO, 2025], .4)]),
 (6, "warganya hanya seperlimanya", [(.2, b.loc[HT, 2025] / b.loc[TO, 2025], .02)]),
 (6, "68 ribu dibandingkan 236 ribu", [(68, penduduk.loc[HT, 2025], B), (236, penduduk.loc[TO, 2025], B)]),
 (6, "2025 tinggal 2,3 persen", [(2.3, porsi.loc[HT, 2025], D)]),
 (6, "Rp0,8 triliun menjadi Rp1,3 triliun", [(.8, b.loc[HT, 2019] / 1000, D), (1.3, b.loc[HT, 2025] / 1000, D)]),
 (6, "Rp2,4 triliun menjadi Rp55 triliun", [(2.4, e.loc[HT, 2019] / 1000, D), (55, e.loc[HT, 2025] / 1000, B)]),
 (6, "sekitar 31 poin persen", [(31, porsi.loc[HS, 2019] - porsi.loc[HS, 2025], B), (31, porsi.loc[HT, 2019] - porsi.loc[HT, 2025], B)]),
 (6, "bergeser sekitar 2 poin persen", [(2, abs(porsi.loc[PM, 2025] - porsi.loc[PM, 2019]), B), (2, abs(porsi.loc[TO, 2025] - porsi.loc[TO, 2019]), B)]),
 (6, "(11% pada 2019 dan 5% pada 2025)", [(11, porsi.loc[MO, 2019], B), (5, porsi.loc[MO, 2025], B)]),
 (6, "tempat 98 persen ekonominya", [(98, 100 - porsi.loc[HT, 2025], B)]),
 (7, "Rp62,6 di antaranya", [(62.6, P100[TO], D)]), (7, "IMIP, hanya Rp3,3", [(3.3, P100[MO], D)]),
 (7, "bahkan 1,6 kali tambahan di Tolitoli", [(1.6, db_[MO] / db_[TO], D)]),
 (7, "bertambah 30 kali tambahan Tolitoli", [(30, de[MO] / de[TO], B)]),
 (7, "bertambah Rp3 triliun, tetapi Rp1,9 triliun", [(3, de[TO], B), (1.9, db_[TO], D)]),
 (8, "terbesar di daerah smelter hanya Rp2,6, yaitu di Morowali", [(2.6, max(rentang.values()), D), (2.6, rentang[MO], D)]),
 (8, "Rp7–Rp8 di daerah smelter dan Rp57–Rp64", [(7, min(rs), B), (8, max(rs), B), (57, min(rp), B), (64, max(rp), B)]),
 (8, "Rp18,4, dicapai Konawe", [(18.4, max(smel), D), (18.4, max(bagian_warga[p][KO] for p in PERIODE), D)]),
 (8, "Rp55,1, yaitu di Parigi Moutong", [(55.1, min(banding), D), (55.1, min(bagian_warga[p][PM] for p in PERIODE), D)]),
 (8, "Jarak terdekatnya Rp36,7", [(36.7, min(banding) - max(smel), D)]),
 (9, "Rp55 dari tiap Rp100 menjadi ekspor neto, dan Rp41", [(55, isi100.ekspor_neto[MO], B), (41, isi100.investasi[MO], B)]),
 (9, "Rp76 sampai Rp98 dari tiap Rp100", [(76, (isi100.ekspor_neto + isi100.investasi)[SMELTER].min(), B), (98, (isi100.ekspor_neto + isi100.investasi)[SMELTER].max(), B)]),
 (9, "sudah Rp15,8 triliun dan Rp9,1 triliun", [(15.8, k25[HT], D), (9.1, k25[MU], D)]),
 (9, "keduanya masih lebih banyak membeli daripada menjual", [(-1, -1 if k21[HT] < 0 and k21[MU] < 0 else 1, 0)]),
 (11, "Rp0,96 triliun menjadi Rp2,09 triliun, atau 2,2 kali", [(.96, kas.loc[HT, 2021] / 1000, S), (2.09, kas.loc[HT, 2025] / 1000, S), (2.2, kali_kas[HT], D)]),
 (11, "kenaikan tercepat di antara tujuh kabupaten", [(1, float(kali_kas.idxmax() == HT), 0)]),
 (11, "membesar 5,7 kali", [(5.7, kali_ekonomi[HT], D)]),
 (11, "kasnya hanya bertambah sepertiga", [(.333, kali_kas[MU] - 1, .02)]),
 (11, "Rp9,9 menjadi Rp3,8", [(9.9, kas_pdrb[2021][HT], D), (3.8, kas_pdrb[2025][HT], D)]),
 (12, "Rp680 miliar pada 2025, 5,4 kali", [(680, dbh_total[2025][HT], B), (5.4, kali_dbh[HT], D)]),
 (12, "mengisi sepertiga kas daerahnya", [(.333, dbh_total[2025][HT] / kas.loc[HT, 2025], .02)]),
 (12, "dari 1,3 menjadi 1,2 persen", [(1.3, 100 * dbh_total[2021][HT] / e.loc[HT, 2021], D), (1.2, dbh_pdrb[HT], D)]),
 (12, "0,2 persen dari PDRB Morowali", [(.2, dbh_pdrb[MO], D)]),
 (12, "hanya menerima 1,5 kali", [(1.5, kali_dbh[MO], D)]), (12, "sama naik 1,9 kali", [(1.9, kali_ekonomi[MO], D)]),
 (13, "2,6 kali lipat, tetapi belanja per orangnya hanya naik 14 persen", [(2.6, rata(ie, SMELTER) / 100, D), (14, rata(ib, SMELTER) - 100, B)]),
 (13, "naik 16 persen", [(16, rata(ib, PEMBANDING) - 100, B)]),
 (13, "sama persis: 3,85 persen per tahun", [(3.85, laju_survei[SMELTER].mean(), S), (3.85, laju_survei[PEMBANDING].mean(), S)]),
 (13, "smelter 3,3 persen dan pembanding 3,8 persen", [(3.3, laju_pdrb[SMELTER].mean(), D), (3.8, laju_pdrb[PEMBANDING].mean(), D)]),
 (14, "hampir 18 persen di Morowali dan hampir 19 persen di Morowali Utara", [(18, harga.loc[MO, 2025] - 100, B), (19, harga.loc[MU, 2025] - 100, B)]),
 (14, "kenaikannya 12 sampai 15 persen", [(12, harga.loc[PM, 2025] - 100, B), (15, harga.loc[TO, 2025] - 100, B)]),
 (14, "urutan keenam ke urutan pertama", [(6, laju_pdrb.rank(ascending=False)[HS], 0), (1, laju_survei.rank(ascending=False)[HS], 0)]),
 (14, "masuk tiga besar di semua kolom", [(3, max(x.rank(ascending=False)[TO] for x in (laju_pdrb, laju_survei, laju_survei_panjang)), 0)]),
 (15, "naik dari 105 pada 2019 menjadi 1.150 pada 2025", [(105, pn.kasus[MO, 2019], 0), (1150, pn.kasus[MO, 2025], 0)]),
 (15, "kasusnya naik dari 8 menjadi 54", [(8, pneu.loc[MO, 2019], B), (54, pneu.loc[MO, 2025], B)]),
 (15, "melonjak dari 4 menjadi 261 pada 2023", [(4, pn.kasus_berat[MO, 2019], 0), (261, pn.kasus_berat[MO, 2023], 0)]),
 (15, "dari 8 menjadi 32", [(8, pneu_ringan.loc[MO, 2019], B), (32, pneu_ringan.loc[MO, 2025], B)]),
 (15, "antara 25 dan 54", [(25, pneu_ringan.loc[MO, [2022, 2023, 2024, 2025]].min(), B), (54, pneu_ringan.loc[MO, [2022, 2023, 2024, 2025]].max(), B)]),
 (15, "Naik Enam Kali Lipat", [(6, pneu.loc[MO, 2025] / pneu.loc[MO, 2019], .5)]),
 (16, "15 juta ton pada 2023 menjadi 38,5 juta ton", [(2.5, 38.5 / 15, .1)]),
 (17, "Rp98 dari tiap tambahan Rp100", [(98, (isi100.ekspor_neto + isi100.investasi)[HT], B)]), (17, "Di Morowali Utara Rp90", [(90, (isi100.ekspor_neto + isi100.investasi)[MU], B)]),
 (17, "Juta ton (−29%)", [(-29, 100 * (270 / 379 - 1), B)]), (17, "Juta ton (−71%)", [(-71, 100 * (12 / 42 - 1), B)]),
 (17, "1.900 dari 6.325 pekerjanya. Artinya, 3 dari setiap 10", [(3, 10 * 1900 / 6325, .1)]),
 (18, "naik 77 sampai 464 persen", [(77, naik_pdrb[SMELTER].min(), B), (464, naik_pdrb.max(), B)]),
 (18, "naik 3,3% per tahun, pembanding 3,8%", [(3.3, laju_pdrb[SMELTER].mean(), D), (3.8, laju_pdrb[PEMBANDING].mean(), D)]),
]
# Tabel halaman 4 dan 7 dicocokkan baris per baris
from gaya import angka
for x in SEMUA:
    CEK.append((4, f"Rp{angka(e[2025][x] / 1000)} T Rp{angka(ju[x], 0)} juta Rp{angka(jb[x], 0)} juta", []))
    CEK.append((7, f"{x} +Rp{angka(de[x])} T +Rp{angka(db_[x])} T Rp{angka(P100[x])}", []))

hasil, salah = [], 0
for hlm, kalimat, angka_ in CEK:
    ada = kalimat in HAL[hlm]; ok = ada and all(abs(t - float(h)) <= tol for t, h, tol in angka_); salah += not ok
    hasil.append((hlm, kalimat, "; ".join(f"{t} = {float(h):.3f}" for t, h, _ in angka_) or "dihitung dari data, sama persis", "cocok" if ok else "PERIKSA" if ada else "KALIMAT TIDAK KETEMU"))
    if not ok: print("  ", hasil[-1])
with open(AKAR/"05_hasil"/"cek"/"cek_angka_naskah.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["halaman", "potongan_naskah", "tertulis_dan_hasil_hitung", "status"]); w.writerows(hasil)
print(len(CEK), "potongan naskah,", sum(max(1, len(a)) for _, _, a in CEK), "angka. Perlu diperiksa:", salah)
