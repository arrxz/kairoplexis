"""Membandingkan keras dan nada suara dua rekaman, per babak. Butuh ffmpeg.
python ukur_suara.py acuan.mp4 kita.mp4 --nol-acuan 12.4 --nol-kita 3.1 --babak "kilat:0-1.4,rentetan:2.9-4.4"
Keras dinyatakan relatif terhadap rata-rata adegan, jadi volume rekaman tidak berpengaruh.
"""
import argparse
import subprocess
import numpy as np
from ukur_gambar import baca_babak

LAJU = 44100
PITA = [("sub", 20, 260), ("tengah", 260, 1900), ("tinggi", 1900, 14000)]


def muat(berkas):
    try:
        h = subprocess.run(["ffmpeg", "-v", "error", "-i", berkas, "-vn", "-ac", "1", "-ar", str(LAJU), "-f", "f32le", "-"], capture_output=True)
    except FileNotFoundError:
        raise SystemExit("ffmpeg tidak ditemukan. Pasang dulu, lalu ulangi.")
    if h.returncode or not h.stdout:
        raise SystemExit(f"Suara tidak bisa dibaca dari {berkas}: {h.stderr.decode(errors='replace').strip() or 'tidak ada jalur suara'}")
    return np.frombuffer(h.stdout, np.float32)


def tenaga(x, nol, dari, ke):
    """Daya tiap pita pada satu babak."""
    y = x[max(0, round((nol + dari) * LAJU)):round((nol + ke) * LAJU)]
    if len(y) < 512:
        return None
    s, f = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2, np.fft.rfftfreq(len(y), 1 / LAJU)
    return np.array([s[(f >= a) & (f < b)].sum() for _, a, b in PITA]) / len(y) ** 2


def db(v):
    return 10 * np.log10(v + 1e-15)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("acuan")
    p.add_argument("kita")
    p.add_argument("--nol-acuan", type=float, default=0)
    p.add_argument("--nol-kita", type=float, default=0)
    p.add_argument("--babak", required=True)
    a = p.parse_args()
    babak = baca_babak(a.babak)
    sumber = [(muat(a.acuan), a.nol_acuan), (muat(a.kita), a.nol_kita)]
    isi = [(n, [tenaga(x, nol, d, k) for x, nol in sumber]) for n, d, k in babak]
    for n, t in isi:
        if any(x is None for x in t):
            print(f"{n}: rekaman tidak sampai ke babak ini, dilewati")
    isi = [(n, t) for n, t in isi if all(x is not None for x in t)]
    if not isi:
        raise SystemExit("Tidak ada babak yang bisa dibandingkan.")
    rata = [db(np.mean([t[i].sum() for _, t in isi])) for i in (0, 1)]
    print("acuan/kita dB".ljust(16) + "keras".rjust(12) + "".join(q[0].rjust(12) for q in PITA))
    for n, t in isi:
        keras = [db(t[i].sum()) for i in (0, 1)]
        sel = [f"{keras[0] - rata[0]:.0f}/{keras[1] - rata[1]:.0f}"] + [f"{db(t[0][j]) - keras[0]:.0f}/{db(t[1][j]) - keras[1]:.0f}" for j in range(3)]
        print(n.ljust(16) + "".join(x.rjust(12) for x in sel))
    print("Kolom pita: bagian pita itu dari suara babaknya sendiri.")
