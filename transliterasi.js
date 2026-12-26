/*!
 * Alih aksara Bima: mesin alih aksara Latin ⇄ aksara Bima (Mbojo)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/bima
 */
// Aksara Bima belum ada di Unicode (usulan L2/23-070, Nasrullah 2023, untuk ditambahkan ke blok Bugis).
// Situs ini menulisnya dengan kode Unicode Bugis/Lontara (U+1A00–U+1A1F), aksara kerabatnya; font Sangaji Kai
// menampilkan kode itu dengan bentuk huruf Bima. Tiga kode Bugis yang tidak dipakai Bima dipinjam:
// ngka (U+1A03) untuk nta, nra (U+1A0B) untuk fa, dan tanda pepet (U+1A1B) untuk tanda pemati vokal.
// Struktur: huruf dasar berbunyi a; tanda vokal i (atas), u (bawah), e (depan), o (belakang). Bahasa Bima
// tidak punya e pepet, jadi e dan é sama. Huruf mpa, nta, nca untuk gugus sengau di depan vokal; mb, nd, ngg
// ditulis dengan ba, da, ga (dibaca mba, nda, ngga). Konsonan mati diberi tanda pemati.
// Vokal di awal suku kata memakai huruf a + tanda vokal. Titik, koma, dan tanda baca sejenis menjadi pallawa ᨞;
// § = tanda akhir bagian (bunga). Aksara Bima tidak punya angka: angka tetap 0–9.
(function (root) {
  const KONS = {
    k: 'ᨀ', g: 'ᨁ', ng: 'ᨂ', p: 'ᨄ', b: 'ᨅ', m: 'ᨆ', t: 'ᨈ', d: 'ᨉ', n: 'ᨊ', f: 'ᨋ',
    c: 'ᨌ', j: 'ᨍ', ny: 'ᨎ', y: 'ᨐ', r: 'ᨑ', l: 'ᨒ', w: 'ᨓ', s: 'ᨔ', h: 'ᨖ',
    mp: 'ᨇ', nt: 'ᨃ', nc: 'ᨏ'
  };
  const GUGUS = { mp: 'ᨇ', nt: 'ᨃ', nc: 'ᨏ' };
  const SENGAU = { mb: 'b', nd: 'd', ngg: 'g' };    // ditulis dengan huruf biasa
  const A = 'ᨕ', VIRAMA = 'ᨛ', PALLAWA = '᨞', BAGIAN = '᨟';
  const VOKAL = { i: 'ᨗ', u: 'ᨘ', e: 'ᨙ', 'é': 'ᨙ', o: 'ᨚ', a: '' };
  const AKHIR = {};
  const NAMA_VOKAL = { i: 'tanda i (titik di atas)', u: 'tanda u (titik di bawah)', e: 'tanda e (di depan)', 'é': 'tanda e (di depan)', o: 'tanda o (di belakang)' };
  const NAMA_AKHIR = {};
  const NAMA_KONS = { ng: 'nga', ny: 'nya', mp: 'mpa', nt: 'nta', nc: 'nca' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /\^|ngg|ng|nyc|ny|mb|mp|nd|nt|nc|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|§|[.,;:!?]+|[\s\S]/g;
  const PECAH = { ngg: ['ng', 'g'], mb: ['m', 'b'], nd: ['n', 'd'], mp: ['m', 'p'], nt: ['n', 't'], nc: ['n', 'c'] };
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/[èêēëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`]/g, "'")
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/v/g, 'f').replace(/z/g, 'j')
      .replace(/nyc/g, 'nc').replace(/kh/g, 'k').replace(/sy/g, 's');
  }
  const latinRapi = t => t.replace(/[\^§]/g, '');

  // Gugus hanya di depan vokal; selain itu dipecah menjadi konsonan mati + konsonan berikutnya
  function rapikan(t) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x in PECAH && !isV(lanjut)) out.push(...PECAH[x]);
      else out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = rapikan(siapkan(teks).match(TOKEN) || []);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(VIRAMA, '', 'tanda pemati'); mati = false; } };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isV(x)) {
        if (mati) {
          tambah(VOKAL[x], x, VOKAL[x] ? NAMA_VOKAL[x] : '');
          mati = false;
        } else {
          baru(A + VOKAL[x], x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
        }
        sesudahVokal = true;
        continue;
      }

      if (x in SENGAU) {                                                    // mb, nd, ngg di depan vokal
        if (mati) tutup();
        const h = SENGAU[x];
        baru(KONS[h], x, `${namaKons(h)} (dibaca ${x}a)`);
        mati = true; sesudahVokal = false;
        continue;
      }

      if (isK(x)) {
        if (sesudahVokal && cur && !isV(lanjut)) {                          // konsonan akhir suku kata
          tambah(KONS[x] + VIRAMA, x, `${namaKons(x)} mati + tanda pemati`);
          sesudahVokal = false;
          continue;
        }
        if (mati) tutup();
        baru(KONS[x], x, x in GUGUS ? `huruf ${namaKons(x)}` : namaKons(x));
        mati = true; sesudahVokal = false;
        continue;
      }

      tutup();
      sesudahVokal = false;
      if (x === "'") continue;
      if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda akhir bagian'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: PALLAWA, l: x, k: ['pallawa (tanda baca)'] });
      else seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (aksara Bima tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara (kode Bugis) → Latin. mba, nda, ngga tidak bisa dibedakan dari ba, da, ga.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  const BALIK_V = { 'ᨗ': 'i', 'ᨘ': 'u', 'ᨙ': 'e', 'ᨚ': 'o' };
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v; suku = null; } };
    for (const c of String(teks).normalize('NFC')) {
      if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a' }; }
      else if (c === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (c in BALIK_V && suku) suku.v = BALIK_V[c];
      else if (c === VIRAMA && suku) suku.v = '';
      else if (c === PALLAWA) { tutup(); out += '.'; }
      else if (c === BAGIAN) { tutup(); out += '§'; }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Bima',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/bima',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraBima = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, VOKAL, AKHIR, GUGUS, SENGAU, A, VIRAMA, PALLAWA, BAGIAN, NAMA_VOKAL, NAMA_AKHIR, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraBima;
})(typeof window !== 'undefined' ? window : globalThis);
