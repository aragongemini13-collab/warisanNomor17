"""Uji jadwal & posting tanpa internet: python3 uji.py"""
import datetime, json, os, shutil, subprocess, sys, tempfile, unittest.mock as M
A = os.path.dirname(os.path.abspath(__file__)); D = tempfile.mkdtemp(); 
for x in ('pipeline', 'cerita', 'mesin'): shutil.copytree(f'{A}/{x}', f'{D}/{x}')
json.dump({'jeda_hari': 4, 'platform': ['tiktok'], 'penulis': 'gemini', 'cerita': ['warisan-17', 'musim-2'], 'part': {}}, open(D + '/status.json', 'w')); sys.path.insert(0, D + '/pipeline')
import jadwal, posting, naskah, gemini, requests
hari = datetime.date(2026, 12, 24); jadwal.kini = lambda: hari; out = {}; jadwal.keluar = lambda **k: out.update(k)
def pilih(**e):
    out.clear()
    with M.patch.dict(os.environ, {**{k: '' for k in ('GEMINI_API_KEY', 'ZERNIO_API_KEY', 'ZERNIO_AKUN', 'IN_PART', 'IN_MODE')}, **e}): jadwal.pilih()
    return out['aksi'], out['id']
def tandai(s, i): sys.argv = ['x', s, i]; jadwal.main()
K = dict(GEMINI_API_KEY='x', ZERNIO_API_KEY='x', ZERNIO_AKUN='a'); eq = lambda a, b: a == b or sys.exit(f'GAGAL {a} != {b}')
eq(pilih(), ('buat', 'warisan-17/1')); tandai('siap', 'warisan-17/1'); eq(pilih(), ('tunggu', 'warisan-17/1')); eq(pilih(ZERNIO_API_KEY='x'), ('posting', 'warisan-17/1')); eq(pilih(**K), ('posting', 'warisan-17/1'))
# Gemini tiruan: kerangka musim & naskah part
CT = json.load(open(A + '/cerita/warisan-17/part-4/episode.json')); minta = []; tebak = []
def palsu(p, **k):
    minta.append(p)
    if p.startswith('Kamu penonton'): return json.dumps({'tebakan': ['a', 'b', 'c']}), []
    if p.startswith('Jawaban asli'): tebak.append(1); return json.dumps({'kena': len(tebak) == 1, 'tebakan': 'a'}), []   # versi pertama ketebak -> harus ditulis ulang
    if p.startswith('Buat kerangka'):
        ambil = lambda a, b: json.loads(p.split(a)[1].split(b)[0]); kons = list(ambil('persis): ', '\nJENIS')); kej = ambil('(tulis persis): ', '\nSuasana'); return json.dumps({'konsep': kons[0], 'jenis_kejutan': kej[0], 'premis': 'p', 'rahasia': 'r', 'tokoh_baru': {}, 'part': [dict(judul='j', ringkasan='r', petunjuk='p', gantungan='g')] * 5, 'ringkasan_akhir': 'x', 'misteri_berikut': 'm3'}), []
    return json.dumps({k: CT[k] for k in ('judul', 'shot', 'sampul', 'caption', 'pertanyaan')}), []
gemini.generate = palsu
tandai('mengirim', 'warisan-17/1')
try: pilih(**K); sys.exit('GAGAL: harus berhenti')
except SystemExit as e: assert 'mulai diposting' in str(e)
tandai('tayang', 'warisan-17/1'); tgl = [hari]
semua = [f'{m}/{p}' for m in ('warisan-17', 'musim-2', 'musim-3', 'musim-4') for p in range(1, 6)][1:]
for i in semua:
    for h in range(1, 5):
        hari += datetime.timedelta(1); a = pilih(**K)
        if h == 3 and a[0] == 'buat': eq(a, ('buat', i)); tandai('siap', i)
        elif h == 4: assert a[1] == i and a[0] in ('posting', 'buat_posting'), a; tandai('tayang', i); tgl.append(hari)
        else: assert a[0] == 'tunggu', (a, i, h)
eq({(b - a).days for a, b in zip(tgl, tgl[1:])}, {4})
# Gemini penulis mati total: stok tetap membuat jadwal jalan
def mati(*a, **k): raise SystemExit('mati')
gemini.generate = mati; st = json.load(open(D + '/status.json')); siap = [i for i in jadwal.urutan(st) if st['part'].get(i, {}).get('status') != 'tayang' and os.path.exists(jadwal.folder(i) + '/episode.json')]; eq(len(siap) >= 3, True)
for i in siap[:3]:
    hari += datetime.timedelta(3); eq(pilih(**K), ('buat', i)); tandai('siap', i); hari += datetime.timedelta(1); eq(pilih(**K), ('posting', i)); tandai('tayang', i)
