"""Bikin satu part sampai jadi: suara -> gambar -> musik -> video + sampul + caption.  buat.py warisan-17/2 [--palsu]
Hasil di hasil/: video.mp4, sampul.png, caption.json"""
import glob, os, re, shutil, subprocess, sys
from umum import AKAR, baca, tulis, jalan, log, folder
def ukur(f, extra=''):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', extra + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+)', o)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', o)[-1])
def main():
    idp = sys.argv[1]; palsu = '--palsu' in sys.argv; epf = os.path.join(folder(idp), 'episode.json'); ep = baca(epf); w = os.path.join(AKAR, 'kerja'); h = os.path.join(AKAR, 'hasil')
    for x in (w, h): shutil.rmtree(x, ignore_errors=True); os.makedirs(x)
    py = sys.executable; P = lambda n: os.path.join(AKAR, 'pipeline', n)
    if not ep['shot']:   # Part 1: film khusus, suara sudah ada
        v = os.path.join(AKAR, 'part1', 'video'); shutil.copy(v + '/timing.json', w); jalan([py, v + '/audio.py', v + '/suara_B.wav', w + '/campur.wav']); html, epx = v + '/film.html', '-'
    else:
        jalan([py, P('suara.py'), epf, w] + (['--palsu'] if palsu else [])); jalan([py, P('audio.py'), epf, w]); html, epx = AKAR + '/mesin/mesin.html', epf
    T = baca(w + '/timing.json'); N = T['frames']; det = N / 30
    if not 20 <= det <= 100: raise SystemExit(f'durasi aneh: {det:.0f} detik')
    R = ['node', AKAR + '/mesin/render.mjs']; j = max(2, min(4, os.cpu_count() or 2)); b = [N * k // j for k in range(j + 1)]
    ps = [subprocess.Popen(R + [html, epx, w + '/timing.json', w + '/fr', f'{b[k]}-{b[k + 1] - 1}']) for k in range(j)]
    if any(p.wait() for p in ps) or len(glob.glob(w + '/fr/*.jpg')) != N: raise SystemExit('render gagal')
    jalan(R + [AKAR + '/mesin/mesin.html', epf, w + '/timing.json', h, 'sampul'])
    g = -14 - ukur(w + '/campur.wav')[0]
    lim = .78
    for _ in range(3):
        jalan(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', w + '/fr/f%04d.jpg', '-i', w + '/campur.wav', '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit={lim}:level=false,aresample=48000', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', h + '/video.mp4'])
        I, pk = ukur(h + '/video.mp4'); log(f'volume {I} LUFS, puncak {pk} dBFS')
        if pk <= -.8: break
        lim *= .85
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', h + '/video.mp4', '-vf', 'blackdetect=d=0.2', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    if 'black_start' in o: raise SystemExit('ada bagian layar hitam')
    tulis(h + '/caption.json', {'judul': f"{ep['seri']} - Part {ep['part']}: {ep['judul']}", 'pertanyaan': ep['pertanyaan'], **ep['caption']}); log('jadi', idp, round(det, 1), 'detik', os.path.getsize(h + '/video.mp4') // 1024, 'KB')
if __name__ == '__main__': main()
