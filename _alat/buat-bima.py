# Bangun ~/alih-aksara-bima/index.html dari halaman Jawa (mengikuti buat-incung.py)
# Aksara Bima (Mbojo) ditulis dengan kode Unicode Bugis/Lontara dan ditampilkan dengan font Sangaji Kai
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def bima(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SUHAT, JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, NGIMBANG_A, AKHIR_A, TANYA_A, GAMBAR_A) = bima(
    'Aksara Mbojo', 'Aksara Bima', 'Terima kasih', 'Mbojo', 'Huruf', 'Tanda vokal', 'Sengau', 'Tanda pemati', 'Tanya jawab', 'Gambar')
C_SELAMAT, C_BIMA, C_MBOJO, C_DOMPU, C_MONTA, C_IA, C_SAPE, C_NGGAHI, C_PEMATI = bima('selamat', 'Bima', 'Mbojo', 'Dompu', 'Monta', 'ia', 'Sape', 'Nggahi', 'k')
KA = 'ᨀ'
LANG = 'bhp-Bugi'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Bima (aksara Mbojo) secara langsung, lengkap dengan tanda vokal, tanda pemati, huruf sengau mpa, nta, nca, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Bima · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Bima Online: Latin ke Aksara Bima (Mbojo) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Bima: Latin ⇄ aksara Mbojo')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/bima')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/bima'")
s = s.replace('aksara-jawa.png', 'aksara-bima.png')
rep('content="#efe5d6" media', 'content="#e6eef3" media')
rep('content="#1e1712" media', 'content="#0e161d" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Bima: tulisan {JUDUL} pada atap uma lengge"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/SangajiKai-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Bima (aksara Mbojo) dari Bima dan Dompu, Pulau Sumbawa, Nusa Tenggara Barat, dan sebaliknya. Aksara Bima belum ada di Unicode, jadi ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Sangaji Kai, turunan font Bima Baru karya Ridwan Maulana. Ada tanda vokal i, u, e, o, tanda pemati, huruf sengau mpa, nta, nca, huruf fa, pallawa, uraian tiap suku kata, editor gambar, serta kata-kata Bima. Tampilannya berwarna biru Teluk Bima, dengan uma lengge (lumbung padi Wawo) yang atapnya bertulis aksara Bima dan bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Bima';src:url('fonts/SangajiKai-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+25CC,U+1A00-1A1B,U+1A1E-1A1F,U+A9CF,U+FE00-FE01}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Bima'")
s = s.replace('"Aksara Jawa"', '"Aksara Bima"')

# Palet jingga kunyit dan krem bambu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e6eef3,#0e161d);--g1:light-dark(#9fbdd0,#2f5068);--g2:light-dark(#b7cddb,#263f52);--g3:light-dark(#cddde7,#1d3040);--g4:light-dark(#dfe9f0,#16232f);\n'
       ' --aksen:light-dark(#1f5f8b,#8fc3ea);\n'
       ' --lempeng-garis:light-dark(#3b2a17,#efdcbf);--lempeng-isi:light-dark(#e7cf96,#4a3a22);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f3f7fa,#17222c);--aksen-ink:light-dark(#ffffff,#08131c);\n'
       ' --kayu:light-dark(#9a7a45,#7f6533);--tali:light-dark(#6b4a26,#d9b483);\n'
       ' --bg:light-dark(#f6f9fb,#0b1117);--card:light-dark(#ffffff,#131b23);--ink:light-dark(#18242e,#e6eef4);\n'
       ' --soft:light-dark(#566876,#a3b3bf);--line:light-dark(#dfe7ed,#25313c);--hover:light-dark(#edf3f7,#1a2530);\n'
       ' --aks:light-dark(#18242e,#eef4f8);')
for a, b in [('#3a2717', '#18242e'), ('%233a2717', '%2318242e'), ('#8b5a2b', '#1f5f8b'), ('#e0b787', '#8fc3ea'),
             ('#6e4520', '#3b2a17'), ('#f8f1e6', '#f1f6f9')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "jerami: ['#efe0b8', '#d9bf86']")
rep("sogan: ['#5a3518', '#26140a']", "teluk: ['#2a73a6', '#0d2f4a']")
s = s.replace("['#1f5f8b', 'soga']", "['#1f5f8b', 'biru Teluk Bima']").replace("['#18242e', 'cokelat sogan']", "['#18242e', 'tinta gelap']")

# ---------------- Hero: uma lengge (lumbung padi Wawo) dengan atap bertulis aksara Bima ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 700px}\n'
    '.lempeng-svg text{font-family:\'Aksara Bima\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di pita atap, dari puncak ke bawah
BARIS = bima('Nggahi Mbojo', 'Maja Labo Dahu', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala', spasi=False)
PITA_Y = [262, 340, 418, 492]
ATAP = 'M262,86 C246,200 196,380 112,528 L412,528 C328,380 278,200 262,86 Z'
def lebar(y):            # setengah lebar atap pada ketinggian y (kira-kira)
    return 18 + (y - 86) / (528 - 86) * 132
pita = ''.join(
    f'<path d="M{262-lebar(y)+6:.0f},{y-14} L{262+lebar(y)-6:.0f},{y-14} M{262-lebar(y)+4:.0f},{y+16} L{262+lebar(y)-4:.0f},{y+16}" stroke="var(--lempeng-garis)" stroke-width="1.6" opacity=".5"/>'
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{(20, 21, 19, 16)[k]}">{BARIS[k]}</text>'
    for k, y in enumerate(PITA_Y))
jerami = ''.join(f'<path d="M{262 + d * .35:.0f},{110 + abs(d) * .2:.0f} L{262 + d:.0f},{522}" stroke="var(--kayu)" stroke-width="1.4" opacity=".35"/>' for d in range(-140, 141, 20))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{ATAP}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,600 C360,586 410,614 470,600 S560,588 600,598"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Uma lengge: lumbung padi beratap jerami tinggi dari Wawo, Bima. Pita atap bertulis aksara Bima:
           "Nggahi Mbojo" (bahasa Bima), "Maja Labo Dahu" (semboyan Bima), nama pembuat "Mahesa Muhammad Elba",
           dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <!-- Tiang dan alas batu -->
        <g stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round">
          <rect x="196" y="596" width="14" height="96" fill="var(--kayu)"/><rect x="314" y="596" width="14" height="96" fill="var(--kayu)"/>
          <rect x="236" y="596" width="12" height="96" fill="var(--kayu)"/><rect x="276" y="596" width="12" height="96" fill="var(--kayu)"/>
          <ellipse cx="203" cy="696" rx="20" ry="7" fill="var(--g2)"/><ellipse cx="321" cy="696" rx="20" ry="7" fill="var(--g2)"/>
          <ellipse cx="242" cy="696" rx="17" ry="6" fill="var(--g2)"/><ellipse cx="282" cy="696" rx="17" ry="6" fill="var(--g2)"/>
          <rect x="170" y="584" width="184" height="16" rx="3" fill="var(--kayu)"/>
          <!-- Dinding papan di bawah atap -->
          <rect x="182" y="528" width="160" height="56" fill="var(--lempeng-isi)"/>
          <path d="M222,528 L222,584 M262,528 L262,584 M302,528 L302,584" fill="none" stroke-width="1.6" opacity=".6"/>
        </g>
        <!-- Atap jerami -->
        <path d="{ATAP}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.8" stroke-linejoin="round"/>
        <g clip-path="url(#atap-klip)">{jerami}{pita}
          <rect x="100" y="80" width="324" height="460" fill="url(#kilau)" opacity=".9"/>
        </g>
        <path d="M112,528 C160,540 364,540 412,528" fill="none" stroke="var(--lempeng-garis)" stroke-width="2.4"/>
        <!-- Hiasan puncak -->
        <path d="M262,90 L244,52 M262,90 L280,52" fill="none" stroke="var(--tali)" stroke-width="5" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: uma lengge bergoyang dan atapnya berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik uma lengge: kilau menyapu atap")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 2.5).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Bima';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Bima</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Mbojo</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SUHAT}</span> Aksara Mbojo</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Bima</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Mbojo</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Mbojo dari Bima dan Dompu, Sumbawa bagian timur. Ketik dalam huruf Latin, aksara Bima langsung muncul, lengkap dengan tanda vokal dan tanda pemati. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Lontara, kerabatnya.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Bima").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Bima di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Dana Mbojo.
Maja Labo Dahu.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Bima yang disalin dari situs ini (atau teks aksara Lontara). Huruf tanpa tanda vokal dibaca a; ba, da, ga bisa juga berbunyi mba, nda, ngga, betulkan sendiri bila perlu.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Bima tidak memakai pasangan. Konsonan mati diberi <b>tanda pemati</b> <span class="aks">{C_PEMATI}</span>: <b>selamat</b> → <span class="aks">{C_SELAMAT}</span>. '
       f'<b>e</b> dan <b>é</b> sama-sama memakai tanda e, di depan huruf. '
       f'<b>mp nt nc</b> di depan vokal punya huruf sendiri: <b>Dompu</b> → <span class="aks">{C_DOMPU}</span>; <b>mb nd ngg</b> ditulis ba, da, ga: <b>Mbojo</b> → <span class="aks">{C_MBOJO}</span>. '
       f'Titik dan koma menjadi pallawa <span class="aks">᨞</span>, § menjadi tanda akhir bagian <span class="aks">᨟</span>. Beri petik untuk memisahkan, misalnya <b>tan\'ta</b>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Bima</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Bima di aplikasi lain?</b> Teks yang disalin memakai kode aksara Lontara. Di perangkat lain tampil sebagai aksara Lontara, atau sebagai aksara Bima bila font Sangaji Kai dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/SangajiKai-Regular.ttf" download>Unduh font Sangaji Kai</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Bima',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, GUGUS, A, VIRAMA, PALLAWA, BAGIAN, NAMA_VOKAL } = window.AksaraBima;")
