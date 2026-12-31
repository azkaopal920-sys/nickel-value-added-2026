"""gaya.py | Alat gambar yang dipakai semua grafik di kajian ini.

Cara kerjanya:
1. Setiap grafik digambar di atas satu Kanvas. Ukurannya dalam piksel, titik (0,0) ada di kiri atas.
2. Kanvas punya alat dasar: kotak, garis, jalur, titik, panah, teks, dan legenda.
3. simpan() menulis SVG (bisa diperbesar tanpa pecah) dan PNG (4 kali ukuran asli, latar transparan).

Huruf diubah menjadi bentuk (path) memakai font Inter di folder font/, jadi tampilannya sama
di semua komputer dan di Canva. Butuh: pandas, fonttools, resvg-py (lihat requirements.txt).
"""
import csv, math, os, re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from kamus import KE_INGGRIS

KODE = Path(__file__).resolve().parent
KELUAR = KODE.parent
INGGRIS = os.environ.get("BAHASA", "id") == "en"

# ---------------------------------------------------------------- warna
TUA, UTAMA, SEDANG, MUDA, PUCAT = "#1F5F49", "#2F8062", "#63A888", "#A8D3BE", "#DCEDE4"   # hijau, tua ke muda
EMAS, EMAS_TUA, BATA = "#C08A2C", "#8C5F12", "#A4523C"                                    # belanja warga, dan peringatan
ABU, ABU_TUA, TEKS, LATAR = "#A3A9A6", "#626B67", "#1C2622", "#FAFBF8"                     # pembanding dan tulisan
SUMBU, GRID = "#6B7471", "#DFE9E3"
GELAP = "#14261E"

# ---------------------------------------------------------------- angka dan bahasa
def angka(v, desimal=1, tanda=False):
    """1234.5 menjadi 1.234,5 (atau 1,234.5 untuk versi Inggris). Tepat setengah dibulatkan ke atas."""
    v = float(v)
    v = math.copysign(abs(v) + 1e-9, v)
    s = f"{abs(v):,.{desimal}f}"
    if not INGGRIS:
        s = s.replace(",", "_").replace(".", ",").replace("_", ".")
    nol = float(f"{abs(v):.{desimal}f}") == 0
    return ("−" if v < 0 and not nol else "+" if tanda and v > 0 else "") + s

def alih(teks):
    """Kembalikan teks apa adanya, atau terjemahannya kalau BAHASA=en."""
    teks = str(teks)
    return KE_INGGRIS.get(teks, teks) if INGGRIS else teks

