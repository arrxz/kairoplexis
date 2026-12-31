"""Membandingkan rekaman kita dengan video acuan, per babak.
python ukur_gambar.py acuan.mp4 kita.mp4 --nol-acuan 12.4 --nol-kita 3.1 --babak "kilat:0-1.4,rentetan:2.9-4.4"
Potong tampilan game yang mengganggu dengan --potong kiri,atas,kanan,bawah (0 sampai 1).
"""
import argparse
import numpy as np
from lembar import bingkai

UKURAN = ["terang", "jenuh%", "merah%", "biru%", "silau%", "gerak"]


def ukur(video, nol, waktu, potong):
    ts = sorted([nol + t for t in waktu] + [nol + t + 1 / 30 for t in waktu])
    semua = dict(zip(ts, bingkai(video, ts, 480)))
    kiri, atas, kanan, bawah = potong
    baris = []
    for t in waktu:
        dua = [semua.get(nol + t), semua.get(nol + t + 1 / 30)]
        if dua[0] is None or dua[1] is None:
            baris.append([np.nan] * 6)
            continue
        h, w = dua[0].shape[:2]
        x, y = (f[int(atas * h):int(bawah * h), int(kiri * w):int(kanan * w)].astype(float) for f in dua)
        b, g, r = x[..., 0], x[..., 1], x[..., 2]
        cerah, mx, mn = 0.114 * b + 0.587 * g + 0.299 * r, x.max(2), x.min(2)
        baris.append([
            cerah.mean(),
            np.where(mx > 12, (mx - mn) / np.maximum(mx, 1), 0).mean() * 100,
            ((mx > 40) & (r > 1.5 * b) & (r > 1.4 * g)).mean() * 100,
            ((mx > 40) & (b > 1.15 * r)).mean() * 100,
            (cerah > 200).mean() * 100,
            np.abs(x - y).mean(),
        ])
    return np.array(baris)


def baca_babak(teks):
    hasil = []
    for bagian in teks.split(","):
        nama, _, rentang = bagian.partition(":")
        a, _, b = rentang.partition("-")
        hasil.append((nama.strip(), float(a), float(b)))
    return hasil


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("acuan")
    p.add_argument("kita")
    p.add_argument("--nol-acuan", type=float, default=0)
    p.add_argument("--nol-kita", type=float, default=0)
    p.add_argument("--babak", required=True)
    p.add_argument("--langkah", type=float, default=0.15)
    p.add_argument("--potong", default="0,0,1,1")
    a = p.parse_args()
    babak = baca_babak(a.babak)
    potong = [float(x) for x in a.potong.split(",")]
    waktu = np.arange(min(b[1] for b in babak), max(b[2] for b in babak), a.langkah)
    A, K = ukur(a.acuan, a.nol_acuan, waktu, potong), ukur(a.kita, a.nol_kita, waktu, potong)
    sah = ~(np.isnan(A).any(1) | np.isnan(K).any(1))
    print("acuan/kita".ljust(14) + "".join(u.rjust(12) for u in UKURAN))
    for nama, dari, ke in babak:
        m = sah & (waktu >= dari) & (waktu < ke)
        if not m.any():
            print(nama.ljust(14) + "  tidak ada bingkai (babak lebih pendek dari --langkah, atau video habis)")
            continue
        print(nama.ljust(14) + "".join(f"{x:.0f}/{y:.0f}".rjust(12) for x, y in zip(A[m].mean(0), K[m].mean(0))))
    if sah.sum() > 2:
        with np.errstate(all="ignore"):
            print("korelasi".ljust(14) + "".join(f"{np.corrcoef(A[sah, i], K[sah, i])[0, 1]:.2f}".rjust(12) for i in range(6)))
