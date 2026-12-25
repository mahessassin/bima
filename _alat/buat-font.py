# Membuat font "Sangaji Kai": huruf Bima (Mbojo) yang ditaruh pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Aksara Bima belum ada di Unicode (usulan L2/23-070, Nasrullah 2023, menambah huruf Bima ke blok Bugis).
# Bima adalah kerabat dekat Lontara, jadi huruf yang sama memakai kode Bugis, dengan tiga pinjaman slot:
#   U+1A03 (ngka, tidak dipakai di Bima)  -> nta
#   U+1A0B (nra, tidak dipakai di Bima)   -> fa
#   U+1A1B (tanda e pepet)                -> tanda pemati vokal (menurut Jonker 1896 memang berasal dari tanda pepet Bugis)
# Bentuk huruf mengikuti kolom "Bima glyph" dalam tabel L2/23-070 (dibandingkan dengan naskah EAP988 Museum Samparaja),
# digambar ulang dengan goresan bulat. Nama font dari Bo' Sangaji Kai, catatan kerajaan Bima.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 46
H = 300              # tinggi badan huruf
SISI = 45

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'SangajiKai-Regular', 'Sangaji Kai', 'Sangaji Kai Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 950, 350
f.hhea_ascent, f.hhea_descent = 950, -350
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def lingkar(x, y, r):
    k = r * 0.5523
    return [(x, y + r), C(x + k, y + r, x + r, y + k, x + r, y), C(x + r, y - k, x + k, y - r, x, y - r),
            C(x - k, y - r, x - r, y - k, x - r, y), C(x - r, y + k, x - k, y + r, x, y + r)]


def gambar(g, jalur, tebal=TEBAL, titik_=()):
    lapis = fontforge.layer()
    for gores in jalur:
        c = fontforge.contour()
        c.moveTo(*gores[0])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: c.lineTo(*t)
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'round', 'round')
    for x, y, r in titik_:
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()


T = 30   # jari-jari titik
M_ = [(0, 70), (85, 230), (170, 120), (255, 230), (340, 70)]           # dua punuk (wa, a, ha)
CENTANG = [(150, 50), (330, H)]                                         # garis naik panjang (ga, ca, pa, mpa, la)
KONS = {
    # nama: (kode, jalur, titik)
    'ka':   (0x1A00, [[(0, 50), (110, 250)], [(110, 50), (220, 250)]], ()),
    'ga':   (0x1A01, [[(0, 95), (45, 140), (150, 50), (330, H)]], [(40, 30, T)]),
    'nga':  (0x1A02, [[(120, H), (105, 170), (0, 50)], [(105, 170), (230, 50)]], ()),
    'nta':  (0x1A03, [[(0, 50), (150, 250), (300, 50)], [(110, 50), (205, 177)]], ()),
    'pa':   (0x1A04, [[(0, 110), (70, 190), (150, 50), (330, H)]], ()),
    'ba':   (0x1A05, [[(210, 40), (40, 235), (105, 285), (128, 240), (200, 288)], [(118, 145), (20, 40)]], ()),
    'ma':   (0x1A06, [[(0, 250), (100, 85), C(115, 60, 155, 60, 170, 85), (270, 250)]], ()),
    'mpa':  (0x1A07, [[(0, 150), (70, 50), (150, 50), (330, H)], [(80, 215), (135, 160)]], ()),
    'ta':   (0x1A08, [[(0, 50), (150, 250), (300, 50)]], ()),
    'da':   (0x1A09, [[(0, 250), (110, 85), C(125, 60, 165, 60, 180, 85), (290, 250)]], [(145, 215, T)]),
    'na':   (0x1A0A, [[(0, 50), (150, 250), (300, 50)]], [(150, 95, T)]),
    'fa':   (0x1A0B, [[(0, 50), (70, 160), (140, 70), (210, 160), (255, 80), (275, 230), C(285, 300, 370, 300, 355, 235), C(345, 195, 290, 195, 260, 220)]], ()),
    'ca':   (0x1A0C, [[(0, 150), (55, 200), (115, 130), (150, 50), (330, H)], [(10, 75), (70, 120)]], ()),
    'ja':   (0x1A0D, [[(0, 60), (100, 230), C(140, 290, 235, 265, 225, 180), C(215, 110, 135, 115, 140, 170)]], ()),
    'nya':  (0x1A0E, [[(0, 160), (85, 250), (170, 160), (255, 250), (340, 160)], [(105, 185), (170, 85), (235, 185)]], ()),
    'nyca': (0x1A0F, [[(100, H), (95, 180), (0, 50)], [(95, 180), (205, 50), (320, 180), (430, 50)], [(320, 180), (330, H)]], ()),
    'ya':   (0x1A10, [[(0, 50), (210, 260)], [(0, 260), (210, 50)]], ()),
    'ra':   (0x1A11, [[(0, 70), (115, 180), (230, 70)], [(0, 170), (115, 280), (230, 170)]], ()),
    'la':   (0x1A12, [[(0, 110), (70, 190), (150, 50), (330, H)], [(10, 200), (75, 270), (155, 175)]], ()),
    'wa':   (0x1A13, [M_], ()),
    'sa':   (0x1A14, [[(0, 160), (110, 255), (220, 160), (110, 65), (0, 160)]], ()),
    'a':    (0x1A15, [M_], [(270, 30, T)]),
    'ha':   (0x1A16, [M_], [(85, 120, T), (255, 120, T)]),
}


