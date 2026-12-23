"""Pemeriksa episode.json: hanya memakai bahan yang ada di mesin/. Mengembalikan daftar masalah."""
import os, re, sys
from umum import AKAR, baca
def kunci(f, awal):
    s = open(os.path.join(AKAR, 'mesin', f), encoding='utf-8').read(); s = s[s.index(awal) + len(awal):]; d = 0; out = []; i = 0
    while i < len(s):   # nama kunci di tingkat teratas objek
        ch = s[i]
        if ch in '`"': j = s.index(ch, i + 1); i = j + 1; continue
        if ch in '{[(':  d += 1
        elif ch in '}])':
            if d == 0: break
            d -= 1
        elif d == 0:
            m = re.match(r'([a-z_]+):', s[i:])
            if m and (i == 0 or s[i - 1] in ', \n{'): out.append(m.group(1)); i += len(m.group(0)); continue
        i += 1
    return out
BENDA = kunci('benda.js', 'const BENDA={'); LOKASI = kunci('lokasi.js', 'const LOKASI={'); POSE = kunci('adegan.js', 'const POSE={'); EMOSI = kunci('adegan.js', 'const EMO={'); EFEK = kunci('adegan.js', 'const EFEK={')
JENIS = ['lebar', 'sedang', 'dekat', 'sisip']; KAMERA = ['maju', 'mundur', 'geser', 'miring', 'diam']; MUSIK = ['jenaka', 'haru', 'sendu', 'tegang', 'hening']; WAKTU = ['siang', 'sore', 'malam']
RAMBUT = ['acak', 'klimis', 'sisir', 'panjang', 'botak', 'peci', 'hijab']; GAYA = ['kaos', 'kemeja', 'perlente', 'jas', 'gamis', 'celemek']
SUARA = {'pria': ['Puck', 'Fenrir', 'Charon', 'Orus', 'Algenib', 'Enceladus'], 'wanita': ['Kore', 'Leda', 'Aoede', 'Gacrux', 'Sulafat']}
BUNYI = ['jatuh', 'tin', 'ting', 'pop', 'pintu', 'klik', 'klakson', 'petir', 'sting']
def periksa(ep, minkata=80, makskata=135):
    P = []; cek = lambda v, L, nm: v in L or P.append(f'{nm} "{v}" tidak ada; pilih: {", ".join(L)}')
    for k in ('seri', 'part', 'judul', 'narator', 'tokoh', 'shot', 'sampul', 'caption', 'pertanyaan'):
        if not ep.get(k): P.append(f'"{k}" kosong')
    if P: return P
    tk = ep['tokoh']; ep['narator'] in tk or P.append('narator harus id tokoh')
    for i, k in tk.items():
        re.fullmatch('[a-z]+', i) or P.append(f'id tokoh "{i}" harus huruf kecil'); cek(k.get('rambut'), RAMBUT, 'rambut'); cek(k.get('gaya'), GAYA, 'gaya'); cek(k.get('suara'), SUARA['pria'] + SUARA['wanita'], 'suara')
        for w in ('kulit', 'baju', 'celana', 'warna_rambut'): re.fullmatch('#[0-9a-fA-F]{6}', str(k.get(w))) or P.append(f'warna {w} {i} harus #rrggbb')
    def ak(A, nm, mx):
        if len(A) > mx: P.append(f'{nm}: maksimal {mx} aktor')
        for a in A:
            cek(a.get('id'), list(tk) + ['bapak'], nm + ' aktor'); cek(a.get('emosi'), EMOSI, nm + ' emosi'); cek(a.get('pose', 'diam'), POSE, nm + ' pose')
            if a.get('emosi2'): cek(a['emosi2'], EMOSI, nm + ' emosi2')
            if a.get('bawa'): cek(a['bawa'], BENDA, nm + ' bawa')
    kata = 0; 7 <= len(ep['shot']) <= 13 or P.append('jumlah shot harus 7-13')
    for n, s in enumerate(ep['shot'], 1):
        nm = f'shot {n}'; cek(s.get('lokasi'), LOKASI, nm + ' lokasi'); cek(s.get('jenis'), JENIS, nm + ' jenis'); cek(s.get('waktu', 'siang'), WAKTU, nm + ' waktu'); cek(s.get('kamera', 'maju'), KAMERA, nm + ' kamera'); cek(s.get('musik', 'sendu'), MUSIK, nm + ' musik')
        for e in s.get('efek') or []: cek(e, EFEK, nm + ' efek')
        if s.get('bunyi'): cek(s['bunyi'], BUNYI, nm + ' bunyi')
        ak(s.get('aktor') or [], nm, 3 if s.get('jenis') == 'lebar' else 2)
        if s.get('jenis') == 'sisip': cek((s.get('sisip') or {}).get('nama'), BENDA, nm + ' sisip.nama')
        elif not s.get('aktor'): P.append(nm + ': butuh aktor')
        for b in s.get('benda') or []: cek(b.get('nama'), BENDA, nm + ' benda')
        if not s.get('naskah'): P.append(nm + ': naskah kosong')
        for q in s.get('naskah') or []:
            if not (isinstance(q, list) and len(q) == 2 and str(q[1]).strip()): P.append(nm + ': naskah harus [pembicara, teks]'); continue
            cek(q[0], list(tk) + ['narasi'], nm + ' pembicara'); kata += len(q[1].split())
            if re.search(r'\d', q[1]): P.append(nm + ': tulis angka dengan huruf')
            if len(q[1].split()) > 26: P.append(nm + ': teks terlalu panjang (maks 26 kata)')
    minkata <= kata <= makskata or P.append(f'jumlah kata {kata}, harus {minkata}-{makskata}')
    J = ep['sampul'].get('judul') or []; (1 <= len(J) <= 3 and all(len(x) <= 16 for x in J)) or P.append('sampul.judul: 1-3 baris, maks 16 huruf per baris'); ak(ep['sampul'].get('aktor') or [], 'sampul', 2); ep['sampul'].get('aktor') or P.append('sampul butuh aktor')
    for k in ('tiktok', 'instagram', 'youtube_judul', 'youtube'): ep['caption'].get(k) or P.append(f'caption.{k} kosong')
    return P
if __name__ == '__main__':
    x = 0
    for f in sys.argv[1:]: p = periksa(baca(f)); print(f, 'OK' if not p else p); x |= bool(p)
    sys.exit(x)
