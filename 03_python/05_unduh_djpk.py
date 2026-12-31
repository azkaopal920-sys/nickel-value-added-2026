"""Unduh APBD dan TKD (termasuk DBH minerba) 7 kabupaten, 2021-2025, dari portal DJPK Kemenkeu.
Jalankan: python 03_python/05_unduh_djpk.py   (tidak butuh library tambahan). Hasilnya masuk ke folder APBD dan TKD di 01_data_mentah/apbd_djpk."""
import time, urllib.request
from pathlib import Path

F = Path(__file__).resolve().parent.parent/"01_data_mentah"/"apbd_djpk"
KODE = {"Morowali": ("19","06"), "MorowaliUtara": ("19","13"), "Tolitoli": ("19","04"), "ParigiMoutong": ("19","09"),
        "Konawe": ("21","02"), "HalmaheraTengah": ("27","01"), "HalmaheraSelatan": ("27","05")}
URL = {"APBD": "https://djpk.kemenkeu.go.id/portal/csv_apbd?type=apbd&periode=12&tahun={t}&provinsi={p}&pemda={k}",
       "TKD": "https://djpk.kemenkeu.go.id/portal/csv?type=tkdd&tahun={t}&provinsi={p}&pemda={k}"}
gagal = []
for jenis, pola in URL.items():
    (F/jenis).mkdir(exist_ok=True)
    for nama, (p, k) in KODE.items():
        for t in range(2021, 2026):
            tujuan = F/jenis/f"{jenis}_{t}_{nama}.xls"
            if tujuan.exists(): continue
            try:
                r = urllib.request.Request(pola.format(t=t, p=p, k=k), headers={"User-Agent": "Mozilla/5.0"})
                isi = urllib.request.urlopen(r, timeout=60).read()
                if len(isi) < 100 or b"Pendapatan Daerah" not in isi and b"TRANSFER KE DAERAH" not in isi.upper(): raise ValueError("isinya bukan data")
                tujuan.write_bytes(isi); print("OK   ", tujuan.name)
            except Exception as e:
                gagal.append(tujuan.name); print("GAGAL", tujuan.name, "|", e)
            time.sleep(1)
print("\nSelesai. Gagal:", len(gagal), gagal)
