"""Uji silang Bab 5: kenaikan belanja riil per orang menurut PDRB dan menurut survei (komponen IPM). Lalu kas daerah."""
from pathlib import Path
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
AKAR = Path(__file__).resolve().parent.parent
DATA, GRAFIK, TABEL = AKAR/"02_data_olah", AKAR/"05_hasil"/"grafik", AKAR/"05_hasil"/"tabel"
d=pd.read_csv(DATA/"data_nikel.csv"); i=pd.read_csv(DATA/"ipm_pengeluaran_nikel.csv")
d["v"]=d.krt_adhk/d.penduduk_ribu
def laju(t,c,a,b):
    p=t.pivot(index=["smelter","kabupaten"],columns="tahun",values=c); return 100*((p[b]/p[a])**(1/(b-a))-1)
h=pd.DataFrame({"PDRB_2125":laju(d,"v",2021,2025),"IPM_2125":laju(i,"pengeluaran_ribu",2021,2025),"IPM_1925":laju(i,"pengeluaran_ribu",2019,2025),"IPM_2225":laju(i,"pengeluaran_ribu",2022,2025),"IPM_2126":laju(i,"pengeluaran_ribu",2021,2026)})
h.round(2).to_csv(TABEL/"03_uji_survei.csv")
print("Kenaikan per tahun, persen\n",h.round(2).to_string(),"\n\nRata-rata kelompok (1 = smelter)\n",h.groupby(level=0).mean().round(2).to_string())
p=d.pivot(index=["smelter","kabupaten"],columns="tahun",values="pendapatan_daerah"); q=d.pivot(index=["smelter","kabupaten"],columns="tahun",values="pdrb_adhb")
print("\nPendapatan daerah, Rp miliar\n",p[[2021,2022,2023,2024,2025]].to_string())
k=pd.DataFrame({"naik_2125_%":100*(p[2025]/p[2021]-1),"per100_2125":100*(p[2025]-p[2021])/(q[2025]-q[2021]),"per100_2124":100*(p[2024]-p[2021])/(q[2024]-q[2021]),"thd_PDRB_2021_%":100*p[2021]/q[2021],"thd_PDRB_2025_%":100*p[2025]/q[2025]}).round(2)
print("\n",k.round(1).to_string()); k.to_csv(TABEL/"03_kas_daerah.csv")
b=pd.read_csv(DATA/"dbh_minerba.csv").set_index("kabupaten"); t=d[d.tahun==2025].set_index("kabupaten")
b["dbh_2021"]=b.iuran_2021+b.royalti_2021; b["dbh_2025"]=b.iuran_2025+b.royalti_2025; b["kali"]=b.dbh_2025/b.dbh_2021
b["persen_pdrb"]=100*b.dbh_2025/t.pdrb_adhb; b["persen_kas"]=100*b.dbh_2025/t.pendapatan_daerah
print("\nDBH minerba\n",b.iloc[:,-5:].round(2).to_string()); b.round(2).to_csv(TABEL/"03_dbh_minerba.csv")

# Grafik Bab 5: dua ukuran, dua kelompok
g=h[["PDRB_2125","IPM_2125"]].reset_index().sort_values(["smelter","IPM_2125"]).reset_index(drop=True)
f,ax=plt.subplots(figsize=(10,5.2))
for i,r in g.iterrows():
    w="#C2410C" if r.smelter else "#24425F"
    ax.plot([r.PDRB_2125,r.IPM_2125],[i,i],color="#D5DAE0",lw=5,zorder=1,solid_capstyle="round")
    ax.scatter(r.PDRB_2125,i,s=95,color=w,zorder=3); ax.scatter(r.IPM_2125,i,s=95,facecolor="white",edgecolor=w,lw=2.2,zorder=3)
ax.set_yticks(range(len(g)),g.kabupaten,fontsize=11); ax.set_xlim(0,5.4); ax.set_xticks(range(6),[f"{v}%" for v in range(6)]); ax.grid(axis="x",color="#EAEAEA"); ax.set_axisbelow(True); ax.tick_params(length=0); ax.axhline(1.5,color="#999",lw=.8,ls=":")
for z in ax.spines.values(): z.set_visible(False)
f.text(.02,1.03,"Belanja per orang di daerah smelter tidak terbukti naik lebih cepat\nKenaikan riil per tahun, 2021-2025",fontsize=13,weight="bold",va="bottom")
f.text(.02,.945,"Titik penuh: menurut PDRB.  Titik kosong: menurut survei BPS.  Merah: smelter.  Biru: pembanding.",fontsize=10,color="#444")
m=h.groupby(level=0).mean()
n=lambda v,d: f"{v:.{d}f}".replace(".",",")
f.text(.02,.01,f"Rata-rata PDRB: smelter {n(m.PDRB_2125[1],2)}%, pembanding {n(m.PDRB_2125[0],2)}%. Rata-rata survei: smelter {n(m.IPM_2125[1],2)}%, pembanding {n(m.IPM_2125[0],2)}%.\nSumber: BPS, diolah.",fontsize=9,color="#555",va="top")
f.savefig(GRAFIK/"03_uji_survei.png",dpi=170,bbox_inches="tight")
