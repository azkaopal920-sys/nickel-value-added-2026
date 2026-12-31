"""Gambar 27 (hlm 17) | Linimasa guncangan 2026. Hijau: tambang berjalan. Bata: tambang berhenti. Emas: smelter GNI.
Jarak antarperistiwa tidak mengikuti skala waktu."""
from gaya import *

k = Kanvas(928, 205, "Linimasa: kuota Weda Bay dipangkas, habis pada Mei, GNI melepas pekerja, tambang beroperasi lagi pada September")
LEBAR, y, BERHENTI = 164, 100, 404
UJUNG = k.w - LEBAR
for x, warna, tanggal, isi in [(0, UTAMA, "2025", "Kuota Weda Bay\nmasih 42 juta ton"), (UJUNG, UTAMA, "September", "Weda Bay mulai\nberoperasi lagi")]:
    k.kotak(x + 1, y - 72, LEBAR - 2, 144, "none", 10, warna, 1.6, "3 4")
    k.kotak(x + 8, y - 65, LEBAR - 16, 130, LATAR, 7)
    k.teks(x + LEBAR / 2, y - 32, tanggal, "tengah", 18, warna, True); k.teks(x + LEBAR / 2, y + 16, isi, "tengah", 15.5, spasi=1.4)
k.garis(LEBAR, y, BERHENTI, y, UTAMA, 4); k.garis(BERHENTI, y, UJUNG, y, BATA, 4)
k.titik(LEBAR, y, 6.5, UTAMA); k.titik(UJUNG, y, 6.5, BATA)
k.garis(BERHENTI, y - 52, BERHENTI, y + 20, BATA, 2, "5 5")
k.jalur([(BERHENTI, y - 92), (BERHENTI + 25, y - 55), (BERHENTI - 25, y - 55)], BATA, 5, BATA, True)
k.teks(BERHENTI, y - 67, "!", "tengah", 24, LATAR, True)
k.teks((LEBAR + BERHENTI) / 2, y - 36, "Tambang masih berjalan", "tengah", 15, UTAMA, True)
k.teks((BERHENTI + UJUNG) / 2 + 6, y - 36, "Tambang berhenti sekitar empat bulan", "tengah", 15, BATA, True)
for x, tanggal, isi, w1, w2 in [(268, "11 Februari", "Kuota dipangkas\njadi 12 juta ton", UTAMA, TUA), (BERHENTI, "Mei", "Kuota habis,\ntambang berhenti", BATA, BATA),
                               (542, "19 Juni", "GNI masuk\nproses utang", EMAS, EMAS_TUA), (680, "5 Agustus", "GNI melepas\n1.900 pekerja", EMAS, EMAS_TUA)]:
    if x != BERHENTI: k.garis(x, y, x, y + 14, w1, 2.4)
    k.jalur([(x, y + 12), (x + 7, y + 25), (x - 7, y + 25)], isi=w1, tebal=0, tutup=True)
    k.teks(x, y + 43, tanggal, "tengah", 17, w2, True); k.teks(x, y + 77, isi, "tengah", 15, spasi=1.35)
k.simpan("Gambar 27")
simpan_data("Gambar 27", ["waktu", "peristiwa"], [("2025", "Kuota Weda Bay masih 42 juta ton"), ("11 Februari 2026", "Kuota dipangkas jadi 12 juta ton"), ("Mei 2026", "Kuota habis, tambang berhenti"),
            ("19 Juni 2026", "GNI masuk proses utang"), ("5 Agustus 2026", "GNI melepas 1.900 pekerja"), ("September 2026", "Weda Bay mulai beroperasi lagi")])
