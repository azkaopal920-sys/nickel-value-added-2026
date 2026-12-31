"""Tambahan Rp100 PDRB 2021-2025 (harga berlaku) menjadi apa?"""
from pathlib import Path
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
AKAR = Path(__file__).resolve().parent.parent
DATA, GRAFIK, TABEL = AKAR/"02_data_olah", AKAR/"05_hasil"/"grafik", AKAR/"05_hasil"/"tabel"
d = pd.read_csv(DATA/"komponen_nikel.csv").set_index(["kabupaten","tahun"])
s = d.xs(2025,level=1)-d.xs(2021,level=1)
h = pd.DataFrame({k:100*s[c]/s.pdrb_adhb for k,c in [("Belanja warga","krt_adhb"),("Investasi","investasi_adhb"),("Ekspor neto","net_ekspor_adhb")]})
h["Lainnya"] = 100-h.sum(axis=1)          # pemerintah, lembaga nonprofit, perubahan stok
h = h.sort_values("Belanja warga",ascending=False)
print(h.round(1).to_string()); h.round(2).to_csv(TABEL/"02_isi_rp100.csv")
W = dict(zip(h.columns,["#C2410C","#8FA3B8","#24425F","#DDE1E6"])); T = dict(zip(h.columns,["white","#111","white","#111"]))
f,ax = plt.subplots(figsize=(11,5.6))
for i,(k,r) in enumerate(h[::-1].iterrows()):
    kiri=neg=0
    for c,v in r.items():
        x = kiri if v>=0 else neg+v
        ax.barh(i,abs(v),left=x,color=W[c],height=.66)
        if abs(v)>=5: ax.text(x+abs(v)/2,i,f"{v:.0f}".replace("-","−"),ha="center",va="center",color=T[c],fontsize=10.5)
        if v>=0: kiri+=v
        else: neg+=v
    ax.text(110,i,f"Rp{r['Belanja warga']:.1f}".replace('.',','),color=W['Belanja warga'],weight='bold',va='center',fontsize=12)
ax.text(110,len(h)-.42,'Jadi belanja\nwarga',color=W['Belanja warga'],fontsize=9.5,va='bottom'); ax.set_xlim(-8,124)
ax.set_yticks(range(len(h)),h.index[::-1],fontsize=11); ax.xaxis.set_visible(False); ax.tick_params(axis="y",length=0)
for z in ax.spines.values(): z.set_visible(False)
ax.axhline(4.5,color="#999",lw=.8,ls=":")
f.text(.02,1.02,"Di daerah smelter, tambahan ekonominya lebih banyak dijual keluar\nIsi tiap tambahan Rp100 ekonomi, 2021-2025",fontsize=13,weight="bold",va="bottom")
f.legend([plt.Rectangle((0,0),1,1,color=c) for c in W.values()],list(W),loc="upper left",bbox_to_anchor=(.01,1.0),ncol=4,frameon=False)
f.text(.02,-.02,"Dua daerah teratas adalah pembanding tanpa smelter. Angka di bawah Rp5 tidak ditulis; nilai minus berarti berkurang.\nAngka 2025 sangat sementara. Sumber: BPS kabupaten, diolah.",fontsize=9,color="#555",va="top")
f.savefig(GRAFIK/"02_isi_rp100.png",dpi=170,bbox_inches="tight")
