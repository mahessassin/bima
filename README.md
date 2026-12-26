# Alih Aksara Bima

Kode sumber situs **[aksara.terus.in/bima](https://aksara.terus.in/bima/)**: alat gratis untuk menulis aksara Bima (aksara Mbojo), aksara bahasa Bima dari Bima dan Dompu, Pulau Sumbawa, Nusa Tenggara Barat.

Aksara Bima **belum ada di Unicode** (huruf khususnya sudah diusulkan untuk blok Bugis: Pandey 2016, L2/16-119; Nasrullah 2023, L2/23-070). Karena itu situs ini menulis aksara Bima dengan **kode Unicode Bugis (Lontara)**, kerabat dekatnya. Font **Sangaji Kai** (turunan font Bima Baru karya Ridwan Maulana) menampilkan kode itu dengan bentuk huruf Bima. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.

- **Alih aksara**: ubah tulisan Latin ke aksara Bima dan sebaliknya. Tanda vokal i, u, e, o; konsonan mati diberi tanda pemati; mp, nt, nc di depan vokal punya huruf sendiri; mb, nd, ngg ditulis ba, da, ga.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Bima, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Bima**: semboyan, bahasa, rumah adat, tenun, dan busana Bima dan Dompu.

## Font Sangaji Kai

| Kode Bugis | Aksara Bima |
|---|---|
| U+1A00–U+1A02, U+1A04–U+1A0A, U+1A0C–U+1A0E, U+1A10–U+1A14, U+1A16 | huruf dasar (ka ga nga pa ba ma ta da na ca ja nya ya ra la wa sa ha) |
| U+1A03 (ngka) | **nta** |
| U+1A0B (nra) | **fa** |
| U+1A07, U+1A0F | mpa, nca |
| U+1A15 | huruf a (pembawa vokal) |
| U+1A17, U+1A18, U+1A19, U+1A1A | tanda vokal i, u, e, o |
| U+1A1B (tanda pepet) | **tanda pemati** |
| U+1A1E, U+1A1F | pallawa (dua titik), tanda akhir bagian |
| U+A9CF (pangrangkep) | tanda ulang |
| ba+FE00, da+FE00 | 'ba (ɓ), 'da (ɗ) |
| ka+FE00, la+FE00, fa+FE00, ba+FE01, pemati+FE00, pallawa+FE00, akhir bagian+FE00, pangrangkep+FE00 | ragam huruf dan tanda dari font asli |

Bahasa Bima tidak memakai ngka, nra, dan pepet, jadi ketiga kode itu dipinjam untuk nta, fa, dan tanda pemati (menurut Jonker 1896, tanda pemati Bima berasal dari tanda pepet Bugis). Glifnya berasal dari font **Bima Baru** karya Ridwan Maulana ([Writing Tradition Project](https://bit.ly/Font_MenulisTradisi), SIL Open Font License 1.1), yang aslinya menaruh aksara di slot huruf Latin; berkas asli beserta OFL.txt dan FONTLOG.txt-nya ada di `_alat/sumber/`. Sangaji Kai adalah Versi Modifikasinya: glif dipindah ke kode Bugis dan ditambah jangkar tanda vokal. Ragam huruf memakai pemilih variasi (tabel cmap format 14), jadi di tempat lain tetap terbaca sebagai huruf dasarnya. Tanda dobel font asli tidak punya padanan Bugis, jadi tidak dimasukkan. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraBima.alihAksara(teks)`, `AksaraBima.analisis(teks)`, `AksaraBima.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-bima.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Sangaji Kai** (turunan font Bima Baru karya Ridwan Maulana): SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
