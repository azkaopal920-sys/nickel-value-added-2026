"""Menggambar semua gambar, versi Indonesia lalu Inggris.
Jalankan dari mana saja: python jalankan_semua.py      (satu gambar saja: python gambar_09.py)"""
import os, subprocess, sys
from pathlib import Path

KODE = Path(__file__).resolve().parent
skrip = sorted(KODE.glob("gambar_*.py")) + [KODE / "alur_guncangan.py"]
gagal = []
for bahasa in ("id", "en"):
    print(f"== Bahasa: {bahasa} ==", flush=True)
    for s in skrip:
        if subprocess.run([sys.executable, str(s)], env={**os.environ, "BAHASA": bahasa, "PYTHONIOENCODING": "utf-8"}).returncode: gagal.append((bahasa, s.name))
print("Selesai.", len(skrip), "skrip per bahasa. Gagal:", gagal or "tidak ada")
sys.exit(bool(gagal))
