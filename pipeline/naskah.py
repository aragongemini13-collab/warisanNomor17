"""Cerita & naskah baru dengan Gemini (dipakai setelah semua cerita yang ada tamat, atau kalau naskah part belum ada).
1) cerita.json: kerangka 5 part + jawaban misteri yang DIKUNCI   2) part-N/episode.json: naskah + adegan, lolos periksa.py"""
import glob, json, os, re
from umum import AKAR, baca, tulis, log, folder
import periksa as C
GAYA = '''Gaya: drama misteri keluarga/tetangga Indonesia, bahasa lisan santai (gue/lo atau aku/kamu sesuai tokoh), kalimat pendek, ada humor, ada ironi, hangat di akhir.
Cerita fiksi murni: tanpa tokoh nyata, tanpa merek, tanpa politik/SARA, tanpa kekerasan sadis, tanpa seksual, tanpa bunuh diri. Jangan mengaku kisah nyata.'''
def tanya(prompt, cek, coba=4):
    import gemini
    p = prompt
    for i in range(coba):
        tx, _ = gemini.generate(p, json_mode=True, temperature=.9)
        try: d = gemini.parse_json(tx); salah = cek(d)
        except Exception as e: d, salah = None, [f'JSON tidak valid: {e}']
        if not salah: return d
        log(f'naskah percobaan {i + 1} ditolak:', salah[:6]); p = prompt + '\n\nHasil sebelumnya DITOLAK. Perbaiki semua masalah ini lalu kirim JSON lengkap lagi:\n- ' + '\n- '.join(map(str, salah[:20])) + ('\n\nHasil sebelumnya:\n' + json.dumps(d, ensure_ascii=False) if d else '')
    raise SystemExit('Naskah gagal lolos pemeriksaan')
def cerita_baru():
    """musim berikutnya: tokoh tetap, misteri baru lanjutan dari gantungan musim lalu, nomor part lanjut"""
    urut = baca(os.path.join(AKAR, 'status.json'))['cerita']; lama = [baca(os.path.join(AKAR, 'cerita', x, 'cerita.json')) for x in urut]; L = lama[-1]
    no = len(lama) + 1; mulai = L['mulai_part'] + L['jumlah_part']; inti = lama[0]['tokoh']
    def cek(d):
        P = [f'"{k}" kosong' for k in ('premis', 'rahasia', 'part', 'ringkasan_akhir', 'misteri_berikut') if not d.get(k)]
        if P: return P
        if len(d['part']) != 5 or any(not all(q.get(k) for k in ('judul', 'ringkasan', 'petunjuk', 'gantungan')) for q in d['part']): P.append('part harus 5, masing-masing punya judul, ringkasan, petunjuk, gantungan')
        baru = d.get('tokoh_baru') or {}
        if len(baru) > 2: P.append('tokoh_baru maksimal 2')
        if set(baru) & (set(inti) | {'bapak', 'narasi'}): P.append('id tokoh_baru bentrok dengan tokoh lama')
        return P + [x for x in C.periksa({'seri': 'x', 'part': 1, 'judul': 'x', 'narator': 'bayu', 'tokoh': {**inti, **baru}, 'shot': [{}], 'sampul': {'judul': ['x']}, 'caption': {'x': 1}, 'pertanyaan': 'x'}) if x.startswith(('id tokoh', 'rambut', 'gaya', 'suara', 'warna'))]
    d = tanya(f'''Buat kerangka musim {no} (5 part, Part {mulai} sampai {mulai + 4}) dari serial misteri "{L['seri']}".
{GAYA}
Yang sudah terjadi (wajib konsisten): {json.dumps([x['ringkasan_akhir'] for x in lama], ensure_ascii=False)}
Misteri yang WAJIB dijawab musim ini (gantungan musim lalu): {L['misteri_berikut']}
Formula: tiap part ada petunjuk adil + gantungan yang mengajak menebak. Part kelima menjawab misteri sampai tuntas dengan kejutan yang logis dan hangat, lalu di detik terakhir muncul misteri BARU untuk musim berikutnya. Jangan mengulang pola jawaban ini: {json.dumps([x['rahasia'] for x in lama], ensure_ascii=False)}
Tokoh tetap (Bayu narator; Bapak sudah meninggal, hanya boleh muncul di kenangan): {json.dumps({k: v['nama'] for k, v in inti.items()}, ensure_ascii=False)}. Boleh menambah maksimal 2 tokoh_baru: rambut {C.RAMBUT}; gaya {C.GAYA}; suara pria {C.SUARA['pria']}, wanita {C.SUARA['wanita']} (pakai suara yang belum dipakai tokoh tetap); id = satu kata huruf kecil. Bentuk tokoh persis seperti: {json.dumps({'ratna': inti['ratna']}, ensure_ascii=False)}
Lokasi yang bisa digambar: {C.LOKASI}. Benda: {C.BENDA}. Cerita harus bisa digambar hanya dengan itu.
Balas JSON: {{"premis": "...", "rahasia": "jawaban lengkap", "tokoh_baru": {{}}, "part": [{{"judul","ringkasan","petunjuk","gantungan"}} x5], "ringkasan_akhir": "keadaan setelah musim ini", "misteri_berikut": "misteri baru di akhir part kelima"}}''', cek)
    slug = f'musim-{no}'; d = {'seri': L['seri'], 'slug': slug, 'mulai_part': mulai, 'jumlah_part': 5, 'narator': 'bayu', 'tokoh': {**inti, **(d.pop('tokoh_baru', None) or {})}, **d}
    tulis(os.path.join(AKAR, 'cerita', slug, 'cerita.json'), d); log('musim baru:', slug, d['premis']); return slug
