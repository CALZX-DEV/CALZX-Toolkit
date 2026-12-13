# 📖 Panduan CALZX Toolkit

Panduan ini juga tersedia di dalam aplikasi: ketik `h` di menu utama.

## Pasang dari awal (Termux)

### Langkah 1: Install Termux

- Jangan pakai Termux dari Play Store (sudah usang).
- Buka f-droid.org di browser HP, unduh dan install aplikasi F-Droid.
- Di F-Droid cari "Termux", lalu install. Alternatif: github.com/termux/termux-app/releases
- Opsional: install "Termux:API" dari sumber yang SAMA dengan Termux (untuk notifikasi, baterai, clipboard, lokasi).

### Langkah 2: Update dan paket dasar

Buka Termux, lalu ketik:  
```bash
pkg update -y && pkg upgrade -y
pkg install -y git python unzip
```

> ⚠️ Jika ada pertanyaan Y/n, ketik y lalu Enter.

### Langkah 3: Izin penyimpanan

```bash
termux-setup-storage
```

Tekan Izinkan. Folder ~/storage/shared adalah memori internal HP.  

### Langkah 4: Ambil toolkit

Cara A, dari GitHub (setelah repo kamu jadi):  
```bash
git clone https://github.com/CALZX-DEV/CALZX-Toolkit.git
```

Cara B, dari file zip di folder Download:  
```bash
cd ~/storage/shared/Download
unzip CALZX-Toolkit.zip -d ~/
```

### Langkah 5: Install

```bash
cd ~/CALZX-Toolkit
bash install.sh
```

Jawab pertanyaan installer: ketik y untuk paket opsional dan yt-dlp jika mau fitur lengkap.  

### Langkah 6: Jalankan

```bash
calzx
```

Jika 'calzx' tidak dikenali:  
```bash
python calzx.py
```


## Buat akun & repository GitHub

### Langkah 1: Buat akun GitHub

- Buka github.com di browser, tekan Sign up.
- Isi email, password, dan username. INGAT username ini.
- Verifikasi email dengan kode yang dikirim GitHub.

### Langkah 2: Buat repository baru

1. Login, lalu buka github.com/new (atau tekan ikon + di kanan atas, pilih New repository).
2. Repository name: CALZX-Toolkit
3. Description (opsional): Toolkit serbaguna untuk Termux
4. Pilih Public (semua orang bisa lihat dan clone) atau Private.
5. JANGAN centang "Add a README file", ".gitignore", atau "license". Project kita sudah punya semuanya.
6. Tekan Create repository.
7. Salin alamat repo, bentuknya:
   https://github.com/CALZX-DEV/CALZX-Toolkit.git
> ⚠️ Repo Private: clone dan push tetap butuh login/token.


## Atur git di Termux

### Atur identitas (sekali saja)

Pakai email yang sama dengan akun GitHub:  
```bash
git config --global user.name "NamaKamu"
git config --global user.email "emailkamu@contoh.com"
git config --global init.defaultBranch main
```

### Cek identitas tersimpan

```bash
git config --global --list
```


## Buat token login GitHub

GitHub TIDAK menerima password akun saat git push. Pakai Personal Access Token (seperti password khusus).  

### Cara A: Token manual

1. Di github.com tekan foto profil, lalu Settings.
2. Gulir ke bawah menu kiri, pilih Developer settings.
3. Personal access tokens, lalu Tokens (classic).
4. Generate new token, lalu Generate new token (classic).
5. Note: termux. Expiration: pilih sesuai kebutuhan, misal 90 days.
6. Centang scope: repo
7. Generate token, lalu SALIN token (awalan ghp_).
> ⚠️ Token hanya tampil sekali. Jangan dibagikan dan jangan disimpan di file dalam repo.

### Cara B: GitHub CLI (lebih gampang)

```bash
pkg install -y gh
gh auth login
```

Pilih: GitHub.com, HTTPS, Yes (autentikasi git), Login with a web browser.  
Salin kode 8 karakter yang muncul, buka github.com/login/device di browser, masukkan kode, lalu Authorize.  

## Upload (push) project ke GitHub

### Perintah lengkap

```bash
cd ~/CALZX-Toolkit
git init
git add .
git commit -m "CALZX Toolkit v2.0"
git branch -M main
git remote add origin https://github.com/CALZX-DEV/CALZX-Toolkit.git
git push -u origin main
```

### Saat diminta login (Cara A token)

- Username: username GitHub kamu
- Password: tempel TOKEN (bukan password akun)
- Teks tidak terlihat saat ditempel, itu normal. Untuk paste di Termux: tekan lama layar, pilih Paste.
Jika memakai gh (Cara B), tidak ada pertanyaan login.  

### Simpan login supaya tidak ditanya lagi (opsional)

```bash
git config --global credential.helper store
```

> ⚠️ Ini menyimpan token sebagai teks biasa di HP.

### Cek hasil

Buka halaman repo di browser, semua file sudah muncul.  

## Update repo setelah mengedit

### Kirim perubahan ke GitHub

```bash
cd ~/CALZX-Toolkit
git status
git add .
git commit -m "Tambah fitur baru"
git push
```

### Ambil update dari GitHub

```bash
git pull
```


## Clone & install di HP lain

```bash
pkg update -y
pkg install -y git python
termux-setup-storage
git clone https://github.com/CALZX-DEV/CALZX-Toolkit.git
cd CALZX-Toolkit
bash install.sh
calzx
```


## Cara pakai menu

### Dasar

- Ketik NOMOR tool lalu Enter.
- Atau ketik KATA KUNCI (qr, lagu, cuaca, sholat) lalu Enter.
- 0 atau Enter kosong = kembali / keluar.
- Ctrl+C = batalkan proses. Di Termux: tombol CTRL di baris atas keyboard, lalu C.
- Nilai di dalam [kurung] adalah bawaan, tekan Enter untuk memakainya.
- h = buka bantuan ini.

### Mode cepat (tanpa menu)

```bash
calzx qr
calzx lagu
calzx cuaca
```

### Lokasi file

- Hasil (QR, OCR, media, unduhan): ~/storage/shared/CALZX/
- Data pribadi (catatan, pengeluaran, dll): ~/.calzx/

## Update & hapus toolkit

### Update toolkit

```bash
cd ~/CALZX-Toolkit
git pull
```

### Hapus toolkit

```bash
rm -f $PREFIX/bin/calzx
rm -rf ~/CALZX-Toolkit
```

Hapus juga data pribadi (catatan, pengeluaran, dll) jika yakin:  
```bash
rm -rf ~/.calzx
```


## Masalah umum

### calzx: command not found

```bash
cd ~/CALZX-Toolkit && bash install.sh
```

Atau jalankan: python calzx.py  

### No module named segno

```bash
pip install -r requirements.txt
```

### git: Authentication failed

Pakai TOKEN sebagai password, bukan password akun GitHub. Lihat bagian token.  

### remote origin already exists

```bash
git remote set-url origin https://github.com/CALZX-DEV/CALZX-Toolkit.git
```

### failed to push some refs

Biasanya repo di GitHub sudah punya README. Gabungkan dulu:  
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### File tidak muncul di galeri

```bash
termux-setup-storage
```

### Baterai / notifikasi / clipboard tidak jalan

```bash
pkg install termux-api
```

Lalu pasang aplikasi Termux:API.  

### ffmpeg / tesseract / openssl tidak ada

```bash
pkg install ffmpeg tesseract openssl-tool
```

