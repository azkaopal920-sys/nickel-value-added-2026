"""Menyusun Data Kajian Nikel.xlsx dari semua CSV di 02_data_olah. Butuh openpyxl."""
import csv
from pathlib import Path
DATA=Path(__file__).resolve().parent.parent/"02_data_olah"
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
W=Workbook(); A='Arial'
H=PatternFill('solid',fgColor='24425F'); Y=PatternFill('solid',fgColor='FFFF00'); G=PatternFill('solid',fgColor='F1F4F7')
B=Font(name=A,size=10,color='0000FF'); K=Font(name=A,size=10); X=Font(name=A,size=10,color='008000')
garis=Border(bottom=Side(style='thin',color='D5DAE0'))
def sheet(nama,judul,ket,kepala,lebar):
    s=W.create_sheet(nama); s['A1']=judul; s['A1'].font=Font(name=A,size=14,bold=True); s['A2']=ket; s['A2'].font=Font(name=A,size=9,italic=True,color='555555')
    for i,(h,l) in enumerate(zip(kepala,lebar),1):
        c=s.cell(4,i,h); c.font=Font(name=A,size=10,bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='left' if i==1 else 'center'); s.column_dimensions[L(i)].width=l
    s.row_dimensions[4].height=48; s.sheet_view.showGridLines=False; return s
def isi(s,r,c,v,fmt=None,font=None):
    f=isinstance(v,str) and v.startswith('='); x=s.cell(r,c,v); x.font=font or (K if f or isinstance(v,str) else B); x.border=garis
    if fmt:x.number_format=fmt
    return x
KB=['Halmahera Tengah','Morowali','Halmahera Selatan','Morowali Utara','Konawe','Parigi Moutong','Tolitoli']; SM=lambda k:'Pembanding' if k in KB[5:] else 'Smelter'
fl=lambda x: float(x) if x not in('',None) else None
P=list(csv.DictReader(open(DATA/'data_nikel.csv')))
# --- Hasil
h=sheet('Hasil','Hasil utama: tambahan Rp100 ekonomi menjadi apa?','Ganti tahun di sel kuning. Semua angka di tabel ini dihitung dengan rumus dari sheet Data PDRB dan Kas Daerah.',['Kabupaten','Kelompok','PDRB riil naik','Belanja warga per tambahan Rp100','Kas daerah per tambahan Rp100','Belanja riil per orang, naik per tahun','Kas daerah naik','Kas/PDRB tahun awal','Kas/PDRB tahun akhir'],[22,14,14,18,18,18,14,14,14])
h['K4']='Tahun awal';h['L4']=2021;h['K5']='Tahun akhir';h['L5']=2025
for c in('K4','K5'):h[c].font=Font(name=A,size=10,bold=True)
for c in('L4','L5'):h[c].font=Font(name=A,size=11,bold=True,color='0000FF');h[c].fill=Y
h.column_dimensions['K'].width=13
dv=DataValidation(type='list',formula1='"2019,2020,2021,2022,2023,2024,2025"');h.add_data_validation(dv);dv.add('L4');dv.add('L5')
n=len(P)+4
S=lambda col,r,t:f"SUMIFS('Data PDRB'!${col}$5:${col}${n},'Data PDRB'!$A$5:$A${n},$A{r},'Data PDRB'!$C$5:$C${n},{t})"
T=lambda r,t:f"SUMIFS('Kas Daerah'!$F$5:$F$500,'Kas Daerah'!$A$5:$A$500,$A{r},'Kas Daerah'!$C$5:$C$500,{t})"
a,z='$L$4','$L$5'
for r,k in enumerate(KB,5):
    isi(h,r,1,k,font=Font(name=A,size=10,bold=True));isi(h,r,2,SM(k))
    isi(h,r,3,f"=IFERROR({S('E',r,z)}/{S('E',r,a)}-1,\"-\")",'0%')
    isi(h,r,4,f"=IFERROR(100*({S('F',r,z)}-{S('F',r,a)})/({S('D',r,z)}-{S('D',r,a)}),\"-\")",'"Rp"0.0')
    kas=f"OR({T(r,a)}=0,{T(r,z)}=0)"
    isi(h,r,5,f"=IFERROR(IF({kas},\"-\",100*({T(r,z)}-{T(r,a)})/({S('D',r,z)}-{S('D',r,a)})),\"-\")",'"Rp"0.0;"-Rp"0.0')
    isi(h,r,6,f"=IF({a}<2020,\"-\",IFERROR((({S('G',r,z)}/{S('H',r,z)})/({S('G',r,a)}/{S('H',r,a)}))^(1/({z}-{a}))-1,\"-\"))",'0.0%')
    isi(h,r,7,f"=IF({kas},\"-\",{T(r,z)}/{T(r,a)}-1)",'0%')
    for c,t in((8,a),(9,z)):isi(h,r,c,f"=IF({T(r,t)}=0,\"-\",{T(r,t)}/{S('D',r,t)})",'0.0%')
    for c in range(3,10):h.cell(r,c).alignment=Alignment(horizontal='right')
