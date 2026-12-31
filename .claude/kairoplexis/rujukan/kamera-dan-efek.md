# Kamera, efek, dan cahaya

Bagian teknis berlaku untuk gaya apa pun. Bagian Prinsip dan lama hitstop hanya titik awal; ikuti acuan pengguna bila berbeda.

## Prinsip

- Serangan biasa: efek singkat, dunia tidak digelapkan, karakter selalu terlihat.
- Skill: kamera bergerak, hitstop lebih panjang, dan dunia berubah sesuai acuan, misalnya menggelap.
- Ambil satu warna utama dari acuan dan pisahkan jelas dari latarnya. Simpan warna kedua untuk momen tertentu saja.
- Terang yang berlangsung lama kehilangan kekuatannya. Beri jeda yang lebih redup sebelum tiap puncak.

## Kamera

- Atur sudut ketinggian, jarak, tinggi sasaran, putaran, kemiringan, dan zoom secara terpisah.
- Pakai lengkung Hermite monoton antar titik kunci. Kurva yang berhenti di tiap titik kunci membuat kamera tersendat.
- Ganti sudut dengan potongan tegas tepat di kilat atau hantaman, bukan di tengah gerakan.
- Pendekkan jarak kalau ada benda yang menghalangi, dan haluskan perubahannya.
- Getaran terdiri dari hentakan pegas yang arahnya jelas dan derau halus yang lebih kecil.
- Skrip kamera Roblox melanjutkan dari CFrame terakhir. Batalkan getaran sebelum skrip itu berjalan lagi, kalau tidak kamera perlahan jatuh ke lantai.
- Atur `Camera.Focus` ke dekat adegan. Tanpa itu benda di panggung yang jauh bisa tidak digambar.

## Hitstop

- Perlambat animasi, efek, dan partikel bersama. Getaran kamera tetap berjalan normal.
- Pukulan biasa sekitar 0,04 - 0,07 detik, penutup combo dan ultimate sekitar 0,1 - 0,15 detik.

## Pengganti shader

Roblox tidak menerima shader buatan sendiri.

| Shader | Pengganti |
|---|---|
| Dissolve | Beberapa `SurfaceAppearance` dengan ambang noise berbeda, ditukar bergantian |
| Fresnel | Klon badan sedikit lebih besar bermaterial `ForceField` |
| Bayangan gerak | Klon bagian badan yang memudar |
| Pecahan warna | Dua siluet merah dan sian yang digeser selama 0,1 detik |
| Layar terbalik hitam-putih | `ColorCorrectionEffect` selama satu atau dua bingkai |
| Langit khusus | Kubus gambar di sekitar kamera. `Sky` baru muncul setelah hampir satu detik |

Distorsi kaca tidak disarankan: pembiasannya lemah dan material `Glass` menyembunyikan benda tembus pandang di belakangnya.

## Cahaya

- Tiap ledakan punya lampu titik dengan kurva terang dan kurva warna, ditambah cahaya lembut di lantai.
- Lampu kuat membuat jala berwarna terang menjadi putih polos. Gelapkan warna dasarnya, lalu andalkan peta nyala.
- Nyala `SurfaceAppearance` ikut mengecil bila `Color` digelapkan. Naikkan `EmissiveStrength` untuk mengimbangi.
- Neon menggeser emas menjadi lemon. Pakai oranye yang lebih tua.
- Jangan melepas `Atmosphere` di tengah adegan; saat dipasang lagi muncul kabut kelabu. Turunkan kerapatannya saja.
- Jumlah saturasi semua filter warna tidak boleh di bawah -1. Lewat dari itu warna terbalik.

## Tekstur

- Roblox memuat gambar ke kartu grafis saat pertama kali digambar (terukur sekitar 0,7 detik) dan membuangnya setelah belasan detik tidak dipakai. `PreloadAsync` saja tidak cukup.
- Benda yang terus digambar sekecil mungkin menjaga teksturnya. Biayanya memori, jadi ukur di ponsel.
- Tekstur `SurfaceAppearance` tidak bisa diganti skrip saat main. Siapkan semua variannya, lalu kloning.
- Panjang `Beam` mengikuti sumbu tegak gambar.
- Benda tembus pandang diurutkan menurut jarak pusatnya. Panel besar yang tergambar di atas efek harus dipecah menjadi panel lebih kecil.

## Membatalkan adegan

Satu fungsi harus bisa menghentikan semuanya kapan saja dan mengembalikan kamera, zoom, cahaya, kabut, musik, visibilitas musuh, dan kendali pemain. Panggil saat karakter mati, respawn, atau skill dipotong. Simpan nilai asli sebelum mengubah `Lighting`.

## Server

- Efek dan kamera berjalan di client. Damage, cooldown, dan energi ditentukan server.
- Server harus menolak serangan lain selama ultimate, dan memeriksa jarak target sendiri.
- Babak yang mengganti dunia (angkasa, layar gelap) hanya tampil di layar pemakai skill. Pemain lain melihat versi arenanya.
