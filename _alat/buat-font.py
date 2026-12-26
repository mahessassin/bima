# Membuat font "Sangaji Kai": huruf Bima (Mbojo) pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Sangaji Kai adalah Versi Modifikasi (SIL Open Font License 1.1) dari font Bima Baru karya Ridwan Maulana
# (Writing Tradition Project, bit.ly/Font_MenulisTradisi); berkas aslinya ada di _alat/sumber/.
# Font asli menaruh aksara di slot huruf Latin (k = ka, i = tanda i, ...). Di sini glifnya dipindah ke kode Unicode,
# slot Latin dibuang, dan ditambah jangkar GPOS agar tanda vokal atas/bawah tepat di tengah huruf.
# Aksara Bima belum ada di Unicode (usulan L2/23-070, Nasrullah 2023, menambah huruf Bima ke blok Bugis), maka:
#   - huruf yang sama dengan Bugis memakai kode Bugis-nya; nama bunyi mengikuti label font asli;
#   - tiga kode Bugis yang tidak dipakai Bima dipinjam: NGKA (U+1A03) = nta, NRA (U+1A0B) = fa,
#     tanda pepet (U+1A1B) = tanda pemati (menurut Jonker 1896 memang berasal dari tanda pepet Bugis);
#   - mpa, nca memakai MPA (U+1A07) dan NYCA (U+1A0F);
#   - pallawa (U+1A1E) = koma font asli (dua titik), titik tiga = pallawa+FE00;
#   - tanda ulang memakai U+A9CF (pangrangkep, dipakai bersama aksara Bugis dan Jawa);
#   - huruf khusus dan ragam font asli memakai huruf dasar + pemilih variasi (cmap format 14):
#       ba+FE00 = 'ba (ɓ)   da+FE00 = 'da (ɗ)   ba+FE01 = ragam ba/mba (B)
#       ka+FE00 (K)   la+FE00 (L)   fa+FE00 (F)   pemati+FE00 = pemati di bawah (z)
#       akhir bagian+FE00 (\)   pangrangkep+FE00 (X)
#   - tanda dobel (q, v) tidak punya padanan Bugis, jadi tidak dimasukkan.
# Nama font dari Bo' Sangaji Kai, catatan kerajaan Bima ("Bima Baru" sendiri tidak dipakai).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
f = fontforge.open(os.path.join(AKAR, '_alat', 'sumber', 'bimabaru-Regular.ttf'))
f.em = 1000               # skala ulang dari 2048
f.is_quadratic = False    # kerja dengan kurva kubik; diubah lagi saat dibuat TTF
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)), ('java', ('dflt',)))
JARAK = 55                # jarak jangkar dari tepi huruf
ATAS_MIN, KAKI = 500, 135 # puncak badan huruf dan garis kaki huruf font asli (huruf berdiri di atas garis dasar)

# Slot Latin font asli (lihat bagan "Huruf – Aksara – Keyboard") → kode Unicode Bugis
HURUF = {'k': 0x1A00, 'g': 0x1A01, 'N': 0x1A02, 'T': 0x1A03, 'p': 0x1A04, 'b': 0x1A05, 'm': 0x1A06, 'P': 0x1A07,
         't': 0x1A08, 'd': 0x1A09, 'n': 0x1A0A, 'f': 0x1A0B, 'c': 0x1A0C, 'j': 0x1A0D, 'Y': 0x1A0E, 'C': 0x1A0F,
         'y': 0x1A10, 'r': 0x1A11, 'l': 0x1A12, 'w': 0x1A13, 's': 0x1A14, 'a': 0x1A15, 'h': 0x1A16}
# Huruf khusus dan ragam: slot Latin → (kode dasar, pemilih variasi, nama glif)
VARIASI = {'V': (0x1A05, 0xFE00, 'bima-bba'), 'D': (0x1A09, 0xFE00, 'bima-dda'), 'B': (0x1A05, 0xFE01, 'bima-ba-alt'),
           'K': (0x1A00, 0xFE00, 'bima-ka-alt'), 'L': (0x1A12, 0xFE00, 'bima-la-alt'), 'F': (0x1A0B, 0xFE00, 'bima-fa-alt')}
TANDA = {'i': (0x1A17, 'atas'), 'u': (0x1A18, 'bawah'), 'x': (0x1A1B, 'atas')}   # tanda i, u, pemati
TANDA_VAR = {'z': (0x1A1B, 0xFE00, 'bima-pemati-bawah', 'bawah')}
BERJARAK = {'e': 0x1A19, 'o': 0x1A1A, ',': 0x1A1E, '@': 0x1A1F, 'Z': 0xA9CF}  # tanda e (depan), o (belakang), tanda baca
BERJARAK_VAR = {'.': (0x1A1E, 0xFE00, 'bima-titik'), '\\': (0x1A1F, 0xFE00, 'bima-akhir-alt'),
                'X': (0xA9CF, 0xFE00, 'bima-ulang-alt')}


