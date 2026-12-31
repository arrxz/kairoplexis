# Gerak badan

Pedoman pose di bawah cocok untuk aksi cepat dan dramatis. Pose dan tempo dari acuan pengguna tetap didahulukan.

## Pose

- Pinggul rendah, kuda-kuda lebar, badan condong ke arah serangan.
- Ancang-ancang memutar dada jauh berlawanan arah pukulan.
- Lengan bebas terentang sebagai penyeimbang. Lengan yang menggantung lurus membuat karakter terlihat konyol.
- Periksa siluetnya: pose harus terbaca walau badan dihitamkan.
- Pose yang ditahan tetap bergerak kecil. Badan yang benar-benar diam terlihat seperti patung.

## Tempo

- Urutan gerak: kepala, pinggul, dada, lalu tangan. Selisihnya beberapa ratus milidetik di gerakan besar dan jauh lebih kecil di pukulan cepat.
- Pukulan: ancang-ancang lambat, ayunan 2 - 4 bingkai, lalu berhenti mendadak dengan sedikit ayunan sisa.
- Ayunan sisa mulai tepat di pose kunci, supaya waktu kena tidak bergeser.

## Teknik R15

- Tulis pose kunci sebagai angka di ModuleScript, lalu bangun `KeyframeSequence` 60 fps dari sana. Pose jadi mudah diubah lewat skrip.
- Hitung telapak kaki dengan IK di tiap bingkai. Menghaluskan sudut sendi kaki membuat telapak bergeser di lantai; yang dihaluskan harus letak telapaknya.
- Putaran antar dua pose kunci harus di bawah 180 derajat. Lebih dari itu badan berputar ke arah sebaliknya.
- `ToAxisAngle` tidak stabil di dekat 180 derajat. Ambil kuaternion langsung dari matriks.
- Avatar baru memakai `AnimationConstraint`, bukan `Motor6D`. Cari sendi dengan cara yang menerima keduanya.
- `KeyframeSequence` yang belum diunggah hanya berjalan di Studio. Unggah animasinya sebelum rilis, kalau tidak pose hilang di game asli.
- Uji dengan avatar berproporsi lain.