# ---------------------------------------------------------------- huruf menjadi path
class _Huruf:
    def __init__(s, berkas):
        s.f = TTFont(KODE / "font" / berkas); s.peta = s.f.getBestCmap(); s.bentuk = s.f.getGlyphSet()
        s.em = s.f["head"].unitsPerEm; h = s.f["hhea"]; s.tengah = (h.ascent + h.descent) / 2 / s.em
    def nama(s, c):
        if ord(c) not in s.peta: raise SystemExit(f"Huruf {c!r} tidak ada di font Inter")
        return s.peta[ord(c)]
    def lebar(s, teks, ukuran): return sum(s.bentuk[s.nama(c)].width for c in teks) * ukuran / s.em
    def path(s, teks, x, y, ukuran):
        k = ukuran / s.em; pena = SVGPathPen(s.bentuk, lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        for c in teks:
            g = s.bentuk[s.nama(c)]; g.draw(TransformPen(pena, (k, 0, 0, -k, x, y))); x += g.width * k
        return pena.getCommands()

BIASA, TEBAL = _Huruf("Inter-Regular.ttf"), _Huruf("Inter-Bold.ttf")
def lebar_teks(teks, ukuran, tebal=False):
    h = TEBAL if tebal else BIASA
    return max(h.lebar(b, ukuran) for b in alih(teks).split("\n"))

# ---------------------------------------------------------------- kanvas
class Kanvas:
    def __init__(s, lebar, tinggi, keterangan, atas=0):
        """atas = ruang untuk legenda. Semua koordinat y dihitung dari bawah ruang itu."""
        s.w, s.h, s.atas, s.ket, s.isi = lebar, tinggi, atas, keterangan, []
    def tambah(s, svg): s.isi.append(svg)
    def kotak(s, x, y, w, h, warna, sudut=0, garis=None, tebal=0, putus=None):
        s.tambah(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{sudut}" fill="{warna}"'
                 + (f' stroke="{garis}" stroke-width="{tebal}"' if garis else "") + (f' stroke-dasharray="{putus}"' if putus else "") + "/>")
    def garis(s, x1, y1, x2, y2, warna=SUMBU, tebal=1.4, putus=None):
        s.tambah(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{warna}" stroke-width="{tebal}" stroke-linecap="round"'
                 + (f' stroke-dasharray="{putus}"' if putus else "") + "/>")
    def jalur(s, titik, warna="none", tebal=2.8, isi="none", tutup=False):
        d = "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in titik) + (" Z" if tutup else "")
        s.tambah(f'<path d="{d}" fill="{isi}" stroke="{warna}" stroke-width="{tebal}" stroke-linejoin="round" stroke-linecap="round"/>')
    def titik(s, x, y, r, warna, garis=None, tebal=0):
        s.tambah(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{warna}"' + (f' stroke="{garis}" stroke-width="{tebal}"' if garis else "") + "/>")
    def panah(s, x1, y, x2, warna, tebal=3, k=8):
        s.garis(x1, y, x2 - k * .8, y, warna, tebal)
        s.jalur([(x2, y), (x2 - k * 1.35, y - k * .65), (x2 - k * 1.35, y + k * .65)], isi=warna, tebal=0, tutup=True)
    def teks(s, x, y, tulisan, rata="kiri", ukuran=14.5, warna=TEKS, tebal=False, spasi=1.3):
        """y adalah tengah teks. Pakai \\n untuk pindah baris. rata: kiri, tengah, kanan."""
        h = TEBAL if tebal else BIASA; baris = alih(tulisan).split("\n"); jarak = ukuran * spasi
        for i, b in enumerate(baris):
            yb = y + (i - (len(baris) - 1) / 2) * jarak + h.tengah * ukuran; w = h.lebar(b, ukuran)
            xb = {"kiri": x, "tengah": x - w / 2, "kanan": x - w}[rata]
            s.tambah(f'<path d="{h.path(b, xb, yb, ukuran)}" fill="{warna}"/>')
    def legenda(s, *isi, garis=False, ukuran=14.5, jarak=20, x=0):
        """isi: pasangan (warna, nama). Selalu satu baris, rata kiri, di ruang paling atas."""
        y = -s.atas + 10; t = 22 if garis else 14
        for warna, nama in isi:
            s.kotak(x, y - (2 if garis else 7), t, 4 if garis else 14, warna)
            s.teks(x + t + 7, y, nama, ukuran=ukuran); x += t + 7 + lebar_teks(nama, ukuran) + jarak
        if x - jarak > s.w + 1: print(f"  PERIKSA: legenda lebih lebar dari grafik ({x - jarak:.0f} > {s.w})")
    def simpan(s, nama, tepi=8):
        W, H = s.w + 2 * tepi, s.h + s.atas + 2 * tepi
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}"><title>{s.ket}</title>'
               f'<g transform="translate({tepi} {tepi + s.atas})">' + "".join(s.isi) + "</g></svg>")
        a = "_EN" if INGGRIS else ""
        for f in ("SVG", "PNG"): (KELUAR / (f + a)).mkdir(parents=True, exist_ok=True)
        (KELUAR / ("SVG" + a) / f"{nama}.svg").write_text(svg, encoding="utf-8")
        try:
            import resvg_py
            (KELUAR / ("PNG" + a) / f"{nama}.png").write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=svg, zoom=4)))
            print("Tersimpan:", nama)
        except ImportError:
            print("Tersimpan:", nama, "(SVG saja, untuk PNG jalankan: pip install resvg-py)")

def simpan_data(nama, kolom, baris):
    """Angka yang dipakai grafik, belum dibulatkan, supaya bisa dicek siapa pun."""
    if INGGRIS: return
    (KELUAR / "data_per_gambar").mkdir(exist_ok=True)
    with open(KELUAR / "data_per_gambar" / f"{nama}.csv", "w", newline="", encoding="utf-8-sig") as f:
        t = csv.writer(f); t.writerow(kolom)
        t.writerows([round(float(v), 4) if isinstance(v, float) else v for v in b] for b in baris)

# ---------------------------------------------------------------- bentuk grafik yang dipakai berulang
def batang_mendatar(k, nama, seri, kiri=158, tulis=angka, terbesar=None, ukuran=15, isi=.64):
    """seri: daftar (nilai, warna). warna boleh satu, atau satu per batang. Semua batang mulai dari nol."""
    st = k.h / len(nama); bt = st * isi / len(seri); terbesar = terbesar or max(max(v) for v, _ in seri)
    ruang = max(lebar_teks(tulis(v), ukuran, True) for s, _ in seri for v in s) + 12
    for i, x in enumerate(nama):
        atas = i * st + st * (1 - isi) / 2
        k.teks(kiri - 11, i * st + st / 2, x, "kanan", ukuran)
        for j, (nilai, warna) in enumerate(seri):
            p = max(2, (k.w - kiri - ruang) * nilai[i] / terbesar)
            k.kotak(kiri, atas + j * bt, p, bt, warna[i] if isinstance(warna, list) else warna)
            k.teks(kiri + p + 8, atas + (j + .5) * bt, tulis(nilai[i]), "kiri", min(ukuran, bt + 1), tebal=True)
    k.garis(kiri, 0, kiri, k.h)