for r,(t,x,y) in enumerate((('Rata-rata smelter',5,9),('Rata-rata pembanding',10,11)),12):
    isi(h,r,1,t,font=Font(name=A,size=10,bold=True));isi(h,r,2,'')
    isi(h,r,6,f'=IFERROR(AVERAGE(F{x}:F{y}),"-")','0.0%')
    for c in range(1,10):h.cell(r,c).fill=G
for r,t in enumerate(['Cara baca','Belanja per orang otomatis kosong kalau tahun awalnya 2019, karena jumlah penduduk terputus antara 2019 dan 2020.','Dua daerah pembanding tidak cukup untuk membuktikan sebab-akibat. Ini perbandingan pola.','Tanda "-" berarti datanya tidak ada. Angka 2024 sementara, 2025 sangat sementara.'],15):
    h.cell(r,1,t).font=Font(name=A,size=10,bold=r==15)
# --- Data PDRB
s=sheet('Data PDRB','Data PDRB, belanja warga, dan penduduk','Rp miliar; penduduk dalam ribu jiwa. Harga konstan memakai tahun dasar 2010.',['Kabupaten','Kelompok','Tahun','PDRB harga berlaku','PDRB harga konstan','Belanja warga harga berlaku','Belanja warga harga konstan','Penduduk (ribu)','Sumber'],[22,14,9,15,15,16,16,13,34])
for r,p in enumerate(P,5):
    for c,v in enumerate([p['kabupaten'],SM(p['kabupaten']),int(p['tahun']),fl(p['pdrb_adhb']),fl(p['pdrb_adhk']),fl(p['krt_adhb']),fl(p['krt_adhk']),fl(p['penduduk_ribu']),p['sumber_pdrb']],1): isi(s,r,c,v,None if c<4 or c>8 else ('#,##0.0' if c==8 else '#,##0.00'))
# --- Kas Daerah
KS=list(csv.DictReader(open(DATA/'kas_daerah.csv')))
C={(q['kabupaten'],int(q['tahun'])):q['catatan'] for q in KS}; st={(q['kabupaten'],int(q['tahun'])):q['status'] for q in KS}
TL={(q['kabupaten'],int(q['tahun'])):q['tautan'] for q in KS}
s=sheet('Kas Daerah','Pendapatan daerah menurut DJPK Kemenkeu','Rp miliar, realisasi setahun (periode Desember atau audited/perda). Anggaran = APBD Murni. TKDD = transfer pusat.',['Kabupaten','Kelompok','Tahun','Status','Anggaran pendapatan','Realisasi pendapatan','Realisasi PAD','Realisasi TKDD','Porsi TKDD','Realisasi/ anggaran','Catatan','Tautan'],[22,14,9,14,14,14,14,14,11,12,44,62])
bar=[(q['kabupaten'],int(q['tahun']),tuple(fl(q[c]) for c in('anggaran','pendapatan','pad','tkdd'))) for q in KS]
ck={(p['kabupaten'],int(p['tahun'])):fl(p['pendapatan_daerah']) for p in P}
for r,(k,y,v) in enumerate(bar,5):
    assert ck[k,y]==v[1],(k,y,v,ck[k,y])
    for c,x in enumerate([k,SM(k),y,st.get((k,y),'Desember'),*v,f'=IF(F{r}="","-",H{r}/F{r})',f'=IF(F{r}="","-",F{r}/E{r})',C.get((k,y),''),TL[k,y]],1): isi(s,r,c,x,'#,##0.00' if 5<=c<=8 else '0%' if c in(9,10) else None)
assert len(bar)==37 and sum(v is not None for v in ck.values())==36
# --- DBH
s=sheet('DBH Minerba','Dana bagi hasil minerba, 2021 dan 2025','Rp miliar, realisasi, dari halaman TKDD portal DJPK. Kabupaten tanpa smelter hampir tidak berubah.',['Kabupaten','Kelompok','Iuran tetap 2021','Royalti 2021','Total 2021','Iuran tetap 2025','Royalti 2025','Total 2025','Naik (kali)','Total 2025 / PDRB 2025','Total 2025 / kas daerah 2025'],[22,14]+[13]*9)
M={q['kabupaten']:tuple(fl(q[c]) for c in('iuran_2021','royalti_2021','iuran_2025','royalti_2025')) for q in csv.DictReader(open(DATA/'dbh_minerba.csv'))}
for r,k in enumerate(KB,5):
    m=M[k]
    v=[k,SM(k),m[0],m[1],f'=IF(COUNT(C{r}:D{r})<2,"-",C{r}+D{r})',m[2],m[3],f'=F{r}+G{r}',f'=IF(COUNT(C{r}:D{r})<2,"-",H{r}/E{r})',f"=H{r}/{S('D',r,2025)}",f"=H{r}/{T(r,2025)}"]
    for c,x in enumerate(v,1): isi(s,r,c,x,None if c<3 else '0.0"x"' if c==9 else '0.00%' if c==10 else '0%' if c==11 else '#,##0.00')
