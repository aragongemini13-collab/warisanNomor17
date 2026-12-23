"""Pangkas jeda > MAXGAP di part1.wav (kata-kata tidak diubah), buat versi A (kloning) & B (Gemini asli), petakan ulang timing."""
import json, sys, numpy as np
from scipy.io import wavfile
D = sys.argv[1]; O = sys.argv[2]; KEEP = .34
rd = lambda f: (lambda r: (r[0], (r[1].astype(np.float32) / 32768)))(wavfile.read(f))
SR, x = rd(D + '/part1.wav'); T = json.load(open(D + '/timing.json'))
def env(y, n=882): return np.sqrt(np.maximum(np.convolve(y * y, np.ones(n) / n, 'same'), 0))
# versi B: ganti tiap segmen Bayu dengan potongan yang sama dari TTS asli
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/bayu/tts_rapi.wav','-ac','1','-ar',str(SR),'-c:a','pcm_s16le',O+'/_raw.wav'],check=True)
_, by = rd(D + '/bayu.wav'); _, raw = rd(O + '/_raw.wav')
g = np.sqrt((env(by)[env(by) > .02] ** 2).mean()); raw *= .11 / np.sqrt((env(raw)[env(raw) > .02] ** 2).mean())
from scipy.signal import fftconvolve
b = x.copy()
for s in T['segments']:
    if s['who'] != 'bayu': continue
    i0, i1 = int(s['start'] * SR), int(s['end'] * SR); seg = x[i0:i1]
    c = fftconvolve(by, seg[::-1], 'valid'); p = int(np.argmax(c))
    r = raw[p:p + len(seg)].copy(); r = np.pad(r, (0, len(seg) - len(r))); f = 441
    r[:f] *= np.linspace(0, 1, f); r[-f:] *= np.linspace(1, 0, f); b[i0:i1] = r
e = np.maximum(env(x), env(b)); q = e < .008; cuts = []; i = 0; n = len(x)
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        L = (j - i) / SR
        k = .62 if any(abs(s['end'] - i / SR) < .25 and s['scene'] in (3,) and 'kaleng ini' in s['text'] for s in T['segments']) else KEEP
        if L > k and i > 0 and j < n: m = (i + j) // 2; h = int((L - k) * SR / 2); cuts.append((m - h, m + h))
        i = j
    else: i += 1
def cut(y):
    out = []; p = 0; f = 220
    for a, c in cuts:
        s = y[p:a].copy(); s[-f:] *= np.linspace(1, 0, f); s[:f] *= np.linspace(0, 1, f); out.append(s); p = c
    out.append(y[p:]); return np.concatenate(out)
def mp(t): return round(t - sum(max(0, min(c / SR, t) - a / SR) for a, c in cuts), 3)
for nme, y in (('A', x), ('B', b)):
    z = cut(y); z = np.concatenate([z, np.zeros(int(.5 * SR), np.float32)]); wavfile.write(f'{O}/suara_{nme}.wav', SR, (np.clip(z, -.99, .99) * 32767).astype(np.int16))
for s in T['segments']:
    s['words'] = [[mp(max(w[0], s['start'])), mp(min(w[1], s['end']))] if w else None for w in s['words']]; s['start'], s['end'] = mp(s['start']), mp(s['end'])
z = cut(x); T['duration'] = len(z) / SR + .5; h = SR // 30; N = int(np.ceil(T['duration'] * 30)); z = np.pad(z, (0, SR))
T['env'] = [round(float(np.sqrt((z[i * h:(i + 1) * h] ** 2).mean())), 3) for i in range(N)]
json.dump(T, open(O + '/timing.json', 'w'), ensure_ascii=False)
print(T['duration'], N, 'dipangkas', round(sum(c - a for a, c in cuts) / SR, 2))
for s in T['segments']:
    ws = [w for t in s['text'].split() for w in [t]]; print(s['who'], s['scene'], s['start'], s['end'], s['text'][:30], [w[0] if w else None for w in s['words']])
