"""Gambar 16 (hlm 11) | Berapa kali lipat ekonomi dan kas daerah dari 2021 ke 2025 (harga berlaku)."""
from gaya import *
from data import *

nama = urut(kali_ekonomi)
k = Kanvas(928, 350, "Kelipatan PDRB dan kas daerah tujuh kabupaten, 2021 ke 2025", atas=26)
k.legenda((UTAMA, "Ekonomi (PDRB)"), (EMAS, "Kas daerah"))
batang_mendatar(k, nama, [([kali_ekonomi[x] for x in nama], UTAMA), ([kali_kas[x] for x in nama], EMAS)], kiri=152, tulis=lambda v: angka(v) + "×", isi=.7)
k.simpan("Gambar 16")
simpan_data("Gambar 16", ["kabupaten", "kali_lipat_ekonomi", "kali_lipat_kas"], [(x, kali_ekonomi[x], kali_kas[x]) for x in nama])
