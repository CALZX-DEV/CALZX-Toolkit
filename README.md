<div align="center">

# 🧰 CALZX TOOLKIT

**25 tools serbaguna dalam satu menu. Dibuat untuk Termux.**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Platform](https://img.shields.io/badge/Termux-Linux-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

## 📲 Instalasi (Termux)

```bash
pkg update -y && pkg install -y git python
git clone https://github.com/CALZX-DEV/CALZX-Toolkit.git
cd CALZX-Toolkit
bash install.sh
calzx
```

> Setelah install, cukup ketik `calzx` dari mana saja.
> Mode cepat: `calzx qr`, `calzx lagu`, `calzx cuaca` langsung membuka tool-nya.

📖 **Panduan lengkap (install dari awal, buat repo GitHub, cara pakai): [PANDUAN.md](PANDUAN.md)** atau ketik `h` di dalam aplikasi Termux.

## 🧩 Daftar Tools

| Kategori | Tool |
|---|---|
| **Kreator** | QR Code Generator (teks, WiFi, WhatsApp, kontak, email, SMS, GPS), Banner/ASCII Art |
| **Hiburan** | Cari Lagu & Lirik, Downloader Video/Audio, Pembaca Berita RSS |
| **Info** | Cuaca & Jadwal Sholat, Harga Kripto + Alert |
| **Produktivitas** | Catatan Cepat, Pencatat Pengeluaran, Habit Tracker, Pomodoro, Pengingat & Tagihan, Flashcard & Quiz |
| **Keamanan** | Generator Password, Pengunci Folder (AES-256), Cek & Pendekkan Link, Kirim Lokasi Darurat |
| **Jaringan** | Network Tools (IP, ping, DNS, speed test), Bagi File via WiFi + QR, SSH Helper |
| **File & Media** | Auto-Organizer Download, Pembersih File (besar & duplikat), OCR, Konverter Media |
| **Sistem** | Monitor Sistem (baterai, RAM, storage) |

## 📦 Kebutuhan opsional

Semua tool inti jalan hanya dengan Python. Beberapa fitur butuh paket tambahan:

| Fitur | Paket |
|---|---|
| Baterai, notifikasi, getar, clipboard, lokasi | `pkg install termux-api` + aplikasi Termux:API |
| Konverter Media | `pkg install ffmpeg` |
| OCR | `pkg install tesseract` |
| Pengunci Folder | `pkg install openssl-tool` |
| SSH Helper | `pkg install openssh` |
| Downloader | `pip install yt-dlp` |

Fitur online (lagu, lirik, cuaca, sholat, kripto, RSS, speed test) butuh internet dan memakai API publik tanpa API key.

## 📁 Lokasi data

- Hasil file (QR, OCR, media, unduhan): `~/storage/shared/CALZX/` (muncul di galeri)
- Data pribadi (catatan, pengeluaran, dll): `~/.calzx/`

## ➕ Menambah tool sendiri

Buat file baru di folder `tools/`, misalnya `tools/halo.py`:

```python
import core as c

NAME = "Halo Dunia"
CATEGORY = "Sistem"
DESC = "Contoh tool buatan sendiri"

def run():
    c.single(NAME, lambda: c.ok("Halo dari tool saya!"))
```

Tool akan otomatis muncul di menu utama.

## ⚠️ Catatan

- Password Pengunci Folder tidak bisa dipulihkan jika lupa.
- Bagi File via WiFi bisa diakses semua orang di jaringan yang sama selama server hidup.
- Pakai Downloader hanya untuk konten yang kamu berhak unduh.
- Cek Link bersifat heuristik, bukan jaminan keamanan.

## 📜 Lisensi

MIT License © CALZX
