# Bentuk 3D dari Blender

Pakai Blender untuk ledakan, senjata, sayap, dan pecahan. Pakai gambar datar hanya untuk kilau, asap tipis, dan garis cepat.

## Alur

1. Tulis bentuk sebagai skrip Python, jalankan `blender -b -P skrip.py -- <folder keluaran>`. Skrip bisa diulang dan disetel, sedangkan model buatan tangan tidak.
2. Ekspor `.glb`, dan simpan ukuran serta letak tiap bagian ke `.json`.
3. Unggah lewat Open Cloud atau Importer Studio, lalu sisipkan ke `ServerStorage`.
4. Salin tiap `MeshPart` ke folder aset. Ambil letaknya dari `.json`, bukan dari model yang disisipkan.
5. Pasang `SurfaceAppearance` dengan peta warna, logam, kasar, dan nyala.

Coba contoh: `tekstur_ledakan.py` lalu `ledakan3d.py`. Hasilnya bola api 16 tahap yang pecah, mahkota lidah api, pusaran, dan kelopak. Tampilkan `Api0` sampai `Api15` bergantian selama 0,5 - 1 detik sambil dibesarkan. Untuk api pakai `ramp.png`, untuk pusaran dan kelopak pakai `pita.png`.

## Batas dan jebakan

- Paling banyak 20.000 segitiga per jala.
- Jala yang benar-benar datar membuat impor gagal dengan "Unknown Error". Beri sedikit ketebalan.
- Jala hasil impor GLB bisa terputar 180 derajat terhadap sumbu tegak. Periksa satu jala, dan bila perlu tambahkan `CFrame.Angles(0, math.pi, 0)`.
- Simulasi api menghasilkan gumpalan kabur. Bola yang dipahat noise lebih cocok untuk gaya anime. Untuk gaya realistis, coba flipbook.
- Kalau memanggang tekstur dengan OptiX macet, pakai CUDA atau CPU.

## Bentuk mekanis

- Bangun berlapis: rangka gelap, pelat zirah bertumpuk, lalu garis menyala tipis di tepi.
- Beri fungsi yang terbaca: poros, sendi berlapis, piston, kisi.
- Miringkan sedikit tepi pelat dan pudarkan warnanya di sana, supaya tepi menangkap cahaya.
- Semua pelat menyapu ke satu arah. Pelat yang menyebar ke segala arah terlihat seperti bunga.
- Pecah menjadi beberapa jala (bilah, lengan, sendi) dan susun di Studio supaya bisa digerakkan terpisah.
- Periksa di ukuran layar sebenarnya. Sedikit bilah lebar lebih terbaca daripada banyak bilah tipis.
