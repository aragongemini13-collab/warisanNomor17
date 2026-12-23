import json, os, re, subprocess, sys
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def log(*a): print('[warisan]', *a, flush=True)
def baca(p): return json.load(open(p, encoding='utf-8'))
def tulis(p, d): os.makedirs(os.path.dirname(p) or '.', exist_ok=True); json.dump(d, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
def jalan(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: raise SystemExit(f'gagal ({r.returncode}): {" ".join(map(str, cmd))[:300]}')
    return r
def folder(idp): s, p = idp.split('/'); return os.path.join(AKAR, 'cerita', s, f'part-{p}')
