"""Mencari setiap angka PDRB, belanja, dan pneumonia langsung di PDF sumbernya, lalu mencatat halamannya.
Jalankan: python 03_python/08_jejak_sumber.py     (butuh pypdfium2, sekitar 1-2 menit)
Hasil: 05_hasil/cek/jejak_sumber.csv. Kolom halaman = nomor halaman berkas PDF, bukan nomor cetak.

Statusnya:
  ditemukan  : keempat angka (PDRB dan belanja, harga berlaku dan konstan) ada di PDF edisi itu
  sebagian   : hanya sebagian angka yang ada
  tanpa PDF  : edisi itu dibaca dari situs BPS, berkasnya tidak ada di folder ini"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import pypdfium2 as pdfium
AKAR = Path(__file__).resolve().parent.parent
MENTAH, OLAH, CEK = AKAR/"01_data_mentah", AKAR/"02_data_olah", AKAR/"05_hasil"/"cek"
CEK.mkdir(parents=True, exist_ok=True)

def baca(berkas):
    """Teks tiap halaman tanpa spasi di dalam angka."""
    d = pdfium.PdfDocument(berkas); h = [re.sub(r"(?<![\d,.])(\d{1,3}) (?=\d{3},\d)", r"\1.", p.get_textpage().get_text_range()) for p in d]; d.close(); return h

def bentuk(v):
    """Cara satu angka bisa tertulis: 9.667,27 / 9,667.27 / dalam juta 9.667.270 / tanpa desimal kalau aslinya bulat."""
    a = f"{v:,.2f}"; pola = {a, a.replace(",", "_").replace(".", ",").replace("_", "."), a.replace(",", "")}
    if v == int(v): b = f"{int(v):,}"; pola |= {b, b.replace(",", "."), str(int(v))}
    return pola

def cari(halaman, v, juta=False):
    pola = [re.compile(r"(?<![\d.,])" + re.escape(x) + r"(?![\d]|[.,]\d)") for x in bentuk(v)]
    ada = [i + 1 for i, t in enumerate(halaman) if any(p.search(t) for p in pola)]
    if ada: return ada
    r = re.compile(r"(?<![\d.,])\d{1,3}(?:\.\d{3})+,\d{1,2}(?!\d)")        # tabel dalam juta rupiah: bulatkan ke miliar dua desimal
    return [i + 1 for i, t in enumerate(halaman) if any(abs(float(x.replace(".", "").replace(",", ".")) / 1000 - v) < .00501 for x in r.findall(t))]

def kunci(kab, sumber): a, b = re.search(r"(\d{4})-(\d{4})", sumber).groups(); return MENTAH/"pdrb_bps"/f"PDRB_{kab.replace(' ', '_')}_{a}_{b}.pdf"

simpan = {}; baris = []
for q in csv.DictReader(open(OLAH/"data_nikel.csv", encoding="utf-8")):
    utama = kunci(q["kabupaten"], q["sumber_pdrb"]); lain = sorted((MENTAH/"pdrb_bps").glob(f"PDRB_{q['kabupaten'].replace(' ', '_')}_2*.pdf"))
    pilihan = [utama] if utama.exists() else [p for p in lain if int(p.stem[-9:-5]) <= int(q["tahun"]) <= int(p.stem[-4:])]
    terbaik = (0, "", {})
    for p in pilihan:
        if p not in simpan: simpan[p] = baca(p)
        h = {c: cari(simpan[p], float(q[c])) for c in ("pdrb_adhb", "pdrb_adhk", "krt_adhb", "krt_adhk")}
        n = sum(bool(v) for v in h.values())
        if n > terbaik[0] or not terbaik[1]: terbaik = (n, p.name, h)
    n, nama, h = terbaik
    ket = "" if utama.exists() else ("angka sama juga ada di edisi lain" if n == 4 else "edisi " + q["sumber_pdrb"].split("edisi ")[1] + " dibaca dari situs BPS")
    baris.append([q["kabupaten"], q["tahun"], q["sumber_pdrb"], "ditemukan" if n == 4 else "sebagian" if n and utama.exists() else "tanpa PDF", nama if n == 4 or utama.exists() else "",
                  *[";".join(map(str, h.get(c, [])[:4])) if n == 4 or utama.exists() else "" for c in ("pdrb_adhb", "pdrb_adhk", "krt_adhb", "krt_adhk")], ket])
with open(CEK/"jejak_sumber.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["kabupaten", "tahun", "edisi_yang_dikutip", "status", "berkas_pdf", "hlm_pdrb_berlaku", "hlm_pdrb_konstan", "hlm_belanja_berlaku", "hlm_belanja_konstan", "keterangan"]); w.writerows(baris)
from collections import Counter
print("PDRB dan belanja, 49 baris:", dict(Counter(b[3] for b in baris)))
for b in baris:
    if b[3] != "ditemukan": print("  ", b[0], b[1], b[3], "|", b[9])

# Pneumonia: baris kabupaten di tabel dibaca utuh. Urutannya: pneumonia L, P, pneumonia berat L, P, lalu jumlah L, P, L+P.
# Kasus berat di CSV = berat L + berat P. Totalnya harus sama dengan jumlah keempat angka pertama.
hasil = []
for q in csv.DictReader(open(OLAH/"pneumonia_2019_2025.csv", encoding="utf-8")):
    p = MENTAH/"kesehatan_dinkes"/f"Pneumonia_{q['tahun']}_hlm_{q['halaman_pdf']}.pdf"
    if p not in simpan: simpan[p] = "\n".join(baca(p)).splitlines()
    nama = q["kabupaten"].replace("Tolitoli", "Toli-?Toli").replace(" ", r"\s+"); balita, kasus, berat = (int(q[c]) for c in ("balita", "kasus", "kasus_berat")); cocok = ""
    for b in simpan[p]:
        if not re.search(nama + r"(?!\s*[A-Za-z])", b, re.I): continue
        t = [int(re.sub(r"[.,]", "", x)) for x in re.sub(r"(?i)^.*?" + nama, "", b).split() if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})*", x)]
        for i in range(len(t) - 6):
            if balita in t and sum(t[i:i+4]) == t[i+6] == kasus and t[i+2] + t[i+3] == berat: cocok = " ".join(map(str, t[i:i+7]))
    hasil.append((q["kabupaten"], q["tahun"], p.name, balita, kasus, berat, cocok or "PERIKSA"))
print("Pneumonia, 28 baris: balita, kasus, dan kasus berat cocok dengan barisnya di PDF:", sum(h[-1] != "PERIKSA" for h in hasil))
for h in hasil:
    if h[-1] == "PERIKSA": print("  ", h)
with open(CEK/"jejak_pneumonia.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["kabupaten", "tahun", "berkas_pdf", "balita", "kasus", "kasus_berat", "angka_di_pdf_L_P_beratL_beratP_jumlahL_jumlahP_total"]); w.writerows(hasil)

# Survei BPS: pengeluaran per kapita dibandingkan langsung dengan berkas Excel aslinya
import openpyxl
beda = n = 0
for q in csv.DictReader(open(OLAH/"ipm_pengeluaran_nikel.csv", encoding="utf-8")):
    p = MENTAH/"survei_bps"/f"pengeluaran_per_kapita_{q['tahun']}.xlsx"
    if p not in simpan:
        simpan[p] = {}
        for r in openpyxl.load_workbook(p, data_only=True).active.iter_rows(values_only=True):
            nama = str(r[0] or "").strip().lower().replace("-", "").replace(" ", "")
            if nama and re.fullmatch(r"\d+", str(r[1] or "").strip()): simpan[p].setdefault(nama, int(r[1]))
    v = simpan[p].get(q["kabupaten"].lower().replace(" ", "")); n += 1
    if v is None or abs(v - float(q["pengeluaran_ribu"])) > .5: beda += 1; print("   PERIKSA survei:", q["kabupaten"], q["tahun"], q["pengeluaran_ribu"], "vs", v)
print("Survei BPS,", n, "angka dibandingkan dengan Excel aslinya. Berbeda:", beda)

# Investasi dan ekspor neto (Gambar 12 dan 13)
ada = tanpa = 0
for q in csv.DictReader(open(OLAH/"komponen_nikel.csv", encoding="utf-8")):
    p = MENTAH/"pdrb_bps"/f"PDRB_{q['kabupaten'].replace(' ', '_')}_2021_2025.pdf"
    if not p.exists(): tanpa += 1; continue
    if p not in simpan: simpan[p] = baca(p)
    for c in ("investasi_adhb", "net_ekspor_adhb"):
        h = cari(simpan[p], abs(float(q[c]))); ada += bool(h)
        if not h: print("   PERIKSA komponen:", q["kabupaten"], q["tahun"], c, q[c])
print("Investasi dan ekspor neto:", ada, "angka ditemukan di PDF,", 2 * tanpa, "angka dibaca dari situs BPS")
