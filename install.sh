#!/data/data/com.termux/files/usr/bin/bash
# Installer CALZX Toolkit
set -e
cd "$(dirname "$0")"
echo "[*] Menyiapkan CALZX Toolkit..."

if command -v pkg >/dev/null 2>&1; then
    pkg update -y
    pkg install -y python git
fi

pip install -r requirements.txt

read -p "[?] Pasang paket opsional (termux-api, ffmpeg, tesseract, openssl-tool, openssh)? [y/N] " a
if [[ "$a" =~ ^[Yy]$ ]] && command -v pkg >/dev/null 2>&1; then
    pkg install -y termux-api ffmpeg tesseract openssl-tool openssh || true
fi

read -p "[?] Pasang yt-dlp untuk fitur Downloader? [y/N] " b
[[ "$b" =~ ^[Yy]$ ]] && pip install yt-dlp || true

[ -d "$HOME/storage" ] || termux-setup-storage 2>/dev/null || true

# Perintah pintas: ketik 'calzx' dari mana saja
if [ -n "$PREFIX" ] && [ -d "$PREFIX/bin" ]; then
    printf '#!/bin/sh\nexec python "%s/calzx.py" "$@"\n' "$(pwd)" > "$PREFIX/bin/calzx"
    chmod +x "$PREFIX/bin/calzx"
    echo "[✔] Perintah 'calzx' siap dipakai."
fi

echo "[✔] Selesai! Jalankan:  calzx   (atau: python calzx.py)"
