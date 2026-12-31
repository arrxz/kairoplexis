---
description: Membuat skill, ultimate, atau adegan aksi sinematik di Roblox dari video acuan. Mencakup gerak badan, efek 3D dari Blender, kamera, cahaya, dan suara, lalu mengukur hasilnya terhadap acuan. Pakai saat pengguna meminta animasi skill, VFX, SFX, ultimate, atau "buat seperti video ini" untuk game Roblox.
argument-hint: [video acuan, menit, dan nama skill]
---

# Kairoplexis: aksi sinematik Roblox

Permintaan pengguna: $ARGUMENTS

Semua berkas pendukung ada di `.claude/kairoplexis/`, dihitung dari folder proyek ini. Buka langsung dengan jalur lengkap di tabel; pencarian berkas (`Glob`) sering melewati folder tersembunyi `.claude` dan mengira berkasnya tidak ada. Kalau membukanya langsung juga gagal, coba `~/.claude/kairoplexis/`.

| Berkas | Baca atau pakai saat |
|---|---|
| `.claude/kairoplexis/rujukan/kamera-dan-efek.md` | Sebelum menulis efek, kamera, atau cahaya |
| `.claude/kairoplexis/rujukan/gerak-badan.md` | Sebelum membuat pose |
| `.claude/kairoplexis/rujukan/blender.md` | Sebelum membuat bentuk 3D |
| `.claude/kairoplexis/rujukan/suara.md` | Sebelum memilih atau menyusun suara |
| `.claude/kairoplexis/luau/AdeganSinematik.luau` | Garis waktu, kamera, getaran, hitstop, pembatalan |
| `.claude/kairoplexis/luau/PenjagaTekstur.luau` | Tekstur efek terlambat muncul atau putih |
| `.claude/kairoplexis/skrip/lembar.py` | Menjajarkan bingkai video |
| `.claude/kairoplexis/skrip/ukur_gambar.py` | Membandingkan warna, terang, dan gerak dengan acuan |
| `.claude/kairoplexis/skrip/ukur_suara.py` | Membandingkan keras dan nada dengan acuan |
| `.claude/kairoplexis/skrip/ledakan3d.py`, `.claude/kairoplexis/skrip/tekstur_ledakan.py` | Contoh ledakan 3D dari Blender |

## Aturan pokok

1. **Pelajari acuan per bingkai sebelum membuat apa pun.** Menebak dari ingatan hampir selalu salah: panjang adegan, pose, dan arah kamera.
2. **Gerak, efek, kamera, cahaya, dan suara dibuat bersamaan** pada satu garis waktu. Efek bagus dengan kamera diam tetap terasa biasa.
3. **Ambil bahasanya, jangan salin asetnya.** Tempo, susunan, dan warna boleh ditiru. Model, tekstur, musik, dan rekaman dari game acuan tidak boleh dipakai.
4. **Gaya mengikuti acuan pengguna.** Angka dan saran di folder `rujukan/` adalah titik awal dari satu proyek aksi bergaya anime yang gelap. Kalau acuan berkata lain, misalnya cerah, realistis, atau lucu, ikuti acuan.
5. **Ukur, lalu laporkan apa adanya.** Claude tidak bisa mendengar dan hanya melihat gambar diam. Katakan itu. Minta pengguna menilai suara dan kelancaran gerak.
6. **Jangan merusak pekerjaan orang.** Buat cadangan skrip di `ServerStorage` sebelum perubahan besar. Tanya sebelum menghapus.

## Yang harus ada

- Roblox Studio yang tersambung lewat MCP. Sebelum menulis kode, baca panduan Roblox terbaru dari server itu (`list_roblox_skills`, `get_best_practices`).
- Blender 4.x untuk bentuk 3D.
- Python dengan `numpy` dan `opencv-python`, serta `ffmpeg` untuk suara.

Periksa ketiganya di awal. Kalau ada yang kurang, beri tahu pengguna dan lanjutkan bagian yang bisa dikerjakan.

## Langkah kerja

### 1. Pahami permintaan