def batang_tegak(k, nama, seri, tulis=angka, ukuran=14.5, isi=.76, bawah=28):
    """Batang tegak berkelompok, angka di atas batang."""
    st = k.w / len(nama); bt = st * isi / len(seri); terbesar = max(max(v) for v, _ in seri); dasar = k.h - bawah
    for i, x in enumerate(nama):
        for j, (nilai, warna) in enumerate(seri):
            t = nilai[i] / terbesar * (dasar - 22); X = i * st + st * (1 - isi) / 2 + j * bt
            k.kotak(X, dasar - t, bt - (1.5 if len(seri) > 1 else 0), t, warna[i] if isinstance(warna, list) else warna)
            k.teks(X + bt / 2, dasar - t - 12, tulis(nilai[i]), "tengah", ukuran, tebal=True)
        k.teks((i + .5) * st, dasar + bawah / 2 + 2, x, "tengah", 14.5)
    k.garis(0, dasar, k.w, dasar)

def garis_tren(k, seri, warna, sumbu, tulis=lambda v: angka(v, 0), tebal=(), jarak=15.5):
    """seri: {nama: {tahun: nilai}}. Tahun tepat di bawah titiknya, angka akhir di ujung setiap garis."""
    th = list(next(iter(seri.values()))); bawah, atas = sumbu[0], sumbu[-1]
    kiri, kanan = 40, k.w - 9 - max(lebar_teks(tulis(v[th[-1]]), 15.5, True) for v in seri.values())
    X = lambda t: kiri + (t - th[0]) / (th[-1] - th[0]) * (kanan - kiri)
    Y = lambda v: k.h - 30 - (v - bawah) / (atas - bawah) * (k.h - 42)
    for v in sumbu:
        k.garis(kiri, Y(v), kanan, Y(v), SUMBU if v == bawah else GRID, 1.4 if v == bawah else 1.2); k.teks(30, Y(v), v, "kanan", 14, ABU_TUA)
    for t in th: k.garis(X(t), Y(bawah), X(t), Y(bawah) + 5, SUMBU, 1.2); k.teks(X(t), k.h - 11, t, "tengah")
    for x, v in seri.items(): k.jalur([(X(t), Y(v[t])) for t in th], warna[x], 4 if x in tebal else 2.8)
    # Angka akhir yang terlalu rapat digeser sedikit supaya tidak bertumpuk
    y = {x: Y(v[th[-1]]) for x, v in seri.items()}; urut = sorted(y, key=y.get)
    for _ in range(120):
        for a, b in zip(urut, urut[1:]):
            kurang = jarak - (y[b] - y[a])
            if kurang > 0: y[a] -= kurang / 2; y[b] += kurang / 2
        y[urut[-1]] = min(y[urut[-1]], Y(bawah) - 7)
    for x in urut: k.teks(kanan + 9, y[x], tulis(seri[x][th[-1]]), "kiri", 15.5, "#8B938F" if warna[x] == "#B4BAB7" else warna[x], True)

def donat(k, cx, cy, R, bagian, tulis=lambda v: angka(v, 0) + "%", ukuran=17):
    """bagian: daftar (nilai, warna). Irisan pertama adalah sorotan, jadi sedikit lebih besar dan diberi bayangan."""
    lubang = R * .33; total = sum(v for v, _ in bagian); a = -math.pi / 2; irisan = []
    P = lambda r, s: f"{cx + r * math.cos(s):.2f} {cy + r * math.sin(s):.2f}"
    for i, (v, w) in enumerate(bagian):
        z = a + 2 * math.pi * v / total; r = R * 1.13 if i == 0 else R; g = int(z - a > math.pi)
        irisan.append((f"M{P(r, a)}A{r:.2f} {r:.2f} 0 {g} 1 {P(r, z)}L{P(lubang, z)}A{lubang:.2f} {lubang:.2f} 0 {g} 0 {P(lubang, a)}Z", w, (a + z) / 2, v, r)); a = z
    for d, w, *_ in irisan[1:]: k.tambah(f'<path d="{d}" fill="{w}" stroke="{LATAR}" stroke-width="1"/>')
    d, w = irisan[0][:2]
    for t in range(14, 0, -1): k.tambah(f'<path d="{d}" transform="translate(1.5 2.5)" fill="none" stroke="{GELAP}" stroke-opacity="0.02" stroke-width="{t}" stroke-linejoin="round"/>')
    k.titik(cx, cy, round(lubang - .5, 2), LATAR); k.tambah(f'<path d="{d}" fill="{w}"/>')
    for d, w, s, v, r in irisan:
        if v / total < .06: k.teks(cx + (r + 15) * math.cos(s) + 10, cy + (r + 13) * math.sin(s), tulis(v), "tengah", ukuran, EMAS_TUA, True)
        else:
            u = (lubang + r) / 2 + (r * .04 if v / total < .2 else 0)
            k.teks(cx + u * math.cos(s), cy + u * math.sin(s), tulis(v), "tengah", ukuran, "#FFFFFF" if w in (TUA, UTAMA) else GELAP, True)
