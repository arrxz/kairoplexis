# Suara

Claude tidak bisa mendengar. Pilih rekaman dari judul, penerbit, dan pengukuran, lalu minta pengguna mendengarkan. Jangan pernah menulis "suaranya bagus" tanpa itu.

## Prinsip

- **Hantaman terasa besar karena kontras gelap ke terang, bukan karena lebih keras.** Redam suara dengan filter lowpass menjelang hantaman, beri hening sekitar 0,03 detik, lalu buka penuh tepat saat kena.
- Paling banyak empat atau lima bunyi per hantaman: ketukan tajam, badan, sub, dan ekor.
- Rentetan pukulan memakai satu lapisan padat, dan hantaman hanya di momen kunci. Denting bilah di tiap pukulan melelahkan telinga.
- Acak nada sekitar 3% supaya pengulangan tidak terdengar sama.
- Rekaman petir mudah terdengar palsu di adegan energi. Pakai hantaman, ayunan, dan desis.

## Teknis

- Jalur: pemutar, volume, filter lowpass, cabang kering dan gema, limiter, keluaran. Pakai Audio API Roblox yang baru.
- Pisahkan jalur pertarungan dari musik dan suara lain.
- Muat semua pemutar di awal. Membuat pemutar saat dibutuhkan membuat bunyi terlambat.
- Bunyi yang dimulai di tengah rekaman dinaikkan perlahan 0,035 detik supaya tidak ada bunyi klik.
- Batas bawah lowpass sekitar 4.500 Hz untuk peredaman biasa. Lebih rendah terdengar seperti di bawah air.
- Tulis suara adegan sebagai naskah: detik mulai, ID, detik awal rekaman, kecepatan, lama, volume. Pecah naskah di titik hitstop supaya tetap sinkron.
- Fungsi pembatalan harus menghentikan naskah dan membuka kembali filter.

## Bahan

- Cari di Creator Store, utamakan rekaman penerbit resmi yang berlisensi untuk Roblox.
- Jangan memotong suara dari video acuan. Acuan hanya untuk diukur.

## Mengukur

`ukur_suara.py` membandingkan keras dan tiga pita nada per babak. Acuan biasanya berisi musik dan suara karakter, jadi angkanya perkiraan. Selisih 3 dB ke bawah sudah dekat; selisih 6 dB jelas terdengar.
