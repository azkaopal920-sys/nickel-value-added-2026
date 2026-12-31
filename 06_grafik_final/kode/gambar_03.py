"""Gambar 3 (hlm 3) | Pekerja yang disebut di tiga kawasan (ribu orang). Konawe berwarna muda karena masih rencana."""
from gaya import *

DATA = [("IWIP, Halteng", 100, ">100 ribu"), ("IMIP, Morowali", 98.266, "98 ribu"), ("Konawe (rencana)", 27, "27 ribu")]
label = {v: alih(t) for _, v, t in DATA}
k = Kanvas(448, 184, "Pekerja yang disebut: IWIP lebih dari 100 ribu, IMIP 98 ribu, Konawe 27 ribu (rencana)")
batang_mendatar(k, [x for x, _, _ in DATA], [([v for _, v, _ in DATA], [UTAMA, UTAMA, MUDA])], tulis=lambda v: label[v])
k.simpan("Gambar 03")
simpan_data("Gambar 03", ["kawasan", "ribu_orang", "label"], DATA)
