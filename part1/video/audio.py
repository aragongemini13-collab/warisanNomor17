"""Musik + efek suara (sintesis), volume musik = 50% (-6 dB) dari suara. python3 audio.py suara_A.wav mix_A.wav"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 44100; r = np.random.default_rng(3)
V = wavfile.read(sys.argv[1])[1].astype(np.float32) / 32768; DUR = 1652 / 30; N = int(DUR * SR); V = np.pad(V, (0, max(0, N - len(V))))[:N]
M = np.zeros(N + SR * 4); S = np.zeros(N + SR * 4); tt = lambda d: np.arange(int(d * SR)) / SR
def put(B, t, x, g=1): i = int(t * SR); x = x[:len(B) - i]; B[i:i + len(x)] += x * g
def filt(x, lo=None, hi=None): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos') if lo and hi else butter(2, lo or hi, 'high' if lo else 'low', fs=SR, output='sos'), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=.9, b=1.): t = tt(d); f = hz(m); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3.2 + 2.2 * k)) / k ** 1.3 * b ** (k - 1) for k in range(1, 7)) * np.minimum(1, t / .004)
def pad(ms, d): 
    t = tt(d); x = sum(np.sin(2 * np.pi * hz(m) * t + .4 * np.sin(2 * np.pi * 4.6 * t)) + .35 * np.sin(2 * np.pi * hz(m) * 2.003 * t) for m in ms)
    return x * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
CH = {'Am': (45, [57, 60, 64]), 'F': (41, [57, 60, 65]), 'C': (48, [55, 60, 64]), 'E': (40, [56, 59, 64]), 'Dm': (38, [57, 62, 65]), 'G': (43, [55, 59, 62])}
def sect(a, b, prog, bpm, mode):
    q = 60 / bpm; t = a; i = 0
    while t < b - .05:
        root, tr = CH[prog[(i // 4) % len(prog)]]; L = min(1, (b - t) / .3)
        if mode == 'jenaka':
            put(M, t, pluck(root if i % 2 == 0 else root + 7, .5), .5 * L)
            for k, n in enumerate((tr[1], tr[2]) if i % 2 else (tr[0] + 12,)): put(M, t + q / 2 * k, pluck(n + 12, .35, .7), .3 * L)
            nn = filt(r.standard_normal(int(.05 * SR)), 5000) * np.exp(-tt(.05) * 80); put(M, t + q / 2, nn, .1)
        else:
            for k, n in enumerate([root + 12, tr[0], tr[1], tr[2]][:2] if i % 2 == 0 else [tr[2], tr[1]]): put(M, t + q / 2 * k, pluck(n + 12 * (mode == 'haru'), 1.3, .55), .34 * L)
            if i % 4 == 0: d = min(q * 4 + .4, b - t + .3); put(M, t, pad(tr, d), .055); put(M, t, pluck(root, 1.8, .5), .4)
        t += q; i += 1
sect(0, 3.35, ['C', 'F'], 132, 'jenaka'); sect(3.45, 9.5, ['Am', 'F', 'C', 'E'], 84, 'haru'); sect(9.55, 13.35, ['C', 'G'], 138, 'jenaka')
sect(13.4, 19.3, ['Am', 'Dm', 'F', 'E'], 92, 'sendu'); sect(19.35, 22.8, ['C', 'F', 'G'], 138, 'jenaka'); sect(22.85, 24.95, ['E'], 88, 'sendu')
sect(26.65, 31.2, ['C', 'F', 'G', 'C'], 138, 'jenaka')
def drone(a, b, m, g):
    t = tt(b - a); x = sum(np.sin(2 * np.pi * hz(m + o) * t * (1 + d)) for o in (0, 7, 12) for d in (0, .003)); put(M, a, x * (.75 + .25 * np.sin(2 * np.pi * .35 * t)) * np.minimum(1, t / .6) * np.minimum(1, (b - a - t) / .4), g)
drone(31.25, 45.4, 33, .07); drone(49.6, 53.3, 33, .08)
for a, b in ((31.3, 40.3), (49.7, 53.2)):
    t = a
    while t < b:
        for o in (0, .26): x = tt(.3); put(M, t + o, np.sin(2 * np.pi * (52 * x + 3 * (1 - np.exp(-x * 30)))) * np.exp(-x * 14), .55)
        t += 1.25
t = 40.9; 
for k, n in enumerate([69, 72, 76, 81, 76, 72] * 4):
    if t < 45.3: put(M, t, pluck(n, 1.2, .4), .26)
    t += .3
sect(45.45, 49.6, ['Am', 'E'], 120, 'jenaka')
# --- efek ---
def noise(d): return r.standard_normal(int(d * SR))
def whoosh(t, d=.4, g=.5): x = tt(d); put(S, t, filt(noise(d), 400, 2600) * np.sin(np.pi * x / d) ** 2, g)
def thunk(t, g=1, f=85): x = tt(.35); put(S, t, np.sin(2 * np.pi * (f * x + 4 * (1 - np.exp(-x * 40)))) * np.exp(-x * 16) + .25 * filt(noise(.35), 300, 1800) * np.exp(-x * 60), g)
def tinhit(t, g=.5): x = tt(.7); put(S, t, sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((620, 14), (1130, 18), (1890, 24), (2710, 30))) * .4, g)
def ting(t, g=.4, b=88): x = tt(1.6); put(S, t, sum(np.sin(2 * np.pi * hz(b) * k * x) * np.exp(-x * (3 + 2 * k)) / k for k in (1, 2.76, 5.4)), g)
def pop(t, g=.4, f=420): x = tt(.12); put(S, t, np.sin(2 * np.pi * (f * x + 1800 * x * x)) * np.exp(-x * 30), g)
def creak(t, d=.9, g=.35):
    x = tt(d); p = np.cumsum(38 + 40 * x / d + 8 * np.sin(x * 21)) / SR; put(S, t, filt(np.sign(np.sin(2 * np.pi * p)) * (np.modf(p)[0] < .25), 500, 2400) * np.sin(np.pi * x / d) ** .5, g)
def flutter(t, d, g=.18):
    for k in range(int(d * 14)): x = tt(.05); put(S, t + k / 14 + r.uniform(0, .03), filt(noise(.05), 2500) * np.exp(-x * 70), g * r.uniform(.4, 1))
flutter(0, 3.2); whoosh(2.95, .7, .6)
for k in range(3): x = tt(.2); put(S, 4.8 + k * .22, filt(noise(.05), 1500, 5000) * np.exp(-tt(.05) * 60), .3)
whoosh(5.95, .3, .35); [flutter(a, .25, .35) for a in (7.35, 7.75)]
for a in (6.75, 8.5): tinhit(a, .1)
whoosh(9.45, .3, .45); [tinhit(9.75 + i * .29, .16) for i in range(9)]
for i in range(9): x = tt(.09); put(S, 9.9 + i * .39, filt(noise(.09), 700, 2200) * np.exp(-x * 40), .35)
flutter(15.8, .3, .3); whoosh(19.95, .3, .5); thunk(20.18, .8); pop(20.98, .6); ting(21.05, .3, 84); whoosh(20.95, .35, .4)
tinhit(24.02, .8); thunk(24.02, .9)
for a in (25.25, 25.6, 25.95, 26.3):   # jangkrik
    for k in range(4): x = tt(.035); put(S, a + k * .045, np.sin(2 * np.pi * 4300 * x) * np.sin(np.pi * x / .035), .22)
whoosh(26.5, .25, .6); [pop(a, .5, f) for a, f in ((26.75, 380), (27., 470), (27.3, 330), (29.4, 520))]
whoosh(31.15, .25, .5); thunk(32.0, .7, 65); whoosh(32.9, .55, .4)
for k in range(9): x = tt(.03); put(S, 39.65 + k * .085, filt(noise(.03), 1200, 5000), .22)
tinhit(40.45, .9); pop(40.45, .7, 300); whoosh(40.5, .5, .3); tinhit(41.1, .4); thunk(41.1, .4)
ting(41.7, .35, 81); ting(42.3, .35, 88); whoosh(43.5, .9, .4); ting(44.68, .6, 93); thunk(44.68, .9, 55)
for s in (46.2, 47.2, 48.35):
    for k in range(6): x = tt(.05); put(S, s + k * .07, filt(noise(.05), 900, 4500) * np.exp(-x * 60), .45)
    thunk(s + .35, .5, 110); x = tt(.28); put(S, s + .5, np.sign(np.sin(2 * np.pi * 150 * x)) * np.minimum(1, (.28 - x) / .05) * .5, .3)
[pop(a, .4, f) for a, f in ((50., 420), (50.3, 500), (50.6, 560), (50.9, 640))]
creak(52.35, .95, .5); ting(53.42, .5, 96)
x = tt(1.7); put(S, 53.3, (np.sin(2 * np.pi * 46 * x) + .6 * np.sin(2 * np.pi * 69.3 * x) + .3 * np.sin(2 * np.pi * 98 * x)) * np.exp(-x * 2) + .3 * filt(noise(1.7), None, 500) * np.exp(-x * 5), .9)
M, S = M[:N], S[:N]
def rms(x, th=.012):
    n = SR // 20; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); e = e[e > th * max(1e-9, e.max() / .2)]; return np.sqrt((e ** 2).mean())
v = rms(V); M *= .5 * v / rms(M); S *= .5 * v / rms(S); pk = .7 * np.abs(V).max(); S = pk * np.tanh(S / pk)
db = lambda a: 20 * np.log10(a / v); print('musik %.1f dB, efek %.1f dB thd suara' % (db(rms(M)), db(rms(S))))
e = np.minimum(1, (DUR - np.arange(N) / SR) / .25); X = (V + (M + S) * e)
wavfile.write(sys.argv[2], SR, X.astype(np.float32))