s = s.replace("'aksj-'", "'aksbm-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Bima')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Bima';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Bima' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'bhp-Bugi' : 'bhp';\n    latin.lang = a === 'maju' ? 'bhp' : 'bhp-Bugi';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Bima', 'Dompu', 'Sape', 'Wawo', 'Donggo', 'Monta', 'Woha', 'Sila', 'Sanggar', 'Raba'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', mp: 'mpa', nt: 'nta', nc: 'nca' };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'f', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's', 'h'];
  const KET = { g: 'juga ngga', b: 'juga mba', d: 'juga nda' };
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a', KET[l] || '')).join('') + tile(A, 'a', 'huruf vokal');
  $('g-ngimbang').innerHTML = ['mp', 'nt', 'nc'].map(l => tile(KONS[l], NAMA_K[l], `${l} di depan vokal`, NAMA_K[l])).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'e', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda \S+ ?/, '').replace(/[()]/g, ''))).join('');
  $('g-akhir').innerHTML = tile(KONS.k + VIRAMA, 'k', 'tanda pemati') + tile(PALLAWA, '.', 'pallawa') + tile(BAGIAN, '§', 'akhir bagian');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Lontara. Pasang font Sangaji Kai agar tampil sebagai aksara Bima, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Bima (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Maja Labo Dahu', 'a': 'Semboyan Bima: malu dan takut, yaitu malu berbuat salah dan takut kepada Tuhan.',
     's': 'Semboyan Bima'},
    {'l': 'Nggahi Rawi Pahu', 'a': 'Semboyan Dompu: kata, perbuatan, dan wujud, artinya apa yang diucapkan harus dikerjakan sampai terwujud.',
     's': 'Semboyan Dompu'},
    {'l': 'Dana Mbojo', 'a': 'Tanah Bima. Orang Bima menyebut dirinya Dou Mbojo dan bahasanya Nggahi Mbojo.',
     's': 'Bahasa Bima'},
    {'l': 'Uma Lengge', 'a': 'Lumbung padi tradisional beratap jerami tinggi berbentuk kerucut, masih berdiri berkelompok di Wawo dan Maria.',
     's': 'Rumah adat'},
    {'l': 'Tembe Nggoli', 'a': 'Sarung tenun khas Bima, biasanya bermotif kotak-kotak, ditenun dari benang nggoli yang halus.',
     's': 'Tenun Bima'},
    {'l': 'Rimpu', 'a': 'Cara berbusana perempuan Bima dengan dua lembar sarung tenun yang menutup kepala dan badan.',
     's': 'Busana adat'},
]
for k in SEMBOYAN_DATA:
    k['x'] = bima(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="bhp">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Dana Mbojo</p>
    <h2>Kata-kata Bima</h2>
    <p class="isi">Semboyan, bahasa, rumah adat, tenun, dan busana Bima dan Dompu, ditulis dalam aksara Bima. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Bima */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Bima: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraBima;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda aksara Bima</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf dari font Bima Baru karya Ridwan Maulana (Writing Tradition Project). Kodenya kode Unicode Bugis (Lontara), karena aksara Bima belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>19 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf sengau <span class="aks" aria-hidden="true">{NGIMBANG_A}</span><small>mp, nt, nc di depan vokal ditulis dengan satu huruf</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>i di atas, u di bawah, e di depan, o di belakang</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda pemati dan tanda baca <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>pemati vokal, pallawa, dan tanda akhir bagian</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: F. M. Nasrullah, <a href="https://www.unicode.org/L2/L2023/23070-bima-script.pdf">Proposal to encode Bima characters</a> (L2/23-070, 2023); '
               'A. Pandey, <a href="https://www.unicode.org/L2/L2016/16119-bima.pdf">Representing Bima in Unicode</a> (L2/16-119, 2016); '
               'J. C. G. Jonker, <i>Bimaneesche spraakkunst</i> (1896).')