def salin(dari, ke, nama=None):
    f.selection.select(('unicode',), ord(dari)); f.copy()
    g = f.createChar(ke) if nama is None else f.createChar(-1, nama)
    f.selection.select(g.glyphname); f.paste()
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')


def jangkar_dasar(g):
    x0, y0, x1, y1 = g.boundingBox()
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', (x0 + x1) / 2, max(y1, ATAS_MIN) + JARAK)
    g.addAnchorPoint('bawah', 'base', (x0 + x1) / 2, min(y0, KAKI) - JARAK)


def jadi_tanda(g, jangkar):
    x0, y0, x1, y1 = g.boundingBox()
    # Font asli menggeser tanda ke kiri (ke atas huruf sebelumnya). Di sini tanda dipusatkan di x = 0;
    # tanda atas bertumpu pada jangkar, tanda bawah menggantung dari jangkar.
    g.transform(psMat.translate(-(x0 + x1) / 2, -y0 if jangkar == 'atas' else -y1))
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)


VAR_NAMA = []
for ch, kode in HURUF.items():
    jangkar_dasar(salin(ch, kode))
for ch, kode in BERJARAK.items():
    jangkar_dasar(salin(ch, kode))
for ch, (kode, vs, nama) in list(VARIASI.items()) + list(BERJARAK_VAR.items()):
    g = salin(ch, None, nama)
    g.altuni = ((kode, vs, 0),)
    jangkar_dasar(g); VAR_NAMA.append(nama)
for ch, (kode, jangkar) in TANDA.items():
    jadi_tanda(salin(ch, kode), jangkar)
for ch, (kode, vs, nama, jangkar) in TANDA_VAR.items():
    g = salin(ch, None, nama)
    g.altuni = ((kode, vs, 0),)
    jadi_tanda(g, jangkar); VAR_NAMA.append(nama)


def lingkar(pen, x, y, r):
    k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()


# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC'); pen = g.glyphPen()
for t in range(12): lingkar(pen, 210 + 150 * math.cos(t * 0.5236), 320 + 150 * math.sin(t * 0.5236), 17)
pen = None; g.width = 420; jangkar_dasar(g)

# Buang slot Latin dan fitur font asli (pecahan, ligatur Latin)
for l in list(f.gsub_lookups):
    f.removeLookup(l)
SIMPAN = (set(HURUF.values()) | set(BERJARAK.values()) | {k for k, _ in TANDA.values()}
          | {0x25CC, 0x20, 0xA0, 0x200B, 0x200C, 0x200D, 0xFE00, 0xFE01})
for g in list(f.glyphs()):
    if g.glyphname == '.notdef' or g.glyphname in VAR_NAMA: continue
    if g.unicode not in SIMPAN: f.removeGlyph(g)
ADA = {g.unicode for g in f.glyphs()}
for kode, lebar in [(0xA0, 300), (0x200B, 0), (0x200C, 0), (0x200D, 0), (0xFE00, 0), (0xFE01, 0)]:
    if kode not in ADA:
        f.createChar(kode).width = lebar
for g in f.glyphs():
    if g.unicode in (0x20, 0xA0): g.width = 300
for g in f.glyphs():
    if 0x1A00 <= g.unicode <= 0x1A1F: g.glyphname = 'bugi%04X' % g.unicode
NAMA_LAIN = {0x20: 'space', 0xA0: 'uni00A0', 0x200B: 'uni200B', 0x200C: 'uni200C', 0x200D: 'uni200D',
             0xFE00: 'uniFE00', 0xFE01: 'uniFE01', 0xA9CF: 'uniA9CF'}
for g in f.glyphs():
    if g.unicode in NAMA_LAIN: g.glyphname = NAMA_LAIN[g.unicode]

f.fontname, f.familyname, f.fullname = 'SangajiKai-Regular', 'Sangaji Kai', 'Sangaji Kai Regular'
f.version = '1.0'
f.copyright = ('Copyright (c) 2023, Ridwan Maulana (bit.ly/Font_MenulisTradisi), font Bima Baru. '
               'Copyright (c) 2026, Mahesa Muhammad Elba (aksara.terus.in/bima): Sangaji Kai, a modified version moved to the Unicode Buginese block.')
nama = [x for x in f.sfnt_names if x[1] == 'Trademark']
f.sfnt_names = tuple(nama) + (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Sangaji Kai'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Sangaji Kai Regular'), ('English (US)', 'PostScriptName', 'SangajiKai-Regular'),
    ('English (US)', 'Version', 'Version 1.0'),
    ('English (US)', 'Designer', 'Ridwan Maulana (original glyphs); Mahesa Muhammad Elba (Unicode Buginese encoding, variation sequences, mark positioning)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/bima/'),
    ('English (US)', 'License', 'This Font Software is licensed under the SIL Open Font License, Version 1.1.'),
    ('English (US)', 'License URL', 'https://openfontlicense.org'),
)
f.selection.all(); f.round()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'SangajiKai-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
