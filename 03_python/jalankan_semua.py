"""Menjalankan semua olah data dan pengecekan, lalu menyimpan keluarannya di 05_hasil/log_python.
Jalankan: python 03_python/jalankan_semua.py
05_unduh_djpk.py tidak ikut karena mengunduh dari internet. 07_olah_peta.py dilewati kalau shapely belum terpasang."""
import importlib.util, os, subprocess, sys
from pathlib import Path
SINI = Path(__file__).resolve().parent; LOG = SINI.parent/"05_hasil"/"log_python"; LOG.mkdir(parents=True, exist_ok=True); gagal = []
for s in ["00_susun_panel", "01_hasil_utama", "02_isi_rp100", "03_uji_survei_dan_kas", "04_pneumonia", "07_olah_peta", "08_jejak_sumber", "09_cek_angka_naskah"]:
    if s == "07_olah_peta" and not importlib.util.find_spec("shapely"): print("LEWAT ", s, "(pip install shapely)"); continue
    r = subprocess.run([sys.executable, str(SINI/f"{s}.py")], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    (LOG/f"{s}.txt").write_text(r.stdout + r.stderr, encoding="utf-8"); print("OK    " if r.returncode == 0 else "GAGAL ", s); gagal += [s] * bool(r.returncode)
print("Selesai. Gagal:", gagal or "tidak ada")
