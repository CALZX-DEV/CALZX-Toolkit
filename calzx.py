#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CALZX TOOLKIT - kumpulan tools serbaguna dalam satu menu (Termux friendly)."""
import os, sys, shutil, pkgutil, importlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as c
import tools

CATEGORY_ORDER = ["Kreator", "Hiburan", "Info", "Produktivitas",
                  "Keamanan", "Jaringan", "File & Media", "Sistem"]


def discover():
    found = []
    for m in pkgutil.iter_modules(tools.__path__):
        try:
            mod = importlib.import_module("tools." + m.name)
            if all(hasattr(mod, a) for a in ("NAME", "CATEGORY", "DESC", "run")):
                found.append(mod)
        except Exception as e:
            print(f"{c.Y}  ! Lewati tools.{m.name}: {e}{c.X}")
    def key(mod):
        cat = mod.CATEGORY
        idx = CATEGORY_ORDER.index(cat) if cat in CATEGORY_ORDER else 99
        return (idx, mod.NAME.lower())
    return sorted(found, key=key)


def launch(mod):
    try:
        mod.run()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        c.err(f"Tool error: {e}")
        c.pause()


def startup_reminders():
    try:
        from tools import reminder
        n = reminder.due_check()
        if n:
            c.pause()
    except Exception:
        pass


def draw(mods):
    c.header()
    cols = shutil.get_terminal_size((40, 20)).columns
    last = None
    for i, m in enumerate(mods, 1):
        if m.CATEGORY != last:
            last = m.CATEGORY
            print(f"\n  {c.M}{c.BOLD}── {last} ──{c.X}")
        room = cols - 8 - len(m.NAME)
        desc = f" {c.D}{m.DESC[:room - 2]}{c.X}" if room > 10 else ""
        print(f"  {c.C}{i:>2}{c.X}. {c.W}{m.NAME}{c.X}{desc}")
    print(f"\n  {c.R} 0{c.X}. {c.W}Keluar{c.X}")
    print(f"{c.D}  Ketik nomor / kata kunci  •  h = bantuan{c.X}\n")


def search(mods, term):
    term = term.lower()
    return [m for m in mods if term in m.NAME.lower() or term in m.DESC.lower()
            or term in m.CATEGORY.lower() or term in m.__name__.lower()]


def main():
    mods = discover()
    if not mods:
        print("Tidak ada tools ditemukan."); return

    # Mode langsung: python calzx.py qr
    if len(sys.argv) > 1:
        hit = search(mods, " ".join(sys.argv[1:]))
        if hit:
            launch(hit[0]); return
        print(f"Tidak ada tool untuk '{' '.join(sys.argv[1:])}'"); return

    startup_reminders()
    while True:
        draw(mods)
        choice = input(f"{c.Y}  ➤ {c.W}Pilih: {c.X}").strip()
        if choice in ("0", "q", "exit", "keluar"):
            print(f"\n{c.G}  Terima kasih sudah memakai CALZX Toolkit! 👋{c.X}\n")
            return
        if choice.lower() in ("h", "help", "bantuan"):
            hit = search(mods, "bantuan")
            if hit: launch(hit[0])
        elif choice.isdigit() and 1 <= int(choice) <= len(mods):
            launch(mods[int(choice) - 1])
        elif choice:
            hit = search(mods, choice)
            if len(hit) == 1:
                launch(hit[0])
            elif hit:
                c.header("Hasil pencarian")
                i = c.pick("Ditemukan beberapa tool", [f"{m.NAME}" for m in hit])
                if i is not None:
                    launch(hit[i])
            else:
                c.err("Tidak ditemukan."); c.pause()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.Y}  Sampai jumpa!{c.X}\n")
