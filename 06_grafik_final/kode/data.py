"""data.py | Membaca CSV di 02_data_olah dan menghitung semua ukuran yang dipakai grafik.

Satuan: PDRB, belanja, kas, dan DBH dalam Rp miliar. Penduduk dalam ribu jiwa.
adhb = atas dasar harga berlaku (nilai tahun itu). adhk = atas dasar harga konstan 2010 (tanpa inflasi).
"""
from pathlib import Path
import pandas as pd

OLAH = Path(__file__).resolve().parents[2] / "02_data_olah"
SMELTER = ["Halmahera Tengah", "Morowali", "Halmahera Selatan", "Morowali Utara", "Konawe"]
PEMBANDING = ["Parigi Moutong", "Tolitoli"]
SEMUA = SMELTER + PEMBANDING
WARNA = {"Halmahera Tengah": "#1F5F49", "Morowali": "#A4523C", "Halmahera Selatan": "#5FA9B0", "Morowali Utara": "#63A888",
         "Konawe": "#93B04E", "Parigi Moutong": "#B4BAB7", "Tolitoli": "#6F7975"}

# ---------------------------------------------------------------- membaca data
panel = pd.read_csv(OLAH / "data_nikel.csv")
komponen = pd.read_csv(OLAH / "komponen_nikel.csv")
survei = pd.read_csv(OLAH / "ipm_pengeluaran_nikel.csv")
pneumonia = pd.read_csv(OLAH / "pneumonia_2019_2025.csv")
dbh = pd.read_csv(OLAH / "dbh_minerba.csv").set_index("kabupaten")
assert len(panel) == 49 and len(komponen) == 14 and len(pneumonia) == 28 and len(dbh) == 7, "Jumlah baris data berubah"

def lebar(kolom, data=panel):
    """Ubah data panjang menjadi tabel: satu baris per kabupaten, satu kolom per tahun."""
    return data.pivot(index="kabupaten", columns="tahun", values=kolom)

pdrb_berlaku, pdrb_konstan = lebar("pdrb_adhb"), lebar("pdrb_adhk")
belanja_berlaku, belanja_konstan = lebar("krt_adhb"), lebar("krt_adhk")
penduduk, kas = lebar("penduduk_ribu"), lebar("pendapatan_daerah")

# ---------------------------------------------------------------- rumus utama kajian
def per100(awal, akhir):
    """Dari tiap tambahan Rp100 PDRB, berapa yang menjadi belanja warga (harga berlaku)."""
    return 100 * (belanja_berlaku[akhir] - belanja_berlaku[awal]) / (pdrb_berlaku[akhir] - pdrb_berlaku[awal])

def per_tahun(tabel, awal, akhir):
    """Rata-rata kenaikan per tahun dalam persen (majemuk)."""
    return 100 * ((tabel[akhir] / tabel[awal]) ** (1 / (akhir - awal)) - 1)

PERIODE = [(2021, 2025), (2019, 2025), (2020, 2025), (2021, 2024), (2022, 2025)]
bagian_warga = {p: per100(*p) for p in PERIODE}
P100 = bagian_warga[(2021, 2025)]

# ---------------------------------------------------------------- ukuran turunan
indeks_pdrb = 100 * pdrb_konstan.div(pdrb_konstan[2021], axis=0)            # 2021 = 100
naik_pdrb = indeks_pdrb[2025] - 100                                         # persen, 2021 ke 2025
tumbuh = 100 * pdrb_konstan.pct_change(axis=1)                              # persen per tahun
porsi = 100 * belanja_berlaku / pdrb_berlaku                                # belanja warga, persen PDRB
belanja_orang = belanja_konstan / penduduk                                  # Rp juta per orang, harga 2010
ekonomi_orang = pdrb_konstan / penduduk
naik_belanja_orang = 100 * (belanja_orang[2025] / belanja_orang[2021] - 1)
laju_pdrb = per_tahun(belanja_orang, 2021, 2025)                            # belanja per orang menurut PDRB
_s = lebar("pengeluaran_ribu", survei)
laju_survei, laju_survei_panjang = per_tahun(_s, 2021, 2025), per_tahun(_s, 2019, 2025)
harga = 100 * (belanja_berlaku / belanja_konstan).div(belanja_berlaku[2021] / belanja_konstan[2021], axis=0)   # 2021 = 100

# Isi tiap tambahan Rp100: belanja warga, investasi, ekspor neto, dan sisanya
_a, _b = (komponen[komponen.tahun == t].set_index("kabupaten") for t in (2021, 2025))
_d = _b.pdrb_adhb - _a.pdrb_adhb
isi100 = pd.DataFrame({"belanja": 100 * (_b.krt_adhb - _a.krt_adhb) / _d, "investasi": 100 * (_b.investasi_adhb - _a.investasi_adhb) / _d,
                       "ekspor_neto": 100 * (_b.net_ekspor_adhb - _a.net_ekspor_adhb) / _d})
isi100["lainnya"] = 100 - isi100.sum(axis=1)

# Kas daerah dan dana bagi hasil (DBH) minerba
kali_ekonomi, kali_kas = pdrb_berlaku[2025] / pdrb_berlaku[2021], kas[2025] / kas[2021]
kas_pdrb = {t: 100 * kas[t] / pdrb_berlaku[t] for t in (2021, 2025)}
dbh_total = {t: dbh[f"iuran_{t}"] + dbh[f"royalti_{t}"] for t in (2021, 2025)}
kali_dbh, dbh_pdrb = dbh_total[2025] / dbh_total[2021], 100 * dbh_total[2025] / pdrb_berlaku[2025]

# Pneumonia balita per 1.000 balita
pneumonia["per1000"] = 1000 * pneumonia.kasus / pneumonia.balita
pneumonia["per1000_ringan"] = 1000 * (pneumonia.kasus - pneumonia.kasus_berat) / pneumonia.balita
pneu, pneu_ringan = lebar("per1000", pneumonia), lebar("per1000_ringan", pneumonia)

def urut(seri, daftar=SEMUA, besar_dulu=True):
    """Nama kabupaten diurutkan menurut nilainya."""
    return sorted(daftar, key=lambda x: seri[x], reverse=besar_dulu)
