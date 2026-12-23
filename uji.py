"""Uji jadwal & posting tanpa internet: python3 uji.py"""
import datetime, json, os, shutil, subprocess, sys, tempfile, unittest.mock as M
A = os.path.dirname(os.path.abspath(__file__)); D = tempfile.mkdtemp(); 
for x in ('pipeline', 'cerita', 'mesin'): shutil.copytree(f'{A}/{x}', f'{D}/{x}')
json.dump({'jeda_hari': 4, 'cerita': ['warisan-17'], 'part': {}}, open(D + '/status.json', 'w')); sys.path.insert(0, D + '/pipeline')
import jadwal, posting, requests
hari = datetime.date(2026, 12, 24); jadwal.kini = lambda: hari; out = {}; jadwal.keluar = lambda **k: out.update(k)
def pilih(**e):
    out.clear()
    with M.patch.dict(os.environ, {**{k: '' for k in ('GEMINI_API_KEY', 'ZERNIO_API_KEY', 'ZERNIO_AKUN', 'IN_PART', 'IN_MODE')}, **e}): jadwal.pilih()
    return out['aksi'], out['id']
def tandai(s, i): sys.argv = ['x', s, i]; jadwal.main()
K = dict(GEMINI_API_KEY='x', ZERNIO_API_KEY='x', ZERNIO_AKUN='a'); eq = lambda a, b: a == b or sys.exit(f'GAGAL {a} != {b}')
eq(pilih(), ('buat', 'warisan-17/1')); tandai('siap', 'warisan-17/1'); eq(pilih(), ('tunggu', 'warisan-17/1')); eq(pilih(ZERNIO_API_KEY='x'), ('tunggu', 'warisan-17/1')); eq(pilih(**K), ('posting', 'warisan-17/1'))
tandai('mengirim', 'warisan-17/1')
try: pilih(**K); sys.exit('GAGAL: harus berhenti')
except SystemExit as e: assert 'mulai diposting' in str(e)
tandai('tayang', 'warisan-17/1'); tgl = [hari]
for p in range(2, 6):
    i = f'warisan-17/{p}'
    for h in range(1, 5):
        hari += datetime.timedelta(1); a = pilih(**K)
        if h < 3: eq(a, ('tunggu', i))
        elif h == 3: eq(a, ('buat', i)); tandai('siap', i)
        else: eq(a, ('posting', i)); tandai('tayang', i); tgl.append(hari)
eq([(b - a).days for a, b in zip(tgl, tgl[1:])], [4] * 4); print('jadwal OK', *tgl)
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
for mode, kode in (('ok', 0), ('putus', 4), ('tolak', 3)):
    sys.argv = ['x', h, h + '/o.json']
    with M.patch.dict(os.environ, {'ZERNIO_API_KEY': 'x', 'ZERNIO_AKUN': '@warisan17'}), M.patch.object(requests, 'request', req), M.patch.object(posting.subprocess, 'run'):
        try: posting.main(); c = 0
        except SystemExit as e: c = e.code
    eq(c, kode)
eq([x['platforms'][0]['accountId'] for x in kirim], ['2', '3']); print('posting OK (hanya akun yang disebut)'); shutil.rmtree(D)
