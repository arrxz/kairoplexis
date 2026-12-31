"""Menjajarkan bingkai video menjadi satu gambar bertanda waktu.
python lembar.py video.mp4 keluar.jpg --mulai 12.4 --lama 5 --langkah 0.1 --kolom 6
"""
import argparse
import cv2
import numpy as np


def bingkai(video, waktu, lebar):
    """Bingkai terdekat untuk tiap waktu (detik, urut naik)."""
    v = cv2.VideoCapture(video)
    if not v.isOpened():
        raise SystemExit(f"Video tidak bisa dibuka: {video}")
    fps = v.get(cv2.CAP_PROP_FPS) or 30
    v.set(cv2.CAP_PROP_POS_MSEC, max(0, waktu[0] - 0.5) * 1000)
    hasil, lalu = [], None
    while len(hasil) < len(waktu):
        t = v.get(cv2.CAP_PROP_POS_MSEC) / 1000
        ada, f = v.read()
        if not ada:
            break
        lalu = cv2.resize(f, (lebar, round(lebar * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA)
        while len(hasil) < len(waktu) and t >= waktu[len(hasil)] - 0.5 / fps:
            hasil.append(lalu.copy())
    if lalu is None:
        raise SystemExit(f"Tidak ada bingkai di detik {waktu[0]:.2f}: {video}")
    if len(hasil) < len(waktu):
        print(f"Peringatan: video habis, {len(waktu) - len(hasil)} bingkai terakhir tidak ada.")
    return hasil


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video")
    p.add_argument("keluar")
    p.add_argument("--mulai", type=float, default=0, help="detik di video yang menjadi waktu nol")
    p.add_argument("--lama", type=float, default=5)
    p.add_argument("--langkah", type=float, default=0.1)
    p.add_argument("--kolom", type=int, default=6)
    p.add_argument("--lebar", type=int, default=1960, help="lebar gambar akhir")
    a = p.parse_args()
    ts = np.arange(0, a.lama, a.langkah)
    isi = bingkai(a.video, list(ts + a.mulai), a.lebar // a.kolom)
    jumlah = len(isi)
    for t, f in zip(ts, isi):
        cv2.putText(f, f"{t:.2f}", (4, 18), 0, 0.6, (0, 0, 0), 4)
        cv2.putText(f, f"{t:.2f}", (4, 18), 0, 0.6, (0, 255, 255), 2)
    while len(isi) % a.kolom:
        isi.append(np.zeros_like(isi[0]))
    baris = [np.hstack(isi[i:i + a.kolom]) for i in range(0, len(isi), a.kolom)]
    if not cv2.imwrite(a.keluar, np.vstack(baris)):
        raise SystemExit(f"Gagal menulis: {a.keluar}")
    print(f"{a.keluar}: {jumlah} bingkai")
