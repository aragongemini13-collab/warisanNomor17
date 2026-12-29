"""Menentukan apa yang dikerjakan hari ini + mencatat status.json.
jadwal.py pilih | siap <id> | mengirim <id> | tayang <id> <hasil.json>"""
import datetime, glob, os, sys
from umum import AKAR, baca, tulis, log, folder
F = os.path.join(AKAR, 'status.json')
def kini(): return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)).date()
def urutan(st):
    """semua part menurut urutan cerita dibuat"""
    out = []
    for s in st['cerita']: out += [f'{s}/{p}' for p in range(1, baca(os.path.join(AKAR, 'cerita', s, 'cerita.json'))['jumlah_part'] + 1)]
    return out
def keluar(**k):
    for a, b in k.items():
        log(f'{a} = {b}')
        if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(f'{a}={b}\n')
def catat(tx):
    log(tx)
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(tx + '\n\n')
def siaga(st):
    """Stok naskah: selalu 4 part di depan (sekitar 8 hari), jadi kegagalan Gemini punya banyak hari untuk dicoba lagi.
    Tidak pernah menghentikan posting: semua kesalahan hanya dicatat."""
    if st.get('penulis') != 'gemini' or not os.environ.get('GEMINI_API_KEY'): return
    try:
        import naskah
        belum = lambda: [i for i in urutan(st) if st['part'].get(i, {}).get('status') != 'tayang']
        if len(belum()) < 4: st['cerita'].append(naskah.cerita_baru()); tulis(F, st)
        k = next((i for i in belum()[:4] if not os.path.exists(folder(i) + '/episode.json')), None)
        if k: naskah.naskah_part(k)
    except (Exception, SystemExit) as e: catat(f'Stok naskah belum bertambah hari ini, dicoba lagi besok: {e}')
def pilih():
    st = baca(F); E = os.environ.get; paksa = (E('IN_PART') or '').strip(); mode = E('IN_MODE') or 'normal'
    kunci = bool(E('ZERNIO_API_KEY')); gem = bool(E('GEMINI_API_KEY')); P = st['part']
    if mode in ('uji', 'uji_cadangan'): return keluar(aksi='uji', id=paksa or 'warisan-17/2')
    if mode == 'cek': return keluar(aksi='cek', id='-')
    if mode == 'uji_naskah':   # Gemini menulis misteri berikutnya + part pertamanya; hanya ditampilkan, tidak disimpan
        import naskah, shutil
        slug = naskah.cerita_baru(); d = os.path.join(AKAR, 'cerita', slug); st['cerita'].append(slug); asli = open(F).read(); tulis(F, st)
        try: naskah.naskah_part(slug + '/1'); print('KERANGKA', open(d + '/cerita.json').read()); print('NASKAH', open(d + '/part-1/episode.json').read())
        finally: open(F, 'w').write(asli); shutil.rmtree(d)
        return keluar(aksi='tunggu', id='-')
    if mode == 'tempel_tanda':
        if P.get(paksa, {}).get('status') != 'siap': raise SystemExit('isi part yang statusnya "siap"')
        return keluar(aksi='tempel_tanda', id=paksa)
    macet = [i for i, v in P.items() if v['status'] == 'mengirim']
    if macet: raise SystemExit(f'{macet[0]} pernah mulai diposting tapi hasilnya tidak tercatat. Cek dulu di TikTok/Instagram. Kalau sudah tayang, ubah statusnya di status.json jadi "tayang"; kalau belum, jadi "siap".')
    if mode == 'normal' and not paksa: siaga(st)
    sisa = [i for i in urutan(st) if P.get(i, {}).get('status') != 'tayang']
    if not sisa:
        if st.get('penulis') != 'gemini': raise SystemExit('Semua naskah sudah tayang. Minta Claude menulis misteri berikutnya.')
        if not gem: catat('Semua part sudah tayang. Isi secret GEMINI_API_KEY supaya cerita baru bisa ditulis.'); return keluar(aksi='tunggu', id='-')
        tgl0 = max(v['tanggal'] for v in P.values())
        if (kini() - datetime.date.fromisoformat(tgl0)).days < st['jeda_hari']: return keluar(aksi='tunggu', id='-')
        import naskah; st['cerita'].append(naskah.cerita_baru()); tulis(F, st); sisa = [st['cerita'][-1] + '/1']
    idp = paksa or sisa[0]
    if paksa and paksa not in urutan(st): raise SystemExit(f'part "{paksa}" tidak ada')
    if paksa and P.get(paksa, {}).get('status') == 'tayang': raise SystemExit(f'{paksa} sudah tayang')
    s = P.get(idp, {}).get('status'); tgl = [v['tanggal'] for v in P.values() if v['status'] == 'tayang']
    lewat = (kini() - datetime.date.fromisoformat(max(tgl))).days if tgl else 999
    if s == 'siap' and mode != 'buat_ulang':
        if not kunci: catat(f'{idp} sudah siap di Releases. Posting menunggu secret ZERNIO_API_KEY.'); return keluar(aksi='tunggu', id=idp)
        if lewat < st['jeda_hari'] and not paksa: catat(f'{idp} siap, tayang {st["jeda_hari"] - lewat} hari lagi.'); return keluar(aksi='tunggu', id=idp)
        return keluar(aksi='posting', id=idp)
    if tgl and lewat < st['jeda_hari'] - 1 and not paksa: catat(f'Belum jadwalnya: {idp} tayang {st["jeda_hari"] - lewat} hari lagi.'); return keluar(aksi='tunggu', id=idp)   # H-1: video disiapkan
    if tgl and lewat >= st['jeda_hari'] + 2: keluar(edge='ya')   # sudah telat 2 hari: izinkan suara cadangan
    f = folder(idp) + '/episode.json'
    if not gem and (not os.path.exists(f) or baca(f)['shot']): catat(f'{idp} butuh suara. Isi secret GEMINI_API_KEY dulu.'); return keluar(aksi='tunggu', id=idp)
    if not os.path.exists(f):
        if st.get('penulis') != 'gemini': raise SystemExit(f'Naskah {idp} belum ada. Minta Claude menulisnya.')
        import naskah; naskah.naskah_part(idp)
    if st.get('penulis') != 'gemini' and len(sisa) == 3 and s != 'siap' and mode == 'normal': keluar(ingat='ya')
    keluar(aksi='buat_posting' if kunci and (lewat >= st['jeda_hari'] or paksa) and mode != 'buat_ulang' else 'buat', id=idp)
def main():
    if sys.argv[1] == 'pilih': return pilih()
    st = baca(F); idp = sys.argv[2]; v = st['part'].setdefault(idp, {}); v['status'] = sys.argv[1]; v['tanggal'] = kini().isoformat()
    if len(sys.argv) > 3: h = baca(sys.argv[3]); v['tanggal'] = h.pop('_tanggal', v['tanggal']); v['tautan'] = h
    tulis(F, st)
if __name__ == '__main__': main()
