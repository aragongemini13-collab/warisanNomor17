"""Suara per tokoh (Gemini TTS) -> satu narasi + timing per kata.  suara.py <episode.json> <folder_kerja> [--palsu]
--palsu = nada uji tanpa Gemini (untuk mengecek gambar & alur)."""
import base64, os, re, subprocess, sys, time
import numpy as np
from scipy.io import wavfile
from umum import baca, tulis, log
SR = 44100; JEDA = .34
API = 'https://generativelanguage.googleapis.com/v1beta'

def baris(ep):
    """[(shot, tokoh_suara, bicara?, teks)]"""
    out = []
    for i, s in enumerate(ep['shot']):
        for w, tx in s['naskah']: out.append((i, ep['narator'] if w == 'narasi' else w, w != 'narasi', tx.strip()))
    return out

def model_tts(key):
    import requests
    ada = []
    try: ada = [m['name'].split('/')[-1] for m in requests.get(API + '/models', params={'key': key, 'pageSize': 200}, timeout=60).json().get('models', []) if 'tts' in m['name']]
    except Exception: pass
    ver = lambda m: tuple(int(x) for x in re.findall(r'\d+', m.split('-tts')[0])[:2])
    ada.sort(key=lambda m: (ver(m), 'flash' in m, 'preview' not in m), reverse=True)
    return list(dict.fromkeys(ada + ['gemini-2.5-flash-preview-tts']))

