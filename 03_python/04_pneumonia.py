"""Bab 6: pneumonia balita per 1.000 balita, 2019-2025. Sumber: Profil Kesehatan Sulteng, tabel penemuan pneumonia balita."""
from pathlib import Path
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
AKAR = Path(__file__).resolve().parent.parent
DATA, GRAFIK, TABEL = AKAR/"02_data_olah", AKAR/"05_hasil"/"grafik", AKAR/"05_hasil"/"tabel"
d=pd.read_csv(DATA/"pneumonia_2019_2025.csv")
d["per_1000"]=1000*d.kasus/d.balita; d["ringan_per_1000"]=1000*(d.kasus-d.kasus_berat)/d.balita
for c,j in [("per_1000","Kasus per 1.000 balita"),("ringan_per_1000","Tanpa kasus berat, per 1.000 balita"),("kasus","Jumlah kasus"),("kasus_berat","Kasus berat"),("balita","Jumlah balita")]:
    print("\n"+j+"\n",d.pivot(index="kabupaten",columns="tahun",values=c).round(1).to_string())
d.drop(columns="catatan").round(2).to_csv(TABEL/"04_pneumonia.csv",index=False)
r=d.pivot(index="kabupaten",columns="tahun",values="kasus")
print("\nUji: jumlah kasus 2025 dibanding 2019, tanpa memakai jumlah balita (kali)\n",(r[2025]/r[2019]).round(1).to_string())
p=d.pivot(index="tahun",columns="kabupaten",values="per_1000")
W={"Morowali":"#C2410C","Morowali Utara":"#E39A6B","Tolitoli":"#24425F","Parigi Moutong":"#8FA3B8"}
f,ax=plt.subplots(figsize=(10.5,5.4))
ax.axvspan(2022.5,2025.3,color="#F3EEE8",zorder=0)
ax.text(2022.58,98,"Sejak 2023 kasus berat Morowali melonjak.\nPada 2024-2025, hanya Palu dan\nMorowali yang memasukkan laporan RS\ndan klinik swasta",fontsize=9,color="#555",va="top")
for k,w in W.items():
    ax.plot(p.index,p[k],color=w,lw=2.8 if k=="Morowali" else 2,marker="o",ms=5)
    ax.text(2025.12,p.loc[2025,k],f"{k} {p.loc[2025,k]:.0f}",color=w,va="center",fontsize=10.5,weight="bold")
ax.text(2018.95,p.loc[2019,"Morowali"],f'{p.loc[2019,"Morowali"]:.0f}',color=W["Morowali"],ha="right",va="center",weight="bold")
ax.annotate(f'{p.loc[2024,"Morowali"]:.0f}',(2024,p.loc[2024,"Morowali"]),xytext=(0,7),textcoords="offset points",ha="center",color=W["Morowali"],weight="bold")
ax.set_xlim(2018.7,2026.6); ax.set_ylim(0,100); ax.set_xticks(range(2019,2026)); ax.set_yticks([0,20,40,60]); ax.grid(axis="y",color="#E5E5E5",lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
f.text(.06,.97,"Pneumonia balita yang tercatat naik tajam di Morowali\nKasus per 1.000 balita, 2019-2025",fontsize=13,weight="bold",va="bottom")
f.text(.06,-.02,"Merah dan oranye: daerah smelter. Biru: pembanding. Kenaikan bisa berasal dari penyakit, pencatatan yang lebih lengkap, atau keduanya.\nSumber: Profil Kesehatan Provinsi Sulawesi Tengah 2019-2025, diolah.",fontsize=8.8,color="#555",va="top")
f.savefig(GRAFIK/"04_pneumonia.png",dpi=170,bbox_inches="tight")
