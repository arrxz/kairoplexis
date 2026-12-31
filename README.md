![Kairoplexis](assets/logo.jpg)

# Kairoplexis

**English** | [Bahasa Indonesia](#bahasa-indonesia)

A Claude Code guide for creating Roblox skills, ultimates, and action scenes from reference videos. Covers body animation, 3D effects, camera, lighting, and audio, then measures the result against the reference.

## Quick Install

Send this prompt to Claude Code in your project folder:

```
install this skill https://github.com/arrxz/kairoplexis
```

## Manual Install

1. Download via **Code > Download ZIP**, then extract.
2. Copy the `.claude` folder into your project folder. If your project already has a `.claude` folder, merge its contents instead of overwriting. On Mac this folder is hidden; press `Cmd+Shift+.` to show it.
3. Restart Claude Code in that project folder.

## Usage

```
/kairoplexis create an ultimate like reference.mp4 starting at 12s
```

## Requirements

- Claude Code
- Roblox Studio connected to Claude via MCP
- Blender 4.x
- Python: `pip install numpy opencv-python`
- ffmpeg, only for measuring audio

## Notes

- Contains workflows and helper tools, not ready-made ultimates.
- Do not change the folder layout inside `.claude`; the main guide looks for files there.
- Use reference videos for study only. Do not copy models, textures, music, or sounds from other games.

---

## Bahasa Indonesia

Panduan untuk Claude Code: membuat skill, ultimate, dan adegan aksi Roblox dari video acuan. Mencakup gerak badan, efek 3D, kamera, cahaya, dan suara, lalu mengukur hasilnya terhadap acuan.

### Install cepat

Kirim perintah ini ke Claude Code di folder proyek Anda:

```
install this skill https://github.com/arrxz/kairoplexis
```

### Pasang manual

1. Unduh lewat tombol **Code > Download ZIP**, lalu ekstrak.
2. Salin folder `.claude` ke folder proyek Anda. Kalau proyek sudah punya folder `.claude`, gabungkan isinya, jangan menimpa. Di Mac folder ini tersembunyi; tekan `Cmd+Shift+.` untuk menampilkannya.
3. Buka ulang Claude Code di folder proyek itu.

### Pakai

```
/kairoplexis buat ultimate seperti rekaman acuan.mp4 mulai detik 12
```

### Yang diperlukan

- Claude Code
- Roblox Studio yang tersambung ke Claude lewat MCP
- Blender 4.x
- Python: `pip install numpy opencv-python`
- ffmpeg, hanya untuk mengukur suara

### Catatan

- Isinya cara kerja dan alat bantu, bukan ultimate yang sudah jadi.
- Jangan mengubah letak folder di dalam `.claude`; panduan utama mencarinya di sana.
- Pakai video acuan untuk dipelajari saja. Jangan menyalin model, tekstur, musik, atau suara dari game lain.