def naskah_part(idp):
    s, p = idp.split('/'); p = int(p); K = baca(os.path.join(AKAR, 'cerita', s, 'cerita.json')); no = K.get('mulai_part', 1) + p - 1; beat = K['part'][p - 1]; akhir = p == K['jumlah_part']
    lalu = [' '.join(q[1] for sh in baca(f)['shot'] for q in sh['naskah']) for f in sorted(glob.glob(os.path.join(AKAR, 'cerita', s, 'part-*', 'episode.json')))]
    urut = baca(os.path.join(AKAR, 'status.json'))['cerita']; latar = [baca(os.path.join(AKAR, 'cerita', x, 'cerita.json'))['ringkasan_akhir'] for x in urut[:urut.index(s)]]
    contoh = baca(folder('warisan-17/4') + '/episode.json')
    lain = [w for w in K.get('part', [])[p:]]
    def cek(d):
        d.update(seri=K['seri'], part=no, narator=K['narator'], tokoh=K['tokoh']); P = C.periksa(d)
        if not P and not akhir and not d['shot'][-1]['naskah'][-1][1].strip().endswith(('?', '.', '!')): P.append('akhir harus kalimat utuh')
        if not P and not any('?' in q[1] for sh in d['shot'][-2:] for q in sh['naskah']): P.append('dua shot terakhir harus mengajak penonton menebak dengan pertanyaan')
        return P
    d = tanya(f'''Tulis naskah + adegan Part {no} (bagian {p} dari {K['jumlah_part']} di musim ini) untuk "{K['seri']}".
{GAYA}
Premis: {K['premis']}
Isi part ini: {json.dumps(beat, ensure_ascii=False)}
{'Ini part penutup musim: jawab misterinya sampai tuntas. RAHASIA: ' + K['rahasia'] + ' Setelah terjawab, dua shot terakhir memunculkan misteri baru: ' + K['misteri_berikut'] if akhir else 'RAHASIA (hanya untukmu, JANGAN dibocorkan atau disebut di naskah, caption, sampul, maupun pertanyaan): ' + K['rahasia']}
Part selanjutnya (jangan didahului): {json.dumps(lain, ensure_ascii=False)}
Naskah part sebelumnya di musim ini: {json.dumps(lalu, ensure_ascii=False)}
Latar dari musim lalu (wajib konsisten): {json.dumps(latar, ensure_ascii=False)}
Aturan: kalimat pertama adalah kait yang langsung bikin penasaran (maks 14 kata). Total 95-125 kata. 9-11 shot. Pembicara "narasi" = suara hati narator (mulut tidak bergerak), atau id tokoh = bicara. Semua angka ditulis dengan huruf. Shot terakhir: narator bicara langsung ke penonton mengajak menebak dengan pertanyaan. Jangan mengaku tahu isi komentar penonton. Bapak sudah meninggal: hanya muncul sebagai kenangan.
Pilihan: lokasi {C.LOKASI}; jenis {C.JENIS} (sisip = benda besar di layar, isi "sisip":{{"nama","teks"}}); waktu {C.WAKTU}; kamera {C.KAMERA}; musik {C.MUSIK}; efek {C.EFEK}; bunyi {C.BUNYI}; emosi {C.EMOSI}; pose {C.POSE}; benda/bawa {C.BENDA}. Maks 2 aktor per shot (3 kalau lebar). Tokoh yang boleh: {list(K['tokoh'])}.
Sampul: judul 1-3 baris KAPITAL maks 16 huruf per baris, tidak membocorkan jawaban. Hashtag 3-5.
Balas JSON dengan bentuk persis seperti contoh ini (isinya jangan ditiru):
{json.dumps(contoh, ensure_ascii=False)}''', cek)
    tulis(folder(idp) + '/episode.json', d); log('naskah jadi:', idp, d['judul'])