Pastikan empat hal: video acuan dan menitnya, jenis rig (R15 atau lain), warna dan tema game, serta sudah ada apa di place. Tanya hanya yang tidak bisa dicari sendiri.

### 2. Baca acuan

- Minta file rekaman acuan dari pengguna, atau buka videonya di browser dan maju per bingkai.
- Buat lembar bingkai: tiap 0,1 detik untuk seluruh adegan, lalu tiap 0,03 detik di momen penting (hantaman, ganti kamera, kilat).
- Tulis **garis waktu** ke berkas catatan. Tiap baris: detik, pose badan, kamera (jarak, sudut, kemiringan, zoom), efek, warna latar, suara.
- Tetapkan titik nol yang mudah dikenali, misalnya kilat putih pertama.
- Catat juga yang **tidak ada** di acuan. Kesalahan umum adalah menambah cincin, ledakan, atau garis yang tidak pernah muncul.

Tunjukkan ringkasan garis waktu ke pengguna sebelum lanjut kalau adegannya lebih dari 5 detik.

### 3. Bagi menjadi babak

Bagi adegan menjadi babak pendek, misalnya: pembuka, kilat, pose ditahan, rentetan, hantaman, penutup. Tiap babak punya satu tujuan dan satu warna utama. Kerjakan berurutan, dan buat versi kasar seluruh adegan dulu sebelum memoles satu babak.

### 4. Bangun

Urutan yang paling sedikit bongkar ulang:

1. Garis waktu kosong dengan fungsi pembatalan.
2. Pose kunci badan.
3. Kamera.
4. Bentuk dan efek utama tiap babak.
5. Cahaya, latar, dan warna.
6. Suara.
7. Getaran, hitstop, dan kilat.

### 5. Uji di Play

- Jalankan skill lewat tombol aslinya, rekam layarnya, lalu buat lembar bingkai dengan waktu yang sama seperti acuan.
- Bandingkan berdampingan: siluet dulu, lalu letak karakter di layar, lalu warna, terakhir detail.
- Jalankan `.claude/kairoplexis/skrip/ukur_gambar.py` dan `.claude/kairoplexis/skrip/ukur_suara.py`. Angka menunjukkan bagian yang jauh; mata menentukan perbaikannya.
- Uji juga: pakai dua kali berturut-turut, pakai pertama setelah masuk game, mati di tengah adegan, dan target mati di tengah adegan. Kamera, cahaya, musik, dan kendali harus kembali normal.
- Ukur waktu bingkai. Sasaran di bawah 33 ms pada perangkat paling lemah yang didukung.

### 6. Audit dan perbaiki

Tulis daftar perbedaan dari acuan, dari yang paling terlihat. Tiap butir: detik, seharusnya apa, sekarang apa, perbaikannya. Perbaiki, uji lagi, coret dari daftar. Taksiran kemiripan dalam persen harus disebut sebagai taksiran.

### 7. Lapor

Tutup dengan: apa yang selesai, angka sebelum dan sesudah, apa yang belum diuji (ponsel, dua pemain, pendengaran), dan satu keputusan yang perlu diambil pengguna kalau ada.

## Kesalahan yang paling sering

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Efek terasa seperti stiker | Tidak ada lampu dan pantulan | Tiap ledakan punya lampu dan cahaya lantai berwarna sama |
| Ledakan terasa datar | Semuanya gambar menghadap kamera | Pakai jala 3D dari Blender |
| Hantaman tidak terasa berat | Tidak ada kontras sebelumnya | Beri jeda tepat sebelum hantaman: lebih redup, lebih hening, atau lebih diam |
| Layar terlalu ramai | Semua efek seterang satu sama lain | Satu bentuk utama per momen, sisanya lebih redup |
| Karakter kaku | Semua sendi bergerak dan berhenti bersamaan | Pinggul dulu, lalu dada, lalu tangan |
| Efek pertama tidak muncul | Tekstur belum dimuat ke kartu grafis | `.claude/kairoplexis/luau/PenjagaTekstur.luau` |
| Kamera tersendat | Kurva berhenti di tiap titik kunci | Lengkung yang kecepatannya tersambung |