def huruf(nama, kode, jalur, titik_):
    g = f.createChar(kode, nama)
    gambar(g, jalur, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = g.width / 2
    g.addAnchorPoint('atas', 'base', cx, max(y1, H) + 60)
    g.addAnchorPoint('bawah', 'base', cx, min(y0, 0) - 60)
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

for nama, (kode, jalur, titik_) in KONS.items():
    huruf(nama, kode, jalur, titik_)


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.8):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    return g

def berjarak(kode, nama, jalur, titik_=(), tebal=TEBAL, sisi=30):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + 2 * sisi)
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', g.width / 2, H + 60)
    g.addAnchorPoint('bawah', 'base', g.width / 2, -60)
    return g

tanda(0x1A17, 'vokal-i', 'atas', [], titik_=[(0, 0, T)])                    # i: titik di atas
tanda(0x1A18, 'vokal-u', 'bawah', [], titik_=[(0, 0, T)])                   # u: titik di bawah
berjarak(0x1A19, 'vokal-e', [[(0, 60), (90, 200)]])                          # e: garis miring di depan huruf
berjarak(0x1A1A, 'vokal-o', [[(0, 200), (90, 60)]])                          # o: garis miring di belakang huruf
tanda(0x1A1B, 'pemati', 'atas', [lingkar(0, 20, 34)], tebal=TEBAL * 0.6)    # pemati vokal: lingkaran kecil di atas
berjarak(0x1A1E, 'pallawa', [], titik_=[(0, 90, T + 4), (0, 210, T + 4)], sisi=50)   # pallawa: dua titik
g = berjarak(0x1A1F, 'akhir-bagian', [lingkar(0, 150, 42), lingkar(84, 234, 42), lingkar(168, 150, 42), lingkar(84, 66, 42)], tebal=TEBAL * 0.75, sisi=50)

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(200 + 110 * math.cos(t * 0.5236), 150 + 110 * math.sin(t * 0.5236), 15) for t in range(12)])
g.width = 400; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 200, H + 60); g.addAnchorPoint('bawah', 'base', 200, -60)

for kode, lebar in [(0x20, 280), (0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0)]:
    g = f.createChar(kode); g.width = lebar

# Perbesar semua huruf 1,4 kali agar sebanding dengan tinggi huruf Latin
f.selection.all(); f.transform(psMat.scale(1.4))
for kode in (0x20, 0xA0):
    f[kode].width = 280
f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'SangajiKai-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
