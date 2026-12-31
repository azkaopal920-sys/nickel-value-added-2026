"""Memotong dan menyederhanakan batas kabupaten untuk peta (Gambar 4). Butuh shapely: pip install shapely
Data: geoBoundaries gbOpen IDN ADM2 (BPS dan OCHA, 2020), CC BY 3.0 IGO.
https://www.geoboundaries.org/api/current/gbOpen/IDN/ADM2/"""
import json
from pathlib import Path
AKAR=Path(__file__).resolve().parent.parent
from shapely.geometry import shape,box
from shapely.ops import unary_union
from shapely import make_valid
d=json.load(open(AKAR/'01_data_mentah'/'peta'/'geoBoundaries_IDN_ADM2.json',encoding='utf-8')); B=box(118.55,-5.95,129.3,2.65)
F={'Halmahera Tengah','Halmahera Selatan','Morowali','Morowali Utara','Konawe','Parigi Moutong','Toli-Toli'}
O={};L=[]
for f in d['features']:
    g=make_valid(shape(f['geometry']))
    if not g.intersects(B): continue
    n=f['properties']['shapeName']
    if n in F: O[n.replace('Toli-Toli','Tolitoli')]=g.intersection(B)
    else: L.append(g.buffer(.004))
O['_']=unary_union(L).intersection(B); O['_']=unary_union([p for p in O['_'].geoms if not (p.bounds[0]<118.6 or (p.bounds[2]>129.25) or (p.centroid.x>125 and p.centroid.y<-2.4))])
def R(g):
    P=[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>.0025]
    return [[[round(x,3),round(y,3)] for x,y in r.coords] for p in P for r in [p.exterior]+[i for i in p.interiors if __import__('shapely').Polygon(i).area>.003]]
out={k:R(g.simplify(.012)) for k,g in O.items()}
json.dump(out,open(AKAR/'02_data_olah'/'batas_kabupaten.json','w')); print({k:(len(v),sum(map(len,v)),O[k].centroid.coords[0]) for k,v in out.items()})
