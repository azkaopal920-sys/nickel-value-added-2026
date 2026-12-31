"""Alur 1 dan 2 (hlm 17) | Dua jalur risiko. Ini bagan penilaian, bukan hasil pengukuran."""
from gaya import *

ALUR = {"Alur 1 Keputusan di Jakarta": ["Kuota\ndipangkas", "Tambang\nberhenti", "Pesanan ke\nusaha sepi", "Kas daerah\nrawan"],
        "Alur 2 Utang perusahaan": ["Utang\nmenumpuk", "Tungku\npadam", "Pekerja\ndilepas", "Warung\nrawan sepi"]}
for nama, tahap in ALUR.items():
    k = Kanvas(604, 72, ", ".join(t.replace("\n", " ") for t in tahap))
    for i, t in enumerate(tahap):
        x = i * 158
        k.kotak(x, 0, 130, 72, TUA, 6); k.teks(x + 65, 36, t, "tengah", 17.5, LATAR, True)
        if i < 3: k.panah(x + 134, 36, x + 154, SEDANG, 3, 7)
    k.simpan(nama)
