![Kairoplexis](assets/logo.jpg)

# Kairoplexis

Panduan untuk Claude Code: membuat skill, ultimate, dan adegan aksi Roblox dari video acuan. Mencakup gerak badan, efek 3D, kamera, cahaya, dan suara, lalu mengukur hasilnya terhadap acuan.

## Install cepat

Kirim perintah ini ke Claude Code di folder proyek Anda:

```
install this skill https://github.com/arrxz/kairoplexis
```

## Pasang manual

1. Unduh lewat tombol **Code > Download ZIP**, lalu ekstrak.
2. Salin folder `.claude` ke folder proyek Anda. Kalau proyek sudah punya folder `.claude`, gabungkan isinya, jangan menimpa. Di Mac folder ini tersembunyi; tekan `Cmd+Shift+.` untuk menampilkannya.
3. Buka ulang Claude Code di folder proyek itu.

## Pakai

```
/kairoplexis buat ultimate seperti rekaman acuan.mp4 mulai detik 12
```

## Yang diperlukan

- Claude Code
- Roblox Studio yang tersambung ke Claude lewat MCP
- Blender 4.x
- Python: `pip install numpy opencv-python`
- ffmpeg, hanya untuk mengukur suara

## Catatan

- Isinya cara kerja dan alat bantu, bukan ultimate yang sudah jadi.
- Jangan mengubah letak folder di dalam `.claude`; panduan utama mencarinya di sana.
- Pakai video acuan untuk dipelajari saja. Jangan menyalin model, tekstur, musik, atau suara dari game lain.