FAQ = [
    ('Apa itu aksara Bima?',
     'Aksara Bima atau aksara Mbojo adalah aksara untuk menulis bahasa Bima (nggahi Mbojo), bahasa orang Bima dan Dompu di Pulau Sumbawa bagian timur, Nusa Tenggara Barat. Aksara ini berkerabat dekat dengan aksara Lontara dari Sulawesi Selatan dan termasuk keluarga aksara Brahmi. Sampai abad ke-20 aksara Bima dipakai di lingkungan Kesultanan Bima untuk silsilah, catatan harian kerajaan, dan kitab agama; sebagian naskahnya kini disimpan di Museum Samparaja, Bima. Sekarang aksara Bima diajarkan sebagai muatan lokal dan muncul di papan nama jalan.',
     'Aksara Bima atau <b>aksara Mbojo</b> adalah aksara untuk menulis bahasa Bima (<i>nggahi Mbojo</i>), bahasa orang Bima dan Dompu di Pulau Sumbawa bagian timur, Nusa Tenggara Barat. Aksara ini berkerabat dekat dengan aksara <a href="../lontara/">Lontara</a> dari Sulawesi Selatan dan termasuk keluarga aksara Brahmi. Sampai abad ke-20 aksara Bima dipakai di lingkungan Kesultanan Bima untuk silsilah, catatan harian kerajaan, dan kitab agama; sebagian naskahnya kini disimpan di Museum Samparaja, Bima. Sekarang aksara Bima diajarkan sebagai muatan lokal dan muncul di papan nama jalan.'),
    ('Kenapa aksara Bima belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Huruf khusus Bima sudah diusulkan untuk ditambahkan ke blok Bugis (Pandey 2016, L2/16-119; Nasrullah 2023, L2/23-070), tetapi sampai sekarang belum disetujui. Karena itu situs ini menulis aksara Bima dengan kode Unicode Bugis (Lontara), kerabatnya. Tiga kode Bugis yang tidak dipakai bahasa Bima dipinjam: kode ngka untuk nta, kode nra untuk fa, dan kode tanda pepet untuk tanda pemati; menurut Jonker (1896), tanda pemati Bima memang berasal dari tanda pepet Bugis. Font Sangaji Kai buatan situs ini menampilkan semua kode itu dengan bentuk huruf Bima. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.',
     'Unicode adalah standar huruf komputer. Huruf khusus Bima sudah diusulkan untuk ditambahkan ke blok Bugis (Pandey 2016, L2/16-119; Nasrullah 2023, L2/23-070), tetapi sampai sekarang belum disetujui. Karena itu situs ini menulis aksara Bima dengan <b>kode Unicode Bugis (Lontara)</b>, kerabatnya. Tiga kode Bugis yang tidak dipakai bahasa Bima dipinjam: kode <i>ngka</i> untuk <b>nta</b>, kode <i>nra</i> untuk <b>fa</b>, dan kode tanda pepet untuk <b>tanda pemati</b>; menurut Jonker (1896), tanda pemati Bima memang berasal dari tanda pepet Bugis. Font <b>Sangaji Kai</b> buatan situs ini menampilkan semua kode itu dengan bentuk huruf Bima. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara. Untuk dibagikan dengan bentuk Bima, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/SangajiKai-Regular.ttf" download>unduh font Sangaji Kai</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Bima?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Bima langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya mpu pada Dompu = huruf mpa + tanda u. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Bima langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>mpu</i> pada <i>Dompu</i> {A_(C_DOMPU)} = huruf mpa + tanda u. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana tanda vokal, tanda pemati, dan huruf sengau ditulis?',
     'Setiap huruf Bima berbunyi a. Tanda i berupa titik di atas huruf, tanda u titik di bawah, tanda e garis miring di depan huruf, dan tanda o garis miring di belakang huruf; bahasa Bima tidak punya e pepet, jadi e dan é sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia. Konsonan mati diberi tanda pemati berupa lingkaran kecil di atas huruf, misalnya selamat. Bunyi mp, nt, dan nc di depan vokal punya huruf sendiri, misalnya Dompu dan Monta, sedangkan mb, nd, dan ngg ditulis dengan huruf ba, da, dan ga, misalnya Mbojo dan Nggahi.',
     f'Setiap huruf Bima berbunyi a. Tanda <b>i</b> berupa titik di atas huruf, tanda <b>u</b> titik di bawah, tanda <b>e</b> garis miring di depan huruf, dan tanda <b>o</b> garis miring di belakang huruf; bahasa Bima tidak punya e pepet, jadi e dan é sama. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}. Konsonan mati diberi <b>tanda pemati</b> berupa lingkaran kecil di atas huruf: <i>selamat</i> {A_(C_SELAMAT)}. Bunyi <b>mp, nt, nc</b> di depan vokal punya huruf sendiri: <i>Dompu</i> {A_(C_DOMPU)}, <i>Monta</i> {A_(C_MONTA)}, sedangkan <b>mb, nd, ngg</b> ditulis dengan huruf ba, da, ga: <i>Mbojo</i> {A_(C_MBOJO)}, <i>Nggahi</i> {A_(C_NGGAHI)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Sangaji Kai adalah turunan font Bima Baru karya Ridwan Maulana (Writing Tradition Project), dipindah ke kode Unicode Bugis (Lontara) dan diberi jangkar tanda vokal oleh Mahesa Muhammad Elba. Bentuk huruf Bima beragam antarnaskah, misalnya tanda pemati bisa berupa lingkaran atau tanda kait, di atas atau di bawah huruf, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari Bo Sangaji Kai, catatan Kerajaan Bima. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Sangaji Kai</b> adalah turunan font <b>Bima Baru</b> karya Ridwan Maulana (<a href="https://bit.ly/Font_MenulisTradisi" rel="noopener">Writing Tradition Project</a>), dipindah ke kode Unicode Bugis (Lontara) dan diberi jangkar tanda vokal oleh Mahesa Muhammad Elba. Bentuk huruf Bima beragam antarnaskah, misalnya tanda pemati bisa berupa lingkaran atau tanda kait, di atas atau di bawah huruf, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari <i>Bo\' Sangaji Kai</i>, catatan Kerajaan Bima. Font ini berlisensi SIL Open Font License 1.1.'),
    ('Apakah aksara Bima punya angka dan tanda baca?',
     'Angka khusus Bima tidak dikenal, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan pallawa (dua titik), dan § menjadi tanda akhir bagian berbentuk bunga. Naskah Bima juga memakai tanda ulang dan tanda rangkap; keduanya belum disediakan di alat ini.',
     f'Angka khusus Bima tidak dikenal, jadi angka di alat ini tetap 0–9. Titik, koma, dan tanda baca sejenis ditulis dengan <b>pallawa</b> {A_("᨞")}, dan § menjadi <b>tanda akhir bagian</b> berbentuk bunga {A_("᨟")}. Naskah Bima juga memakai tanda ulang dan tanda rangkap; keduanya belum disediakan di alat ini.'),
    ('Apakah alih aksara Bima ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Bima ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, dan Incung, serta font Sunda Pasangan, Tambo Alam, dan Yupa.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, dan <a href="../incung/">Incung</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Bima</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/bima/'; node['image'] = 'https://aksara.terus.in/bima/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/bima/#aplikasi'; node['name'] = 'Alih Aksara Bima'
        node['url'] = 'https://aksara.terus.in/bima/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/bima/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Bima (Mbojo)', 'Alih aksara aksara Bima ke Latin', 'Tanda vokal dan tanda pemati',
                               'Huruf sengau mpa, nta, nca dan huruf fa', 'Uraian tiap suku kata', 'Editor gambar aksara Bima', 'Kata-kata Bima', 'Font Sangaji Kai']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/bima/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Bima di halaman ini ditampilkan dengan font <a href="fonts/SangajiKai-Regular.ttf" download>Sangaji Kai</a> (turunan font Bima Baru karya Ridwan Maulana, SIL Open Font License 1.1) dengan kode Unicode Bugis (Lontara).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../lontara/">Lontara</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Sangaji Kai, turunan font Bima Baru © 2023 Ridwan Maulana (Writing Tradition Project), modifikasi © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Bima%2C%20aksara%20Mbojo')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fbima%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBima')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Lontara atau kotak-kotak. Agar tetap berbentuk aksara Bima,')
rep('Agar tetap berbentuk aksara Bima, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Bima, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBima.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Mbojo', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Dana Mbojo',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Maja Labo\\nDahu', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᨀᨁᨂᨃᨄᨅᨆᨇᨈᨉᨊᨋᨌᨍᨎᨏᨐᨑᨒᨓᨔᨕᨖ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Bima di aksara.terus.in/bima';")
rep("document.fonts.load('400 100px \"Aksara Bima\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Bima\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Bima\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Bima\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Bima').replace('alih aksara Jawa ini', 'alih aksara Bima ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/bima')
s = s.replace('aksara Jawa', 'aksara Bima').replace('Aksara Jawa', 'Aksara Bima')
s = s.replace('aksara <a href="../jawa/">Bima</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: konsonan bertanda pemati menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\u1A1B/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'bima', '#18242e')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran aksara Bima</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