def gemini_tts(teks, suara, arahan, out):
    import requests
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not key: raise SystemExit('Secret GEMINI_API_KEY belum diisi')
    last = ''
    for coba in range(3):
        for m in model_tts(key):
            r = requests.post(f'{API}/models/{m}:generateContent', params={'key': key}, timeout=600, json={'contents': [{'parts': [{'text': f'Bacakan dengan {arahan}:\n{teks}'}]}],
                'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': suara}}}}})
            if r.status_code != 200: last = f'{m}: {r.status_code} {r.text[:160]}'; log('tts gagal', last); continue
            try: d = r.json()['candidates'][0]['content']['parts'][0]['inlineData']
            except Exception as e: last = f'{m}: {e}'; continue
            pcm = base64.b64decode(d['data']); g = re.search(r'rate=(\d+)', d.get('mimeType', '')); rate = int(g.group(1)) if g else 24000
            if len(pcm) < rate * 2 * len(teks.split()) * .15: last = f'{m}: terlalu pendek'; continue
            x = np.frombuffer(pcm[:len(pcm) // 2 * 2], '<i2'); wavfile.write(out + '.asli.wav', rate, x)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.asli.wav', '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', out], check=True)
            log('tts ok', suara, m); return out
        log('semua model tts gagal, tunggu 65 detik'); time.sleep(65)
    raise SystemExit('Gemini TTS gagal: ' + last)

def edge_tts(teks, who, K, ke, out):
    """cadangan terakhir: suara Edge gratis (lebih datar), nada tiap tokoh dibedakan"""
    from periksa import SUARA
    v = 'id-ID-GadisNeural' if K['suara'] in SUARA['wanita'] else 'id-ID-ArdiNeural'; nada = [0, 22, -18, 12, -10, 30][ke % 6]
    subprocess.run(['edge-tts', '--voice', v, f'--pitch={nada:+d}Hz', '--rate=+6%', '--text', teks, '--write-media', out + '.mp3'], check=True, timeout=300)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.mp3', '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', out], check=True); log('suara cadangan Edge:', who, v, nada); return out

def env(x, n=882):
    s = np.cumsum(np.concatenate([[0], np.pad(x.astype(np.float64), (n // 2, n - n // 2 - 1)) ** 2])); return np.sqrt(np.maximum(s[n:] - s[:-n], 0) / n)[:len(x)]

_model = None
def kata_terdengar(wav):
    global _model
    import align
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(os.environ.get('WHISPER_MODEL', 'medium'), device='cpu', compute_type='int8')
    rec = []
    for sg in _model.transcribe(align.load16k(wav), language='id', word_timestamps=True, vad_filter=False, beam_size=5)[0]:
        for w in sg.words or []:
            p = align.expand(w.word); k = (w.end - w.start) / max(1, len(p)); rec += [(q, w.start + j * k, w.start + (j + 1) * k) for j, q in enumerate(p)]
    return rec

def isi_kosong(tok, a, b):
    """lengkapi kata yang tidak terdeteksi, urut & di dalam [a,b]"""
    n = len(tok); i = 0
    while i < n:
        if tok[i][1] is None:
            j = i
            while j < n and tok[j][1] is None: j += 1
            lo = tok[i - 1][2] if i else a; hi = tok[j][1] if j < n else b; hi = max(hi, lo + .05 * (j - i))
            for k in range(i, j): tok[k][1] = lo + (hi - lo) * (k - i) / (j - i); tok[k][2] = lo + (hi - lo) * (k - i + 1) / (j - i)
            i = j
        else: i += 1
    p = a
    for w in tok: w[1] = round(min(max(w[1], p), b), 3); w[2] = round(min(max(w[2], w[1] + .04), b + .1), 3); p = w[1]
    return tok

def suara_tokoh(ep, who, lines, d, percobaan=0):
    import align
    K = ep['tokoh'][who]; teks = '\n\n'.join(t for _, t in lines); wav = os.path.join(d, f'{who}.wav')
    try:
        if os.environ.get('PAKSA_EDGE') == 'ya': raise SystemExit('uji suara cadangan')
        gemini_tts(teks, K['suara'], K.get('arahan', 'natural'), wav)
    except (Exception, SystemExit) as e:
        if 'ya' not in (os.environ.get('IZIN_EDGE'), os.environ.get('PAKSA_EDGE')): raise
        log('Gemini gagal, pakai cadangan:', e); edge_tts(teks, who, K, list(ep['tokoh']).index(who), wav)
    x = wavfile.read(wav)[1].astype(np.float32) / 32768; e = env(x); x *= .11 / np.sqrt((e[e > .02] ** 2).mean()); e = env(x)
    rec = kata_terdengar(wav); semua = [q for _, t in lines for tok in t.split() for q in align.expand(tok)]
    T = align.fuzzy_align(semua, rec); cocok = sum(h is not None for h in T) / max(1, len(T)); log(who, f'kejelasan {cocok:.0%}:', ' '.join(r[0] for r in rec))
    n = 0; span = []; buruk = cocok < .72
    for i, t in lines:
        k = len([q for tok in t.split() for q in align.expand(tok)]); hit = [h for h in T[n:n + k] if h]
        if not hit: buruk = True; break
        span.append((i, t, hit[0][0], hit[-1][1], T[n:n + k])); n += k
    if buruk:
        if percobaan < 2: log(who, 'kurang jelas, ulangi'); return suara_tokoh(ep, who, lines, d, percobaan + 1)
        raise SystemExit(f'Suara {who} kurang jelas setelah 3 kali')
    aw = max(0, span[0][2] - .3); cuts = []   # buang arahan yang ikut terbaca
    j = slice(int(aw * SR), max(int(aw * SR) + 1, int(span[0][2] * SR))); cuts.append(aw + int(np.argmin(e[j])) / SR)
    for a, b in zip(span, span[1:]): lo, hi = int((a[3] - .1) * SR), int((b[2] + .1) * SR); cuts.append((lo + int(np.argmin(e[lo:max(hi, lo + 1)]))) / SR)
    cuts.append(min(len(x) / SR, span[-1][3] + .7)); out = {}
    for (i, t, _, _, tw), c0, c1 in zip(span, cuts, cuts[1:]):
        y = x[int(c0 * SR):int(c1 * SR)].copy(); q = np.where(e[int(c0 * SR):int(c1 * SR)] > .012)[0]
        if not len(q): raise SystemExit(f'{who}: potongan kosong: {t}')
        a = max(0, q[0] - 1764); b = min(len(y), q[-1] + 5292); y = y[a:b]; f = min(441, len(y) // 4); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        o = c0 + a / SR; tok = []; m = 0
        for w in t.split():
            k = len(align.expand(w)); h = [z for z in tw[m:m + k] if z]; m += k; tok.append([w, h[0][0] - o if h else None, h[-1][1] - o if h else None])
        out[i] = (y, isi_kosong(tok, 0, len(y) / SR))
    return out

def suara_palsu(lines):
    out = {}
    for i, t in lines:
        tok = []; p = .04; bg = []
        for w in t.split():
            d = .07 * max(2, len(re.findall('[aiueo]', w.lower())) * 2); tok.append([w, p, p + d]); bg.append((p, d)); p += d + (.3 if w[-1] in '.!?,' else .03)
        y = np.zeros(int((p + .1) * SR), np.float32)
        for a, d in bg: x = np.arange(int(d * SR)) / SR; k = int(a * SR); y[k:k + len(x)] = .16 * np.sin(2 * np.pi * 180 * x) * np.sin(np.pi * x / d)
        out[i] = (y, tok)
    return out

def main():
    ep = baca(sys.argv[1]); d = sys.argv[2]; palsu = '--palsu' in sys.argv; os.makedirs(d, exist_ok=True)
    B = baris(ep); klip = {}
    for who in dict.fromkeys(b[1] for b in B):
        ln = [(i, b[3]) for i, b in enumerate(B) if b[1] == who]; klip.update(suara_palsu(ln) if palsu else suara_tokoh(ep, who, ln, d))
    mix = [np.zeros(int(.08 * SR), np.float32)]; t = .08; seg = []
    for i, (sh, who, bicara, tx) in enumerate(B):
        y, tok = klip[i]; e = env(y); q = e < .008; pot = []; k = 0
        while k < len(y):   # jeda panjang di dalam kalimat dipangkas, kata tidak diubah
            if q[k]:
                j = k
                while j < len(y) and q[j]: j += 1
                if k > 0 and j < len(y) and (j - k) / SR > JEDA: m = (k + j) // 2; h = int(((j - k) / SR - JEDA) * SR / 2); pot.append((m - h, m + h))
                k = j
            else: k += 1
        mp = lambda s: s - sum(max(0, min(b / SR, s) - a / SR) for a, b in pot); z = []; p = 0
        for a, b in pot: z.append(y[p:a]); p = b
        y = np.concatenate(z + [y[p:]]); akhir = i + 1 == len(B); gap = .9 if akhir else (.14 if B[i + 1][0] == sh else .22)
        seg.append({'who': who if bicara else 'narasi', 'shot': sh, 'text': tx, 'start': round(t, 3), 'end': round(t + len(y) / SR, 3), 'tok': [[w, round(t + mp(a), 3), round(t + mp(b), 3)] for w, a, b in tok]})
        mix += [y, np.zeros(int(gap * SR), np.float32)]; t += (len(y) + int(gap * SR)) / SR
    m = np.concatenate(mix); m *= min(1, .89 / np.abs(m).max()); N = int(np.ceil(len(m) / SR * 30)); m = np.pad(m, (0, int(N / 30 * SR) + 1 - len(m) if N / 30 * SR >= len(m) else 0)); h = SR // 30
    awal = [0 if i == 0 else round(min(s['start'] for s in seg if s['shot'] == i) - .1, 3) for i in range(len(ep['shot']))]; shot = [[a, b] for a, b in zip(awal, awal[1:] + [N / 30])]
    wavfile.write(os.path.join(d, 'suara.wav'), SR, (m * 32767).astype(np.int16)); z = np.pad(m, (0, SR))
    tulis(os.path.join(d, 'timing.json'), {'duration': N / 30, 'frames': N, 'segments': seg, 'shot': shot, 'env': [round(float(np.sqrt((z[i * h:(i + 1) * h] ** 2).mean())), 3) for i in range(N)]})
    log('suara selesai', round(N / 30, 1), 'detik')
if __name__ == '__main__': main()