# --- Komponen
s=sheet('Isi Rp100','Isi tiap tambahan Rp100, 2021-2025','Rp miliar harga berlaku. Lainnya = belanja pemerintah, lembaga nonprofit, dan perubahan stok.',['Kabupaten','Kelompok','PDRB 2021','PDRB 2025','Belanja warga 2021','Belanja warga 2025','Investasi 2021','Investasi 2025','Ekspor neto 2021','Ekspor neto 2025','Rp100: belanja warga','Rp100: investasi','Rp100: ekspor neto','Rp100: lainnya'],[22,14]+[13]*12)
Q={(q['kabupaten'],q['tahun']):q for q in csv.DictReader(open(DATA/'komponen_nikel.csv'))}
for r,k in enumerate(KB,5):
    v=[k,SM(k)]
    for f in('pdrb_adhb','krt_adhb','investasi_adhb','net_ekspor_adhb'): v+=[float(Q[k,'2021'][f]),float(Q[k,'2025'][f])]
    v+=[f'=100*({b}{r}-{a_}{r})/(D{r}-C{r})' for a_,b in(('E','F'),('G','H'),('I','J'))]+[f'=100-SUM(K{r}:M{r})']
    for c,x in enumerate(v,1): isi(s,r,c,x,None if c<3 else '0.0' if c>10 else '#,##0.00')
# --- Survei
s=sheet('Uji Survei','Uji silang: pengeluaran per kapita disesuaikan','Ribu rupiah per orang per tahun, komponen IPM metode baru, BPS RI.',['Kabupaten','Kelompok']+[str(y) for y in range(2019,2027)]+['Naik per tahun 2021-2025'],[22,14]+[10]*8+[16])
I={(q['kabupaten'],int(q['tahun'])):int(q['pengeluaran_ribu']) for q in csv.DictReader(open(DATA/'ipm_pengeluaran_nikel.csv'))}
for r,k in enumerate(KB,5):
    for c,x in enumerate([k,SM(k)]+[I[k,y] for y in range(2019,2027)]+[f'=(I{r}/E{r})^(1/4)-1'],1): isi(s,r,c,x,None if c<3 else '0.00%' if c==11 else '#,##0')
for r,(t,x,y) in enumerate((('Rata-rata smelter',5,9),('Rata-rata pembanding',10,11)),12):
    isi(s,r,1,t,font=Font(name=A,size=10,bold=True));isi(s,r,11,f'=AVERAGE(K{x}:K{y})','0.00%')
# --- Pneumonia
s=sheet('Pneumonia','Pneumonia balita, 2019-2025','Profil Kesehatan Sulteng, tabel penemuan pneumonia balita. Halaman = halaman file PDF. Bandingkan dengan hati-hati: pencatatan antartahun dan antardaerah tidak sama.',['Kabupaten','Kelompok','Tahun','Jumlah balita','Kasus pneumonia','Termasuk kasus berat','Kasus per 1.000 balita','Tanpa kasus berat, per 1.000','Halaman PDF','Catatan','Batuk bukan pneumonia'],[22,14,9,13,13,13,15,17,11,76,15])
for r,q in enumerate(csv.DictReader(open(DATA/'pneumonia_2019_2025.csv')),5):
    y=int(q['tahun'])
    for c,x in enumerate([q['kabupaten'],SM(q['kabupaten']),y,int(q['balita']),int(q['kasus']),int(q['kasus_berat']),f'=1000*E{r}/D{r}',f'=1000*(E{r}-F{r})/D{r}',int(q['halaman_pdf']),q['catatan'],int(q['batuk_bukan_pneumonia'])],1): isi(s,r,c,x,'#,##0' if c in(4,5,6,11) else '0.0' if c in(7,8) else None)
# --- Rekonsiliasi
s=sheet('Rekonsiliasi','Perbandingan edisi lama dan baru BPS','Rp miliar. Kajian selalu memakai edisi terbaru.',['Kabupaten','Ukuran','Tahun','Edisi lama','Angka lama','Edisi baru','Angka baru','Selisih'],[22,28,9,14,14,14,14,11])
for r,q in enumerate(csv.DictReader(open(DATA/'rekonsiliasi_nikel.csv')),5):
    for c,x in enumerate([q['kabupaten'],q['ukuran'],int(q['tahun']),q['edisi_lama'],float(q['angka_lama']),q['edisi_baru'],float(q['angka_baru']),f'=G{r}/E{r}-1'],1): isi(s,r,c,x,'#,##0.00' if c in(5,7) else '0.0%' if c==8 else None)
del W['Sheet']
for s in W:
    s.freeze_panes='B5'; s.page_setup.orientation='landscape'; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr.fitToPage=True
W['Hasil'].cell(20,1,'Warna: biru = angka dari sumber, hitam = rumus, kuning = boleh diganti.').font=Font(name=A,size=10)
W.save(DATA/'Data Kajian Nikel.xlsx'); print('Tersimpan. Buka di Excel supaya rumusnya terhitung.')
