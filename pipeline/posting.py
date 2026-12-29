"""Posting ke semua akun (platform di status.json) yang terhubung di ZERNIO_API_KEY (kecuali akun seri lain di BUKAN).
Variable ZERNIO_AKUN (opsional) membatasi tujuan, mis. "tiktok:akunku". Repo boleh privat: video diunggah langsung ke Zernio.
posting.py cek | posting.py <folder: video.mp4, sampul.png, caption.json> <hasil.json>"""
import json, os, subprocess, sys
import requests
from umum import AKAR, baca, tulis, log
Z = 'https://zernio.com/api/v1'; H = {'Authorization': 'Bearer ' + os.environ.get('ZERNIO_API_KEY', '')}
def api(m, p, **k):
    r = requests.request(m, Z + p, headers=H, timeout=180, **k)
    if r.status_code >= 300: raise RuntimeError(f'Zernio {r.status_code} {p}: {r.text[:400]}')
    return r.json()
def akun():
    r = api('GET', '/accounts'); A = r.get('accounts', r.get('data', r)) if isinstance(r, dict) else r
    return [(a.get('platform', '').lower(), (a.get('username') or '').lstrip('@').lower(), a.get('_id') or a.get('id')) for a in A if isinstance(a, dict)]
BUKAN = ('dimasnarik', 'arsipbumi')   # akun seri lain: tidak pernah dipakai walau ikut terhubung
def dipilih(A):
    boleh = baca(os.path.join(AKAR, 'status.json')).get('platform', ['tiktok'])
    A = [a for a in A if not a[1].replace('.', '').replace('_', '').startswith(BUKAN)]
    mau = [x.strip().lower().replace('@', '') for x in os.environ.get('ZERNIO_AKUN', '').split(',') if x.strip()]
    return [a for a in A if (not mau or any(m == a[1] or m == f'{a[0]}:{a[1]}' for m in mau)) and a[0] in boleh]
def unggah(f, tipe):
    d = api('POST', '/media/presign', json={'filename': os.path.basename(f), 'contentType': tipe, 'size': os.path.getsize(f)}); d = d.get('data', d)
    subprocess.run(['curl', '-sSf', '--retry', '3', '-X', 'PUT', '-H', 'Content-Type: ' + tipe, '-T', f, d['uploadUrl']], check=True); return d['publicUrl']
def tunggu_terbit(idp, r):
    """pantau sampai TikTok selesai memproses (maks 10 menit); gagal membaca status tidak dianggap gagal posting"""
    import time
    for _ in range(int(os.environ.get('MAKS_PANTAU', '40'))):
        q = (r.get('platforms') or [{}])[0]; s = str(q.get('status') or r.get('status') or '').lower()
        if s in ('published', 'failed', 'partial', 'cancelled') or not idp: break
        time.sleep(15)
        try: r = api('GET', f'/posts/{idp}'); r = r.get('post', r)
        except Exception as e: log('status belum terbaca:', str(e)[:160])
    return r
def sekarang():
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)
def waktu_tayang():
    """jam tayang WIB (jam_tayang di status.json). None = terbitkan sekarang (sudah lewat jamnya tapi belum larut, atau diminta langsung)"""
    import datetime
    n = sekarang(); j, m = map(int, baca(os.path.join(AKAR, 'status.json')).get('jam_tayang', '19:10').split(':')); w = n.replace(hour=j, minute=m, second=0, microsecond=0)
    if os.environ.get('LANGSUNG') == 'ya' or w - datetime.timedelta(minutes=5) <= n < w + datetime.timedelta(hours=3): return None
    return w if n < w else w + datetime.timedelta(days=1)
def periksa_jadwal():
    """part yang dijadwalkan: simpan tautannya kalau sudah terbit; kembalikan ke "siap" kalau ditolak"""
    f = os.path.join(AKAR, 'status.json'); st = baca(f); masalah = []
    for i, v in st['part'].items():
        for a, t in (v.get('tautan') or {}).items():
            if not t.startswith('scheduled '): continue
            try: r = api('GET', '/posts/' + t.split()[1]); r = r.get('post', r)
            except Exception as e: log('status', i, 'belum terbaca:', str(e)[:160]); continue
            q = (r.get('platforms') or [{}])[0]; s = str(q.get('status') or r.get('status') or '').lower(); log(i, a, s, q.get('platformPostUrl') or '')
            if s == 'published': v['tautan'][a] = f"published {q.get('platformPostUrl') or ''}".strip()
            if s == 'failed': v['status'] = 'siap'; v['tautan'][a] = 'ditolak'; masalah.append(f"{i} ditolak {a}: {q.get('errorMessage') or q.get('error') or 'tanpa keterangan'}")
    tulis(f, st)
    if masalah: open(os.path.join(AKAR, 'masalah.txt'), 'w').write('\n'.join(masalah))
