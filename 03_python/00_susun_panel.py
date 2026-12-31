"""Menyusun panel utama dari angka yang disalin tangan dari publikasi BPS, lalu mencocokkannya.
Jalankan: python 03_python/00_susun_panel.py
Urutan angka tiap tahun: PDRB berlaku, PDRB konstan, belanja RT berlaku, belanja RT konstan (Rp miliar), penduduk (ribu). Lalu kas daerah (Rp miliar).
Skrip ini TIDAK menimpa 02_data_olah. Hasilnya disimpan di 05_hasil/cek dan dibandingkan dengan data_nikel.csv."""
import csv, sys
from pathlib import Path
AKAR=Path(__file__).resolve().parent.parent; CEK=AKAR/"05_hasil"/"cek"; CEK.mkdir(parents=True,exist_ok=True)
R=[]
def add(k,s,src,rows,rev):
    for y,pb,pk,cb,ck,pop in rows: R.append([k,s,y,pb,pk,cb,ck,pop,rev.get(y,''),src])
Z=lambda y,*c: list(zip(y,*c)); N=range(2021,2026); O=[2019,2020]
add('Morowali',1,'BPS edisi 2018-2022',Z(O,[45349,62148],[34103,43902],[4904,5251],[3066,3242],[121,160]),{2019:1165.57,2020:1292.60})
add('Morowali',1,'BPS edisi 2021-2025',Z(N,[98917,146772,158049,173865,188862],[55001,70621,84989,98809,109491],[5706,6487,6952,7917,8668],[3492,3831,3959,4260,4507],[164,167,170,173,176]),{2021:1533.67,2022:1617.05,2023:1911.17,2024:2966.37,2025:2762.35})
add('Morowali Utara',1,'BPS edisi 2019-2023',Z(O,[11091,11161],[8090,8072],[4847,4793],[3249,3144],[121,120]),{})
add('Morowali Utara',1,'BPS edisi 2021-2025',Z(N,[13099,21082,26434,30234,37857],[8924,12169,14973,17073,20483],[5108,5878,6271,6848,7479],[3283,3630,3703,3853,4054],[122,124,126,128,130]),{2021:1085.56,2023:1140.01,2025:1449.47})
add('Konawe',1,'BPS edisi 2017-2021',Z(O,[9514.36,10303.73],[6904.79,7348.39],[5568.44,5630.54],[3928.24,3904.24],['','']),{})
add('Konawe',1,'BPS edisi 2021-2025',Z(N,[11542.29,14269.55,18295.41,20747.72,24076.60],[7954.41,9177.94,11244.66,12573.86,14118.44],[5831.57,6264.11,6912.27,7491.27,8065.18],[3977.90,4076.16,4299.18,4589.16,4860.41],[260.29,264.93,269.52,274.07,278.55]),{2021:1418.86,2023:1608.56,2025:1875.91})
add('Halmahera Tengah',1,'BPS edisi 2019-2023',Z(O,[2416.99,3291.70],[1518.91,2003.83],[800.03,814.07],[547.09,541.79],[55.728,57.101]),{})
add('Halmahera Tengah',1,'BPS edisi 2021-2025',Z(N,[9667.27,21311.23,28974.35,32880.44,54961.04],[5247.03,10618.78,15366.64,18207.19,29581.23],[894.60,977.84,1087.56,1173.81,1277.34],[579.00,622.87,662.98,699.42,743.28],[57.915,59.199,60.482,66.052,68.220]),{2021:959.15,2024:2016.64,2025:2090.53})
add('Halmahera Selatan',1,'BPS edisi 2018-2022',Z(O,[7221.42,8714.83],[4865.86,5723.96],[3401.07,3469.61],[2332.49,2317.70],[231.330,247.602]),{})
add('Halmahera Selatan',1,'BPS edisi 2021-2025 (lampiran)',Z(N,[10923.68,14328.10,18228.01,22027.79,30766.41],[6538.17,7936.06,10431.77,13172.57,18130.13],[3725.71,4014.63,4324.81,4567.28,4967.24],[2423.53,2543.52,2627.45,2703.05,2878.53],[251.690,255.795,260.758,264.926,269.008]),{2021:1579.96,2022:1636.15,2025:2041.44})
add('Tolitoli',0,'BPS edisi 2018-2022',Z(O,[8452.60,8320.82],[5729.04,5534.73],[4657.01,4623.45],[2932.19,2846.69],[235,224.70]),{})
add('Tolitoli',0,'BPS edisi 2021-2025',Z(N,[8901.21,9697.26,10368.93,11074.94,11900.53],[5776.24,5986.58,6197.36,6403.50,6646.27],[4872.80,5290.34,5803.63,6218.36,6749.40],[2908.84,3022.58,3189.60,3339.85,3520.18],[227.10,229.45,231.71,233.90,236.02]),{2021:1146.37,2023:1080.28,2025:1129.10})
add('Parigi Moutong',0,'BPS edisi 2018-2022',Z(O,[17844.98,17197.68],[11676.77,11098.50],[11086.19,10826.44],[7074.21,6800.12],[490.915,439.565]),{})
add('Parigi Moutong',0,'BPS edisi 2021-2025',Z(N,[18438.95,20061.50,21664.14,23475.94,25512.38],[11616.82,12047.38,12479.50,12926.58,13433.29],[11409.74,12088.81,13300.39,14226.79,15407.99],[6986.93,7213.87,7640.61,8046.12,8436.60],[444.268,449.530,454.697,459.781,464.772]),{2021:1557.98,2023:1661.84,2025:1720.10})
f=open(CEK/'panel_disusun_ulang.csv','w',newline=''); w=csv.writer(f); w.writerow('kabupaten smelter tahun pdrb_adhb pdrb_adhk krt_adhb krt_adhk penduduk_ribu pendapatan_daerah sumber_pdrb'.split());w.writerows(R); f.close()
cek={('Morowali',2019):10.81,('Morowali',2020):8.45,('Morowali Utara',2019):43.70,('Morowali Utara',2020):42.95,('Konawe',2019):58.53,('Konawe',2020):54.65,('Halmahera Tengah',2019):33.10,('Halmahera Tengah',2020):24.73,('Halmahera Tengah',2023):3.75,('Halmahera Tengah',2024):3.57,('Halmahera Tengah',2025):2.32,('Halmahera Selatan',2019):47.10,('Halmahera Selatan',2020):39.81,('Halmahera Selatan',2021):34.11,('Halmahera Selatan',2022):28.02,('Halmahera Selatan',2023):23.73,('Halmahera Selatan',2024):20.73,('Halmahera Selatan',2025):16.15,('Tolitoli',2019):55.1,('Tolitoli',2020):55.6,('Parigi Moutong',2019):62.12,('Parigi Moutong',2020):62.95,('Morowali',2025):4.59}
b0=[(r[0],r[2],round(100*r[5]/r[3],2),cek[r[0],r[2]]) for r in R if (r[0],r[2]) in cek and abs(100*r[5]/r[3]-cek[r[0],r[2]])>.06]
print('baris',len(R),'| porsi dicek',len(cek),'| tidak cocok:',b0)
# rekonsiliasi: tahun sama, dua edisi
K=[['kabupaten','tahun','edisi_lama','pdrb_lama','edisi_baru','pdrb_baru']]
for x in [('Morowali',2021,'2018-2022',98917,'2021-2025',98917),('Morowali',2022,'2018-2022',146599,'2021-2025',146772),('Morowali',2019,'2015-2019',24327,'2018-2022',45349),('Halmahera Tengah',2020,'2016-2020',3163.57,'2019-2023',3291.70),('Halmahera Tengah',2021,'2019-2023',9667.27,'2021-2025',9667.27),('Halmahera Tengah',2023,'2020-2024',28509.82,'2021-2025',28974.35),('Halmahera Tengah',2024,'2020-2024',32302.24,'2021-2025',32880.44),('Halmahera Selatan',2021,'2018-2022',10925.05,'2021-2025',10923.68),('Halmahera Selatan',2022,'2018-2022',14301.10,'2021-2025',14328.10),('Tolitoli',2021,'2018-2022',8901.21,'2021-2025',8901.21),('Tolitoli',2024,'2020-2024',11074.94,'2021-2025',11074.94),('Tolitoli',2019,'2015-2019',8545.1,'2018-2022',8452.60),('Parigi Moutong',2021,'2018-2022',18438.95,'2021-2025',18438.95),('Parigi Moutong',2024,'2020-2024',23475.94,'2021-2025',23475.94),('Parigi Moutong',2019,'2015-2019',18729.00,'2018-2022',17844.98),('Konawe',2021,'2017-2021',11370.36,'2021-2025',11542.29),('Morowali Utara',2021,'2019-2023',13099,'2021-2025',13099)]: K.append(list(x))
K[0].append('selisih_persen')
for x in K[1:]: x.append(round(100*(x[5]/x[3]-1),2)); print(x[0],x[1],x[2],'->',x[4],x[6],'%')
with open(CEK/'rekonsiliasi_disusun_ulang.csv','w',newline='') as f: csv.writer(f).writerows(K)
# Panel hasil susun ulang harus sama persis dengan data yang dipakai
L={(q['kabupaten'],int(q['tahun'])):q for q in csv.DictReader(open(AKAR/'02_data_olah'/'data_nikel.csv',encoding='utf-8'))}
KAS={(q['kabupaten'],int(q['tahun'])):q['pendapatan'] for q in csv.DictReader(open(AKAR/'02_data_olah'/'kas_daerah.csv',encoding='utf-8'))}
beda=[]
for r in R:
    q=L[r[0],r[2]]
    for nama,v in zip(('pdrb_adhb','pdrb_adhk','krt_adhb','krt_adhk','penduduk_ribu','pendapatan_daerah'),r[3:9]):
        v=v if v!='' or nama!='pendapatan_daerah' else KAS.get((r[0],r[2]),'')   # kas yang belum tercatat di atas diambil dari kas_daerah.csv
        a=float(v) if v!='' else None; b=float(q[nama]) if q[nama] else None
        if a!=b: beda.append((r[0],r[2],nama,a,b))
print('Dibandingkan dengan data_nikel.csv, yang berbeda:',len(beda))
for x in beda: print('  ',x)
if b0: sys.exit('Ada porsi yang tidak cocok')
