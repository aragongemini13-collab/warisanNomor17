# Warisan Nomor 17 (otomatis)
Seri animasi misteri bersambung. **1 part tayang setiap 4 hari**, dicek tiap hari 19.10 WIB oleh workflow *Warisan Otomatis*.

## Yang perlu diisi (Settings > Secrets and variables > Actions)
| Jenis | Nama | Isi |
|---|---|---|
| Secret | `GEMINI_API_KEY` | untuk suara & naskah baru |
| Secret | `ZERNIO_API_KEY` | untuk posting |
| Variable | `ZERNIO_AKUN` | nama akun tujuan, pisahkan koma. Contoh `akunku` atau `tiktok:akunku,instagram:akunku` |

Selama `ZERNIO_AKUN` kosong, tidak ada yang diposting. Akun yang tidak disebut tidak pernah dipakai.

## Cara kerja
- `cerita/<cerita>/part-N/episode.json`: naskah + adegan. Part 1-5 Warisan 17 sudah ada. Serial ini tidak berhenti: tiap 5 part satu misteri terjawab dan misteri baru muncul. Raka & Bayu tetap, nomor part lanjut terus. `musim-2` (kunci 18, Part 6-10) kerangkanya sudah ada; musim 3 dan seterusnya dibuat Gemini.
- `pipeline/`: jadwal, naskah, pemeriksa, suara, musik, pembuatan video, posting.
- `mesin/`: tokoh, lokasi, benda, efek, subtitle.
- `status.json`: catatan part yang sudah tayang + `jeda_hari`. Hasil video ada di Releases.

Actions > Warisan Otomatis > Run workflow: `cek` = lihat akun Zernio, `uji` = tes tanpa Gemini dan tanpa posting, `buat_ulang` = render ulang.
Mengubah jadwal: ganti `jeda_hari` di `status.json`. Uji lokal: `python3 uji.py`.
