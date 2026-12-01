#!/usr/bin/env python3
"""
Regola l'overscan del Raspberry Pi (driver KMS, Trixie/Bookworm) con le frecce.

Come funziona: scrive i margini nel parametro video=... di cmdline.txt.
I margini si applicano solo al riavvio.

Uso:  sudo python3 overscan_tool.py

Tasti:
  Freccia DESTRA / SU   -> aumenta margine (immagine piu' piccola)
  Freccia SINISTRA / GIU -> diminuisce margine (immagine piu' grande)
  (sinistra/destra = margini laterali, su/giu' = margini sopra/sotto)
  S = salva   R = rimuovi i margini   Q = esci
"""
import curses
import glob
import os
import re
import shutil
import sys

MODE = "1920x1080@60"   # risoluzione: non viene cambiata
STEP = 5                # pixel per ogni pressione

CMDLINE = next((p for p in ("/boot/firmware/cmdline.txt", "/boot/cmdline.txt")
                if os.path.exists(p)), None)


def find_connector():
    for p in glob.glob("/sys/class/drm/card*-HDMI-A-*/status"):
        try:
            if open(p).read().strip() == "connected":
                return re.search(r"(HDMI-A-\d)", p).group(1)
        except OSError:
            pass
    return "HDMI-A-1"


def read_tokens():
    with open(CMDLINE) as f:
        return f.read().split()


def current_margins(conn):
    h = v = 0
    for t in read_tokens():
        if t.startswith(f"video={conn}:"):
            m = re.search(r"margin_left=(\d+)", t)
            if m:
                h = int(m.group(1))
            m = re.search(r"margin_top=(\d+)", t)
            if m:
                v = int(m.group(1))
    return h, v


def write_margins(conn, h, v):
    """Se h e v sono None rimuove la voce video=..., altrimenti la imposta."""
    shutil.copy(CMDLINE, CMDLINE + ".bak")
    tokens = [t for t in read_tokens() if not t.startswith(f"video={conn}:")]
    if h is not None:
        tokens.append(
            f"video={conn}:{MODE},margin_left={h},margin_right={h},"
            f"margin_top={v},margin_bottom={v}"
        )
    with open(CMDLINE, "w") as f:
        f.write(" ".join(tokens) + "\n")


def ui(stdscr, conn):
    curses.curs_set(0)
    h, v = current_margins(conn)
    msg = ""
    while True:
        stdscr.erase()
        rows, cols = stdscr.getmaxyx()
        # cornice: se la vedi tagliata, aumenta i margini
        stdscr.border()
        lines = [
            f"Overscan Raspberry  -  uscita {conn}",
            "",
            f"Margine laterale (sx/dx): {h:3d} px",
            f"Margine verticale (su/giu): {v:3d} px",
            "",
            "-> / SU  : margine +   (immagine piu' piccola)",
            "<- / GIU : margine -   (immagine piu' grande)",
            "S salva   R rimuovi   Q esci",
            "",
            msg,
        ]
        for i, line in enumerate(lines):
            if 2 + i < rows - 1:
                stdscr.addnstr(2 + i, 3, line, max(cols - 6, 1))
        stdscr.refresh()

        k = stdscr.getch()
        if k in (curses.KEY_RIGHT,):
            h += STEP
        elif k in (curses.KEY_LEFT,):
            h = max(0, h - STEP)
        elif k in (curses.KEY_UP,):
            v += STEP
        elif k in (curses.KEY_DOWN,):
            v = max(0, v - STEP)
        elif k in (ord("s"), ord("S")):
            write_margins(conn, h, v)
            msg = "Salvato in cmdline.txt. Riavvia per applicare."
        elif k in (ord("r"), ord("R")):
            write_margins(conn, None, None)
            h = v = 0
            msg = "Margini rimossi. Riavvia per applicare."
        elif k in (ord("q"), ord("Q")):
            return


def main():
    if CMDLINE is None:
        sys.exit("cmdline.txt non trovato.")
    if os.geteuid() != 0:
        sys.exit("Esegui con sudo:  sudo python3 overscan_tool.py")
    conn = find_connector()
    curses.wrapper(ui, conn)
    print("Fatto. Per applicare i margini: sudo reboot")


if __name__ == "__main__":
    main()
