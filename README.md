# Pustaka Aset Karakter (SVG, Illustrator, Freepik Premium)

Folder: `svg/` (file asli) · `preview/` (render PNG tiap file) · `tools/analyze.js` (pemeriksa struktur)
Semua file: viewBox 750×500 (kecuali 2021flat_27: 3000×2000), gaya flat vector, satu "keluarga" desain.
Setiap set berisi pola yang sama dengan Bima: tokoh utuh + tokoh terpisah per sendi + kepala ekspresi
+ variasi lengan/tangan + properti + satu adegan.

| File | Nama kerja | Penampilan | Ekspresi | Properti & adegan | Cocok untuk konten |
|---|---|---|---|---|---|
| 2234581 | **Bima** (sudah dipakai) | cowok, kemeja krem, celana coklat | 6 kepala | kopi, pulpen, laptop; duduk di kotak | narator umum, mahasiswa/karyawan muda |
| 2021flat_27 | Sweater kuning | cowok rambut keriting | 6 + masker | 14 tangan, 5 sudut badan (depan/samping/belakang/duduk) | adegan menoleh/berbalik |
| 2220988 | Gym | cowok pirang, kaos ungu, celana pendek | 6 kepala | barbel, dumbel, kettlebell, botol; duduk meditasi | konsistensi, kebiasaan, "latihan" nabung |
| 2234962 | Kantoran | cowok, jas hitam, dasi biru | 6 kepala | koper, kacamata, kertas, kopi; kerja di meja + komputer | gaji/kantor, laporan keuangan |
| 2235161 | Eksekutif | cewek, blazer & rok hitam, hak tinggi | 3 warna rambut × 3 ekspresi | map, kopi, dokumen | manajer keuangan, tips profesional |
| 2235250 | Presenter | cewek rambut bob, blus krem, rok oranye | 5 kepala + kacamata | papan presentasi, grafik pie, meja, kosmetik | edukasi/penjelasan, budget belanja |
| 2235293 | Pesepeda | cewek rambut ungu, kaos krem, celana pendek | 6 kepala | sepeda (adegan bersepeda) | hemat transport, gaya hidup |
| 2235467 | Pelajar | cowok, kaos biru, ransel kuning | 6 kepala | skateboard, tablet, buku, laptop, kertas | uang saku, mahasiswa, anak kos |

## Catatan teknis
- Grup `DESIGNED_BY_FREEPIK` = teks atribusi. Karena lisensi premium, teks ini disembunyikan saat dirakit.
- Tokoh terpisah di set baru memakai sambungan bulat yang sama seperti Bima; ukuran lingkaran sendinya
  berbeda per set (mis. Ø14.2, Ø13.4, Ø15.4), jadi pemetaan sendi dihitung per karakter saat pertama dipakai.
- Skala tokoh utuh vs tokoh terpisah diasumsikan 1:1 seperti Bima — diverifikasi saat perakitan.

![Katalog karakter baru](preview/katalog-baru.jpg)

## Isi repo
| Folder | Isi |
|---|---|
| `svg/` | 8 set karakter SVG (file asli dari Illustrator) |
| `preview/` | Render PNG tiap set + lembar katalog |
| `rig/` | `rig-template.html` (rig Bima: sendi bahu/siku/pergelangan/lutut dirakit dari lingkaran sendi), `build.js`, `export.js`, `export-vo.js` |
| `meowney/` | Template video "Nyatat duit di Notes HP?", naskah voice-over, `warp.json` (sinkron animasi ↔ suara) |
| `tts/` | Skrip Gemini TTS: buat VO (`gen_full.py`), contoh suara (`gen_samples.py`), potong & sinkron (`build_vo.py`), QA transkripsi (`transcribe.py`) |
| `contoh-hasil/` | Video jadi: `meowney-notes-hp-vo-fenrir.mp4`, `rig-bima-demo.mp4` |

## Cara pakai singkat
```bash
# 1. gabungkan template + SVG karakter jadi HTML mandiri
node rig/build.js meowney/meowney-template.html svg/2234581.svg meowney.html
# 2. buka meowney.html di browser untuk pratinjau animasi (loop)
# 3. render video tanpa suara (30 fps) lalu encode
node rig/export.js "$PWD/meowney.html" video 30 frames/
ffmpeg -framerate 30 -i frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p out.mp4
```
Kebutuhan: Node + Playwright (Chromium), ffmpeg, Python 3. Gemini TTS membutuhkan API key yang
disimpan sebagai network secret (header `x-goog-api-key`) — kunci tidak pernah ditulis di repo ini.
`export.js` memakai durasi tetap di dalam skrip (ubah `n = Math.round(<detik> * fps)` sesuai template).