def terbaru():
    r = api('GET', '/posts?limit=3'); L = r.get('posts', r.get('data', [])) if isinstance(r, dict) else r
    for x in L[:3]:
        for q in x.get('platforms') or [{}]: log('posting:', x.get('createdAt', ''), q.get('platform'), '| status', q.get('status') or x.get('status'), '|', q.get('platformPostUrl') or '-', '|', q.get('errorMessage') or q.get('error') or '', '|', (x.get('content') or '')[:50].replace(chr(10), ' '))
def main():
    if not os.environ.get('ZERNIO_API_KEY'): raise SystemExit('Secret ZERNIO_API_KEY belum diisi')
    if sys.argv[1] == 'periksa_jadwal': return periksa_jadwal()
    A = akun(); D = dipilih(A)
    if sys.argv[1] == 'cek':
        for a in A: log(f'- {a[0]}:{a[1]}', '<- TUJUAN POSTING' if a in D else '(tidak dipakai)')
        if not D: log('Belum ada tujuan. Hubungkan TikTok/Instagram di zernio.com.')
        if len(sys.argv) > 2 and not D: sys.exit(1)
        if len(sys.argv) == 2:
            try: terbaru()
            except Exception as e: log('daftar posting tidak terbaca:', e)
        return
    if not D: raise SystemExit('Tidak ada akun tujuan. Yang terhubung: ' + ', '.join(f'{a[0]}:{a[1]}' for a in A))
    d = sys.argv[1]; W = waktu_tayang(); log('tayang:', W or 'sekarang'); C = baca(d + '/caption.json'); hasil, gagal, ragu = {}, [], []
    try: vid = unggah(d + '/video.mp4', 'video/mp4'); cov = unggah(d + '/sampul.png', 'image/png')
    except Exception as e: log('unggah gagal, belum ada yang diposting:', e); sys.exit(3)
    for p, u, i in D:
        T = {'platform': p, 'accountId': i}; B = {'content': C['youtube' if p == 'youtube' else p][:2200], 'mediaItems': [{'type': 'video', 'url': vid}], 'platforms': [T], **({'scheduledFor': W.strftime('%Y-%m-%dT%H:%M:%S'), 'timezone': 'Asia/Jakarta'} if W else {'publishNow': True})}
        if p == 'youtube': T['platformSpecificData'] = {'title': C['youtube_judul'][:100], 'visibility': 'public', 'madeForKids': False}
        if p == 'instagram': T['platformSpecificData'] = {'instagramThumbnail': cov}
        if p != 'tiktok': B['firstComment'] = C['pertanyaan']
        else: B['content'] = (C['tiktok'] + '\n\n' + C['pertanyaan'])[:2200]; B['tiktokSettings'] = {'privacy_level': os.environ.get('TIKTOK_PRIVACY') or 'PUBLIC_TO_EVERYONE', 'allow_comment': True, 'allow_duet': True, 'allow_stitch': True, 'content_preview_confirmed': True, 'express_consent_given': True, 'video_cover_image_url': cov}
        try:
            r = api('POST', '/posts', json=B); r = r.get('post', r); pid = r.get('_id') or r.get('id')
            if W:
                if not pid: raise requests.ConnectionError('jawaban Zernio tanpa id')   # tidak pasti -> jangan diulang otomatis
                hasil[f'{p}:{u}'] = f'scheduled {pid}'; log(p, u, 'terjadwal', W, '| status', r.get('status')); continue
            r = tunggu_terbit(pid, r); q = (r.get('platforms') or [{}])[0]
            if str(q.get('status') or r.get('status')).lower() == 'failed': raise RuntimeError('ditolak ' + p + ': ' + str(q.get('errorMessage') or q.get('error') or 'tanpa keterangan'))
            hasil[f'{p}:{u}'] = f"{q.get('status') or r.get('status', 'terkirim')} {q.get('platformPostUrl', '')}".strip(); log(p, u, hasil[f'{p}:{u}'])
        except (requests.Timeout, requests.ConnectionError) as e: ragu.append(f'{p}:{u}'); hasil[f'{p}:{u}'] = 'TIDAK PASTI'; log('TIDAK PASTI (koneksi putus, cek manual)', p, u, e)
        except Exception as e: gagal.append(f'{p}:{u}: {e}'); hasil[f'{p}:{u}'] = 'GAGAL'; log('GAGAL', gagal[-1])
    tulis(sys.argv[2], {**hasil, '_tanggal': (W or sekarang()).date().isoformat()})
    if ragu: sys.exit(4)   # mungkin sudah tayang -> jangan diulang otomatis
    if gagal and all(v == 'GAGAL' for v in hasil.values()): sys.exit(3)   # tidak ada yang tayang -> boleh dicoba lagi
    if gagal: open(sys.argv[2] + '.sebagian', 'w').write('\n'.join(gagal))
if __name__ == '__main__': main()