print('cadangan OK: Gemini penulis mati, 3 part tetap tayang'); nomor = [json.load(open(f'{D}/cerita/{i}/episode.json'.replace('/' + i.split('/')[1] + '/', '/part-' + i.split('/')[1] + '/')))['part'] for i in semua]; eq(nomor, list(range(2, 21)))
bocor = [p for p in minta if 'bagian 5' not in p and p.startswith('Tulis') and 'JANGAN dibocorkan' not in p]; eq(bocor, []) if minta else None; kr = [p for p in minta if p.startswith('Buat kerangka')]; eq((len(kr) >= 3, 'TERLALU MUDAH' in kr[1]), (True, True)); km = [json.load(open(f'{D}/cerita/{m}/cerita.json')) for m in ('warisan-17', 'musim-2', 'musim-3', 'musim-4')]; eq((len({x['konsep'] for x in km}), len({x['jenis_kejutan'] for x in km})), (4, 4)); print('konsep berganti:', *[x['konsep'] for x in km], sep=' | '); print('jadwal OK: part 1 -', nomor[-1], tgl[0], '-', tgl[-1])
class R:
    def __init__(s, c, j): s.status_code, s.j, s.text = c, j, str(j)
    def json(s): return s.j
kirim = []; mode = 'ok'
def req(m, u, **k):
    if u.endswith('/accounts'): return R(200, {'accounts': [{'platform': 'tiktok', 'username': 'dimasnarik30', '_id': '1'}, {'platform': 'tiktok', 'username': 'warisan17', '_id': '2'}, {'platform': 'instagram', 'username': 'warisan17', '_id': '3'}]})
    if u.endswith('/presign'): return R(200, {'uploadUrl': 'http://u', 'publicUrl': 'http://p/' + k['json']['filename']})
    if mode == 'putus': raise requests.Timeout('x')
    if mode == 'tolak': return R(400, 'x')
    kirim.append(k['json']); return R(200, {'post': {'platforms': [{'status': 'published', 'platformPostUrl': 'http://t'}]}})
h = D + '/h'; os.makedirs(h); [open(f'{h}/{x}', 'w').write('x') for x in ('video.mp4', 'sampul.png')]; json.dump({**json.load(open(A + '/cerita/warisan-17/part-1/episode.json'))['caption'], 'pertanyaan': 'q?'}, open(h + '/caption.json', 'w'))
asli = datetime.datetime(2027, 1, 1, 20, 0); posting.sekarang = lambda: asli
for mode, kode in (('ok', 0), ('putus', 4), ('tolak', 3)):
    sys.argv = ['x', h, h + '/o.json']
    with M.patch.dict(os.environ, {'ZERNIO_API_KEY': 'x', 'ZERNIO_AKUN': '@warisan17'}), M.patch.object(requests, 'request', req), M.patch.object(posting.subprocess, 'run'):
        try: posting.main(); c = 0
        except SystemExit as e: c = e.code
    eq(c, kode)
eq([x['platforms'][0]['accountId'] for x in kirim], ['2'])
with M.patch.dict(os.environ, {'ZERNIO_AKUN': ''}): eq([a[2] for a in posting.dipilih([('tiktok', 'dimasnarik30', '1'), ('tiktok', 'arsipbumi.id', '4'), ('tiktok', 'saudarasekandung.id', '5')])], ['5']); print('posting OK (hanya akun yang disebut)')
# jadwal jam tayang
for jam, mau in (((0, 40), (1, 19, 10)), ((10, 30), (1, 19, 10)), ((19, 7), None), ((21, 0), None), ((23, 0), (2, 19, 10))):
    posting.sekarang = lambda: datetime.datetime(2027, 1, 1, *jam); w = posting.waktu_tayang(); eq(w and (w.day, w.hour, w.minute), mau)
posting.sekarang = lambda: datetime.datetime(2027, 1, 1, 1, 0); kirim.clear(); mode = 'ok'; lama = req
def req2(m, u, **k):
    if u.endswith('/posts') and m == 'POST': kirim.append(k['json']); return R(201, {'post': {'_id': 'P1', 'status': 'scheduled'}})
    if u.endswith('/posts/P1'): return R(200, {'post': {'platforms': [{'status': nasib, 'platformPostUrl': 'http://t'}]}})
    return lama(m, u, **k)
for nasib, st_ in (('published', 'tayang'), ('failed', 'siap')):
    sys.argv = ['x', h, h + '/o.json']
    with M.patch.dict(os.environ, {'ZERNIO_API_KEY': 'x', 'ZERNIO_AKUN': 'warisan17'}), M.patch.object(requests, 'request', req2), M.patch.object(posting.subprocess, 'run'):
        posting.main(); eq((kirim[-1].get('scheduledFor'), kirim[-1].get('timezone'), 'publishNow' in kirim[-1]), ('2027-01-01T19:10:00', 'Asia/Jakarta', False))
        sys.argv = ['x', 'tayang', 'warisan-17/2', h + '/o.json']; jadwal.main(); eq(json.load(open(D + '/status.json'))['part']['warisan-17/2'], {'status': 'tayang', 'tanggal': '2027-01-01', 'tautan': {'tiktok:warisan17': 'scheduled P1'}})
        posting.periksa_jadwal(); eq(json.load(open(D + '/status.json'))['part']['warisan-17/2']['status'], st_)
print('jam tayang OK: dikirim dini hari, terbit 19.10'); shutil.rmtree(D)
