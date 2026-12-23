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
    lama = [baca(f) for f in sorted(glob.glob(os.path.join(AKAR, 'cerita', '*', 'cerita.json')))]
    def cek(d):
        P = [f'"{k}" kosong' for k in ('seri', 'slug', 'premis', 'rahasia', 'narator', 'tokoh', 'part') if not d.get(k)]
        if P: return P
        if not re.fullmatch('[a-z0-9-]{4,40}', d['slug']) or os.path.exists(os.path.join(AKAR, 'cerita', d['slug'])): P.append('slug harus unik, huruf kecil/angka/strip')
        if len(d['part']) != 5 or any(not all(q.get(k) for k in ('ringkasan', 'petunjuk', 'gantungan')) for q in d['part'][:4]): P.append('part harus 5; part 1-4 punya ringkasan, petunjuk, gantungan')
        if not 2 <= len(d['tokoh']) <= 5: P.append('tokoh 2-5 orang')
        return P + [x for x in C.periksa({'seri': 'x', 'part': 1, 'judul': 'x', 'narator': d['narator'], 'tokoh': d['tokoh'], 'shot': [{}], 'sampul': {'judul': ['x']}, 'caption': {'x': 1}, 'pertanyaan': 'x'}) if x.startswith(('narator', 'id tokoh', 'rambut', 'gaya', 'suara', 'warna'))]
    contoh = baca(folder('warisan-17/2') + '/episode.json')['tokoh']
    d = tanya(f'''Buat kerangka cerita misteri bersambung 5 part untuk video pendek animasi.
{GAYA}
Formula: satu benda/kejadian misterius yang membuat penonton menebak di tiap part. Jawabannya logis, mengejutkan, dan petunjuknya adil sejak Part 1. Part 5 menjawab semuanya.
JANGAN mirip cerita yang sudah ada: {json.dumps([{'seri': x['seri'], 'rahasia': x['rahasia']} for x in lama], ensure_ascii=False)}
Tokoh: rambut {C.RAMBUT}; gaya {C.GAYA}; suara pria {C.SUARA['pria']}, wanita {C.SUARA['wanita']} (tiap tokoh suara berbeda); kacamata "hitam"/"bulat"/null; kumis & sandal true/false; warna #rrggbb; id = satu kata huruf kecil. Bentuk persis seperti contoh: {json.dumps(contoh, ensure_ascii=False)}
Lokasi yang bisa digambar: {C.LOKASI}. Benda: {C.BENDA}. Cerita harus bisa digambar hanya dengan itu.
Balas JSON: {{"seri": judul, "slug": "...", "premis": "...", "rahasia": "jawaban lengkap", "narator": id, "tokoh": {{...}}, "part": [{{"judul","ringkasan","petunjuk","gantungan"}} x5]}}''', cek)
    d['jumlah_part'] = 5; tulis(os.path.join(AKAR, 'cerita', d['slug'], 'cerita.json'), d); log('cerita baru:', d['seri']); return d['slug']
def naskah_part(idp):
    s, p = idp.split('/'); p = int(p); K = baca(os.path.join(AKAR, 'cerita', s, 'cerita.json')); beat = K['part'][p - 1]; akhir = p == K['jumlah_part']
    lalu = [' '.join(q[1] for sh in baca(f)['shot'] for q in sh['naskah']) for f in sorted(glob.glob(os.path.join(AKAR, 'cerita', s, 'part-*', 'episode.json')))]
    contoh = baca(folder('warisan-17/4') + '/episode.json')
    lain = [w for w in K.get('part', [])[p:]]
    def cek(d):
        d.update(seri=K['seri'], part=p, narator=K['narator'], tokoh=K['tokoh']); P = C.periksa(d)
        if not P and not akhir and not d['shot'][-1]['naskah'][-1][1].strip().endswith(('?', '.', '!')): P.append('akhir harus kalimat utuh')
        if not P and not akhir and not any('?' in q[1] for sh in d['shot'][-2:] for q in sh['naskah']): P.append('dua shot terakhir harus mengajak penonton menebak dengan pertanyaan')
        if not P and re.search('part (enam|6)', json.dumps(d).lower()): P.append('jangan sebut part 6')
        return P
    d = tanya(f'''Tulis naskah + adegan Part {p} dari {K['jumlah_part']} untuk "{K['seri']}".
{GAYA}
Premis: {K['premis']}
Isi part ini: {json.dumps(beat, ensure_ascii=False)}
{'Ini part TERAKHIR: jawab semua misteri. RAHASIA: ' + K['rahasia'] if akhir else 'RAHASIA (hanya untukmu, JANGAN dibocorkan atau disebut di naskah, caption, sampul, maupun pertanyaan): ' + K['rahasia']}
Part selanjutnya (jangan didahului): {json.dumps(lain, ensure_ascii=False)}
Naskah part sebelumnya: {json.dumps(lalu, ensure_ascii=False)}
Aturan: kalimat pertama adalah kait yang langsung bikin penasaran (maks 14 kata). Total 95-125 kata. 9-11 shot. Pembicara "narasi" = suara hati narator (mulut tidak bergerak), atau id tokoh = bicara. Semua angka ditulis dengan huruf. Shot terakhir: narator bicara langsung ke penonton {'dengan pertanyaan pendapat' if akhir else 'mengajak menebak'}. Jangan mengaku tahu isi komentar penonton.
Pilihan: lokasi {C.LOKASI}; jenis {C.JENIS} (sisip = benda besar di layar, isi "sisip":{{"nama","teks"}}); waktu {C.WAKTU}; kamera {C.KAMERA}; musik {C.MUSIK}; efek {C.EFEK}; bunyi {C.BUNYI}; emosi {C.EMOSI}; pose {C.POSE}; benda/bawa {C.BENDA}. Maks 2 aktor per shot (3 kalau lebar). Tokoh yang boleh: {list(K['tokoh'])}.
Sampul: judul 1-3 baris KAPITAL maks 16 huruf per baris, tidak membocorkan jawaban. Hashtag 3-5.
Balas JSON dengan bentuk persis seperti contoh ini (isinya jangan ditiru):
{json.dumps(contoh, ensure_ascii=False)}''', cek)
    tulis(folder(idp) + '/episode.json', d); log('naskah jadi:', idp, d['judul'])
