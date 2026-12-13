# -*- coding: utf-8 -*-
"""CALZX Toolkit - fungsi inti (UI, penyimpanan, jaringan, helper Termux)."""
import os, sys, json, shutil, subprocess, datetime, urllib.request, urllib.parse, urllib.error

VERSION = "2.0.0"
R = "\033[91m"; G = "\033[92m"; Y = "\033[93m"; B = "\033[94m"; M = "\033[95m"
C = "\033[96m"; W = "\033[97m"; D = "\033[90m"; BOLD = "\033[1m"; X = "\033[0m"

HOME = os.path.expanduser("~")
DATA_DIR = os.path.join(HOME, ".calzx")
os.makedirs(DATA_DIR, exist_ok=True)
UA = "CALZX-Toolkit/" + VERSION

LOGO = f"""{C}{BOLD}
  ╔═╗╔═╗╦  ╔═╗═╗ ╦
  ║  ╠═╣║  ╔═╝╔╩╦╝  {W}TOOLKIT{C}
  ╚═╝╩ ╩╩═╝╚═╝╩ ╚═{X} {D}v{VERSION}{X}
"""


# ---------- Lokasi file ----------
def out_dir(sub=""):
    shared = os.path.join(HOME, "storage", "shared")
    base = shared if os.path.isdir(shared) else HOME
    path = os.path.join(base, "CALZX", sub) if sub else os.path.join(base, "CALZX")
    os.makedirs(path, exist_ok=True)
    return path


def load(name, default):
    try:
        with open(os.path.join(DATA_DIR, name), "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, data):
    with open(os.path.join(DATA_DIR, name), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def expand(path):
    return os.path.expanduser(path.strip().strip("'\""))


# ---------- UI ----------
def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header(title=None):
    clear()
    print(LOGO)
    if title:
        print(f"{BOLD}{W}  ▌ {title}{X}\n")


def ok(msg):   print(f"{G}  ✔ {msg}{X}")
def err(msg):  print(f"{R}  ✘ {msg}{X}")
def warn(msg): print(f"{Y}  ! {msg}{X}")
def info(msg): print(f"{C}  • {msg}{X}")
def line():    print(f"{D}  " + "─" * 30 + X)


def ask(prompt, required=True, default=None):
    while True:
        suffix = f" {D}[{default}]{X}" if default not in (None, "") else ""
        val = input(f"{Y}  ➤ {W}{prompt}{suffix}: {X}").strip()
        if not val and default not in (None, ""):
            return str(default)
        if val or not required:
            return val
        err("Tidak boleh kosong.")


def ask_int(prompt, default=None, lo=None, hi=None):
    while True:
        v = ask(prompt, default=default)
        try:
            n = int(v)
        except ValueError:
            err("Harus angka bulat.")
            continue
        if (lo is not None and n < lo) or (hi is not None and n > hi):
            err(f"Harus antara {lo} dan {hi}.")
            continue
        return n


def confirm(prompt, default=False):
    d = "y" if default else "n"
    return ask(prompt + " (y/n)", default=d).lower().startswith("y")


def pause():
    input(f"\n{D}  Tekan Enter untuk lanjut...{X}")


def pick(title, options, back="Kembali"):
    print(f"{BOLD}{W}  {title}{X}\n")
    for i, o in enumerate(options, 1):
        print(f"  {C}{i:>2}{X}. {o}")
    print(f"  {R} 0{X}. {back}\n")
    while True:
        v = input(f"{Y}  ➤ {W}Pilih: {X}").strip()
        if v in ("", "0"):
            return None
        if v.isdigit() and 1 <= int(v) <= len(options):
            return int(v) - 1
        err("Pilihan tidak valid.")


def menu(title, items):
    """items = [(label, fungsi), ...]. Loop sampai user memilih kembali."""
    while True:
        header(title)
        i = pick("Pilih fitur", [l for l, _ in items])
        if i is None:
            return
        header(items[i][0])
        try:
            items[i][1]()
        except KeyboardInterrupt:
            warn("Dibatalkan.")
        except Exception as e:
            net_error(e)
        pause()


def single(title, fn):
    header(title)
    try:
        fn()
    except KeyboardInterrupt:
        warn("Dibatalkan.")
    except Exception as e:
        net_error(e)
    pause()


def net_error(e):
    if isinstance(e, urllib.error.HTTPError):
        err(f"Server membalas error {e.code}.")
    elif isinstance(e, (urllib.error.URLError, TimeoutError, ConnectionError)):
        err("Gagal terhubung. Cek koneksi internet kamu.")
    else:
        err(f"{type(e).__name__}: {e}")


# ---------- Jaringan ----------
def http_get(url, timeout=15, headers=None, data=None):
    h = {"User-Agent": UA}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h, data=data)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def http_json(url, **kw):
    return json.loads(http_get(url, **kw))


def q(s):
    return urllib.parse.quote(str(s), safe="")


# ---------- Helper sistem / Termux ----------
def has(cmd):
    return shutil.which(cmd) is not None


def termux_json(args, timeout=10):
    if not has(args[0]):
        return None
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return json.loads(r.stdout)
    except Exception:
        return None


def notify(title, text):
    if has("termux-notification"):
        subprocess.run(["termux-notification", "--title", title, "--content", text],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def vibrate(ms=600):
    if has("termux-vibrate"):
        subprocess.run(["termux-vibrate", "-d", str(ms)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def clip(text):
    if has("termux-clipboard-set"):
        subprocess.run(["termux-clipboard-set"], input=text.encode())
        return True
    return False


def open_url(url):
    if has("termux-open-url"):
        subprocess.run(["termux-open-url", url])
    else:
        import webbrowser
        webbrowser.open(url)


def need(cmd, hint):
    if has(cmd):
        return True
    err(f"'{cmd}' belum terpasang.")
    info(f"Install: {hint}")
    return False


def rupiah(n):
    return "Rp" + f"{int(n):,}".replace(",", ".")


def show_qr(data, error="m"):
    try:
        import segno
    except ImportError:
        err("Library 'segno' belum terpasang. Jalankan: pip install segno")
        return False
    segno.make(data, error=error).terminal(compact=True, border=2)
    return True
