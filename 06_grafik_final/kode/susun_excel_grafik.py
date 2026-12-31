"""Menggabungkan semua CSV di data_per_gambar menjadi satu Excel, satu lembar per gambar.
Jalankan setelah jalankan_semua.py: python susun_excel_grafik.py"""
import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

INDUK = Path(__file__).resolve().parent.parent
daftar = {r["berkas"]: r for r in csv.DictReader(open(INDUK / "kode" / "daftar_gambar.csv", encoding="utf-8-sig"))}
A, KEPALA = "Arial", PatternFill("solid", fgColor="1F5F49")
wb = Workbook(); isi = wb.active; isi.title = "Daftar isi"

def tulis(s, baris_awal, baris):
    for i, r in enumerate(baris):
        for j, v in enumerate(r, 1):
            try: v = float(v) if i and "." in v else int(v) if i or v.isdigit() else v
            except ValueError: pass
            c = s.cell(baris_awal + i, j, v); c.font = Font(name=A, size=10, bold=i == 0, color="FFFFFF" if i == 0 else "1C2622")
            if i == 0: c.fill = KEPALA; c.alignment = Alignment(wrap_text=True, vertical="center")
            elif isinstance(v, float): c.number_format = "#,##0.00"

menu = [["Gambar", "Halaman", "Judul", "Subjudul", "Sumber", "Skrip"]]
for f in sorted((INDUK / "data_per_gambar").glob("*.csv")):
    d = daftar[f.stem]; baris = list(csv.reader(open(f, encoding="utf-8-sig"))); s = wb.create_sheet(f.stem)
    for n, (t, b) in enumerate([(d["judul"], True), (d["subjudul"], False), ("Sumber: " + d["sumber"], False)], 1): s.cell(n, 1, t).font = Font(name=A, size=12 if b else 10, bold=b)
    tulis(s, 5, baris); s.sheet_view.showGridLines = False
    for j in range(1, len(baris[0]) + 1): s.column_dimensions[get_column_letter(j)].width = max(12, min(46, max(len(r[j - 1]) for r in baris) + 3))
    menu.append([f.stem, d["halaman"], d["judul"], d["subjudul"], d["sumber"], d["skrip"]])
isi["A1"] = "Data di balik setiap gambar, Value Added Nikel untuk Siapa?"; isi["A1"].font = Font(name=A, size=13, bold=True)
isi["A2"] = "Angka belum dibulatkan. Dihasilkan dari kode, jadi kalau datanya berubah, jalankan ulang skripnya. Jangan diketik di sini."; isi["A2"].font = Font(name=A, size=10)
tulis(isi, 4, menu); isi.sheet_view.showGridLines = False
for h, w in zip("ABCDEF", (13, 10, 58, 62, 60, 18)): isi.column_dimensions[h].width = w
for i in range(5, 4 + len(menu)): isi.cell(i, 1).hyperlink = f"#'{isi.cell(i, 1).value}'!A1"
wb.save(INDUK / "Data Grafik per Gambar.xlsx"); print("Tersimpan:", len(menu) - 1, "lembar")
