"""Musik + efek suara otomatis dari episode.json & timing.json. Musik = 50% (-6 dB) volume suara.  audio.py <episode> <folder_kerja>"""
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
from umum import baca, log
SR = 44100; r = np.random.default_rng(3); tt = lambda d: np.arange(int(d * SR)) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(x, lo=None, hi=None): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos') if lo and hi else butter(2, lo or hi, 'high' if lo else 'low', fs=SR, output='sos'), x)
def put(B, t, x, g=1.):
    i = int(max(0, t) * SR); x = x[:max(0, len(B) - i)]; B[i:i + len(x)] += x * g
def pluck(m, d=.9, b=1.): t = tt(d); f = hz(m); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3.2 + 2.2 * k)) / k ** 1.3 * b ** (k - 1) for k in range(1, 7)) * np.minimum(1, t / .004)
def pad(ms, d): t = tt(d); return sum(np.sin(2 * np.pi * hz(m) * t + .4 * np.sin(2 * np.pi * 4.6 * t)) + .35 * np.sin(2 * np.pi * hz(m) * 2.003 * t) for m in ms) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
CH = {'Am': (45, [57, 60, 64]), 'F': (41, [57, 60, 65]), 'C': (48, [55, 60, 64]), 'E': (40, [56, 59, 64]), 'Dm': (38, [57, 62, 65]), 'G': (43, [55, 59, 62])}
GAYA = {'jenaka': ('CFGC', 136), 'haru': ('Am F C E', 80), 'sendu': ('Am Dm F E', 92)}
def musik(M, a, b, mood):
    if mood == 'hening' or b - a < .3: return
    if mood == 'tegang':
        t = tt(b - a); x = sum(np.sin(2 * np.pi * hz(33 + o) * t * (1 + d)) for o in (0, 7, 12) for d in (0, .003)); put(M, a, x * (.75 + .25 * np.sin(2 * np.pi * .35 * t)) * np.minimum(1, t / .5) * np.minimum(1, (b - a - t) / .35), .07)
        q = a + .05; k = 0; mel = [69, 72, 76, 75, 72, 68]
        while q < b - .3:
            for o in (0, .26): x = tt(.3); put(M, q + o, np.sin(2 * np.pi * (52 * x + 3 * (1 - np.exp(-x * 30)))) * np.exp(-x * 14), .5)
            for j in range(2): put(M, q + .3 + j * .6, pluck(mel[k % 6], 1.1, .4), .16); k += 1
            q += 1.25
        return
    prog, bpm = GAYA.get(mood, GAYA['sendu']); prog = prog.split() if ' ' in prog else list(prog); q = 60 / bpm; t = a; i = 0
    while t < b - .05:
        root, tr = CH[prog[(i // 4) % len(prog)]]; L = min(1, (b - t) / .3)
        if mood == 'jenaka':
            put(M, t, pluck(root if i % 2 == 0 else root + 7, .5), .5 * L)
            for k, n in enumerate((tr[1], tr[2]) if i % 2 else (tr[0] + 12,)): put(M, t + q / 2 * k, pluck(n + 12, .35, .7), .3 * L)
            put(M, t + q / 2, filt(r.standard_normal(int(.05 * SR)), 5000) * np.exp(-tt(.05) * 80), .1)
        else:
            for k, n in enumerate([root + 12, tr[0]] if i % 2 == 0 else [tr[2], tr[1]]): put(M, t + q / 2 * k, pluck(n + 12 * (mood == 'haru'), 1.3, .55), .34 * L)
            if i % 4 == 0: d = min(q * 4 + .4, b - t + .3); d > 1 and put(M, t, pad(tr, d), .055); put(M, t, pluck(root, 1.8, .5), .4 * L)
        t += q; i += 1
def noise(d): return r.standard_normal(int(d * SR))
def bunyi(S, n, t, b=None):
    if n == 'whoosh': x = tt(.38); put(S, t, filt(noise(.38), 400, 2600) * np.sin(np.pi * x / .38) ** 2, .45)
    elif n == 'jatuh': bunyi(S, 'tin', t + .1); x = tt(.35); put(S, t + .1, np.sin(2 * np.pi * (85 * x + 4 * (1 - np.exp(-x * 40)))) * np.exp(-x * 16), .9)
    elif n == 'tin': x = tt(.7); put(S, t, sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((620, 14), (1130, 18), (1890, 24), (2710, 30))) * .4, .7)
    elif n == 'ting': x = tt(1.6); put(S, t, sum(np.sin(2 * np.pi * hz(88) * k * x) * np.exp(-x * (3 + 2 * k)) / k for k in (1, 2.76, 5.4)), .4)
    elif n == 'pop': x = tt(.12); put(S, t, np.sin(2 * np.pi * (420 * x + 1800 * x * x)) * np.exp(-x * 30), .5)
    elif n == 'pintu': x = tt(.9); p = np.cumsum(38 + 40 * x / .9 + 8 * np.sin(x * 21)) / SR; put(S, t, filt(np.sign(np.sin(2 * np.pi * p)) * (np.modf(p)[0] < .25), 500, 2400) * np.sin(np.pi * x / .9) ** .5, .5)
    elif n == 'klik': [put(S, t + d, filt(noise(.04), 1200, 6000) * np.exp(-tt(.04) * 90), .9) for d in (.5, .62, 1.25)]; bunyi(S, 'ting', t + 1.3)
    elif n == 'klakson': [put(S, t + d, sum(np.sign(np.sin(2 * np.pi * f * tt(.22))) for f in (392, 494)) * np.minimum(1, (.22 - tt(.22)) / .04), .16) for d in (2.0, 2.35, 2.7)]
    elif n == 'petir': x = tt(1.8); put(S, t, filt(noise(1.8), None, 260) * np.exp(-x * 2.2), 2.4)
    elif n == 'sting': x = tt(1.4); put(S, t, (np.sin(2 * np.pi * 46 * x) + .6 * np.sin(2 * np.pi * 69.3 * x)) * np.exp(-x * 2.4) + .3 * filt(noise(1.4), None, 500) * np.exp(-x * 5), .8)
    elif n == 'uang':
        for k in range(int((b - t) * 11)): put(S, t + k / 11 + r.uniform(0, .04), filt(noise(.05), 2500) * np.exp(-tt(.05) * 70), .16)
    elif n == 'hujan': d = b - t; x = tt(d); put(S, t, filt(noise(d), 900, 7000) * np.minimum(1, x / .2) * np.minimum(1, (d - x) / .2), .05)
    elif n == 'jangkrik': [put(S, t + a + k * .045, np.sin(2 * np.pi * 4300 * tt(.035)) * np.sin(np.pi * tt(.035) / .035), .2) for a in np.arange(.1, b - t - .2, .5) for k in range(4)]
BUNYI = ['whoosh', 'jatuh', 'tin', 'ting', 'pop', 'pintu', 'klik', 'klakson', 'petir', 'sting']
def main():
    ep, T, d = baca(sys.argv[1]), baca(sys.argv[2] + '/timing.json'), sys.argv[2]; N = int(T['frames'] / 30 * SR)
    V = wavfile.read(d + '/suara.wav')[1].astype(np.float32) / 32768; V = np.pad(V, (0, max(0, N - len(V))))[:N]; M = np.zeros(N + SR * 4); S = np.zeros(N + SR * 4)
    blok = []
    for s, (a, b) in zip(ep['shot'], T['shot']):
        m = s.get('musik', 'sendu')
        if blok and blok[-1][2] == m: blok[-1][1] = b
        else: blok.append([a, b, m])
        if a: bunyi(S, 'whoosh', a - .15)
        if m == 'hening': bunyi(S, 'jangkrik', a, b)
        if s.get('sisip'): bunyi(S, 'pop', a + .05)
        for e in s.get('efek') or []:
            if e in ('uang', 'hujan'): bunyi(S, e, a, b)
            if e == 'kaget': bunyi(S, 'sting', a)
            if e == 'petir': bunyi(S, 'petir', a)
            if e in ('tanya', 'haha'): [bunyi(S, 'pop', a + .2 + k * .22) for k in range(3)]
        if s.get('bunyi') in BUNYI and s['bunyi'] not in (s.get('efek') or []): bunyi(S, s['bunyi'], a + .1)
    for a, b, m in blok: musik(M, a, b, m)
    M, S = M[:N], S[:N]
    def rms(x):
        n = SR // 20; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); e = e[e > .06 * max(1e-9, e.max())]; return np.sqrt((e ** 2).mean()) if len(e) else 1e-9
    v = rms(V); M *= .5 * v / rms(M); S *= .5 * v / rms(S); pk = .7 * np.abs(V).max(); S = pk * np.tanh(S / pk); log('musik %.1f dB terhadap suara' % (20 * np.log10(rms(M) / v)))
    wavfile.write(d + '/campur.wav', SR, (V + (M + S) * np.minimum(1, (N - np.arange(N)) / SR / .25)).astype(np.float32))
if __name__ == '__main__': main()
