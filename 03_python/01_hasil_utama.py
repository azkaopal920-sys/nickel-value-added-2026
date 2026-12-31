"""Kajian nikel: dari tiap tambahan Rp100 ekonomi, berapa jadi belanja warga dan kas daerah?
Jalankan: python 03_python/01_hasil_utama.py   (butuh pandas dan matplotlib)
"""
# Catatan: penduduk 2019 dan 2021 tidak sebanding (penyesuaian Sensus 2020), jadi ukuran per orang hanya dibaca dari 2021.
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
DATA, GRAFIK, TABEL = AKAR/"02_data_olah", AKAR/"05_hasil"/"grafik", AKAR/"05_hasil"/"tabel"
d = pd.read_csv(DATA/"data_nikel.csv")
assert len(d) == 49, "data_nikel.csv seharusnya 49 baris"

def hitung(d, awal, akhir):
    a = d[d.tahun == awal].set_index("kabupaten"); b = d[d.tahun == akhir].set_index("kabupaten")
    k = a.index.intersection(b.index); a, b = a.loc[k], b.loc[k]
    h = pd.DataFrame({"smelter": a.smelter})
    h["per100_belanja"] = 100*(b.krt_adhb-a.krt_adhb)/(b.pdrb_adhb-a.pdrb_adhb)
    h["per100_belanja_riil"] = 100*(b.krt_adhk-a.krt_adhk)/(b.pdrb_adhk-a.pdrb_adhk)
    h["per100_kas"] = 100*(b.pendapatan_daerah-a.pendapatan_daerah)/(b.pdrb_adhb-a.pdrb_adhb)
    h["tumbuh_pdrb_riil"] = 100*(b.pdrb_adhk/a.pdrb_adhk-1)
    h["tumbuh_penduduk"] = 100*(b.penduduk_ribu/a.penduduk_ribu-1)
    pa, pb = a.krt_adhk/a.penduduk_ribu, b.krt_adhk/b.penduduk_ribu
    h["tumbuh_belanja_riil_per_orang"] = 100*(pb/pa-1)
    h["belanja_riil_per_orang_per_tahun"] = 100*((pb/pa)**(1/(akhir-awal))-1)
    if awal < 2020:   # penduduk terputus antara 2019 dan 2020, jadi ukuran per orang tidak dihitung
        h[["tumbuh_penduduk", "tumbuh_belanja_riil_per_orang", "belanja_riil_per_orang_per_tahun"]] = float("nan")
    return h

if __name__ == "__main__":
    pd.set_option("display.width", 200, "display.max_columns", 20)
    for t0, t1 in [(2021, 2025), (2019, 2025), (2020, 2025), (2021, 2024), (2022, 2025)]:
        print(f"\n== {t0}-{t1} ==\n", hitung(d, t0, t1).round(1).to_string())
    u = hitung(d, 2021, 2025)
    u.round(2).to_csv(TABEL/"01_hasil_utama.csv")
    g = u.sort_values("per100_belanja")
    lab = list(g.index)
    w = ["#C2410C" if s else "#9AA3AE" for s in g.smelter]
    plt.rcParams["font.family"] = "DejaVu Sans"
    f, ax = plt.subplots(1, 2, figsize=(12, 4.9), gridspec_kw={"wspace": .5})
    ax[0].barh(lab, g.per100_belanja, color=w)
    for i, v in enumerate(g.per100_belanja): ax[0].text(v+1, i, f"Rp{v:.1f}".replace(".", ","), va="center", fontsize=10)
    ax[0].set_title("Dari tiap tambahan Rp100 ekonomi,\nberapa menjadi belanja warga", loc="left", fontsize=12, weight="bold"); ax[0].set_xlim(0, 75)
    ax[1].barh(lab, g.belanja_riil_per_orang_per_tahun, color=w)
    for i, v in enumerate(g.belanja_riil_per_orang_per_tahun): ax[1].text(v+.08, i, f"{v:.1f}%".replace(".", ","), va="center", fontsize=10)
    ax[1].set_title("Belanja warga per orang setelah inflasi,\nrata-rata kenaikan per tahun", loc="left", fontsize=12, weight="bold"); ax[1].set_xlim(0, 6)
    for x in ax:
        x.xaxis.set_visible(False); x.tick_params(axis="y", length=0)
        for s in x.spines.values(): s.set_visible(False)
    f.legend([plt.Rectangle((0,0),1,1,color="#C2410C"), plt.Rectangle((0,0),1,1,color="#9AA3AE")], ["Daerah smelter", "Pembanding"], loc="lower left", bbox_to_anchor=(.05,-.03), ncol=2, frameon=False)
    f.text(.98, -.01, "2021-2025, angka 2025 sangat sementara. Sumber: BPS kabupaten, diolah.", ha="right", fontsize=9, color="#555")
    f.savefig(GRAFIK / "01_hasil_utama.png", dpi=170, bbox_inches="tight")
    print("\nGrafik tersimpan di", GRAFIK / "01_hasil_utama.png")
