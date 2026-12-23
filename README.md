# Warisan Nomor 17 (otomatis)
Seri animasi misteri bersambung. **1 part tayang setiap 4 hari**, dicek tiap hari 19.10 WIB oleh workflow *Warisan Otomatis*.

## Yang perlu diisi (Settings > Secrets and variables > Actions)
| Jenis | Nama | Isi |
|---|---|---|
| Secret | `GEMINI_API_KEY` | untuk suara & naskah baru |
| Secret | `ZERNIO_API_KEY` | untuk posting |
| Variable (opsional) | `ZERNIO_AKUN` | batasi akun tujuan, pisahkan koma. Contoh `akunku` atau `tiktok:akunku,instagram:akunku` |

Kalau `ZERNIO_AKUN` kosong, video tayang di semua akun yang terhubung dan platform-nya ada di `platform` pada `status.json` (sekarang hanya `tiktok`) di kunci Zernio itu (akun Dimas Narik & Arsip Bumi selalu dilewati).

## Cara kerja
- `cerita/<cerita>/part-N/episode.json`: naskah + adegan. Part 1-5 Warisan 17 sudah ada. Serial ini tidak berhenti: tiap 5 part satu misteri terjawab dan misteri baru muncul. Raka & Bayu tetap, nomor part lanjut terus. `musim-2` (kunci 18, Part 6-10) kerangkanya sudah ada; musim 3 dan seterusnya dibuat Gemini.
- `pipeline/`: jadwal, naskah, pemeriksa, suara, musik, pembuatan video, posting.
- `mesin/`: tokoh, lokasi, benda, efek, subtitle.
- `status.json`: catatan part yang sudah tayang + `jeda_hari`. Hasil video ada di Releases.

Actions > Warisan Otomatis > Run workflow: `cek` = lihat akun Zernio, `uji` = tes tanpa Gemini dan tanpa posting, `buat_ulang` = render ulang.
Mengubah jadwal: ganti `jeda_hari` di `status.json`. Uji lokal: `python3 uji.py`.

Tiap misteri selesai, konsep dan jenis kejutannya berganti (daftar `KONSEP` dan `KEJUTAN` di `pipeline/naskah.py`). Kerangka baru diuji dulu: kalau jawabannya tertebak dari Part 1-4, ditulis ulang sampai 3 kali.

Naskah ditulis Claude (`"penulis": "claude"` di `status.json`); Gemini hanya mengisi suara. Part 1-15 sudah ada. Saat sisa 3 part, repo membuat Issue pengingat. Ganti ke `"gemini"` kalau mau Gemini yang menulis.
