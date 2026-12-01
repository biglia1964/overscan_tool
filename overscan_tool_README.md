# overscan_tool.py

[English](#english) | [Italiano](#italiano)

---

## English

### What it does

`overscan_tool.py` fixes the overscan problem on a Raspberry Pi connected to a TV (the picture extends beyond the edges of the screen) **without changing the resolution**. It lets you adjust the screen margins with the keyboard arrow keys and saves them in `cmdline.txt` using the kernel `video=` parameter.

### Requirements

- Raspberry Pi with the KMS video driver (default on Raspberry Pi OS Bookworm and Trixie, Pi 4 included)
- Python 3 (already installed on Raspberry Pi OS)
- `sudo` privileges (the script edits `cmdline.txt`)

### Usage

1. Copy `overscan_tool.py` to your Raspberry Pi.
2. Open a terminal and make it full screen (F11), so you can see the frame drawn by the script reach the edges of the TV.
3. Run:

   ```bash
   sudo python3 overscan_tool.py
   ```

4. Adjust the margins with the arrow keys (see the table below).
5. Press **S** to save.
6. Reboot to apply the new margins:

   ```bash
   sudo reboot
   ```

7. If the picture is still cut off, run the script again, increase the margins a bit more, save and reboot.

### Keys

| Key | Action |
|---|---|
| Right arrow | Increase horizontal margin (smaller picture) |
| Left arrow | Decrease horizontal margin (larger picture) |
| Up arrow | Increase vertical margin (smaller picture) |
| Down arrow | Decrease vertical margin (larger picture) |
| S | Save to `cmdline.txt` |
| R | Remove the margins (back to default) |
| Q | Quit |

Each key press changes the margin by 5 px. The left/right margins are always equal, and so are the top/bottom ones.

### Good to know

- Margins are applied **only after a reboot**. The tool cannot show a live preview.
- The resolution stays at 1920x1080@60. To use a different mode, edit the `MODE` variable at the top of the script.
- Every time you save, a backup of the original file is created as `cmdline.txt.bak` (in `/boot/firmware/` on current Raspberry Pi OS).
- The script detects the connected HDMI port automatically (`HDMI-A-1` or `HDMI-A-2`).
- The tool writes a single entry like this at the end of the `cmdline.txt` line:

  ```
  video=HDMI-A-1:1920x1080@60,margin_left=40,margin_right=40,margin_top=20,margin_bottom=20
  ```

- Before using the tool, check whether your TV has a setting such as **Just Scan**, **Pixel Exact**, **Full Pixel** or **1:1** (under picture size / aspect ratio). It often removes overscan with no software changes at all.

### Troubleshooting

- **"Run with sudo" message:** start the script with `sudo`.
- **`cmdline.txt` not found:** check that it exists in `/boot/firmware/` (or `/boot/` on older systems).
- **The system does not boot properly after the change:** put the SD card in another computer, open the boot partition and restore `cmdline.txt.bak` as `cmdline.txt`.

---

## Italiano

### Cosa fa

`overscan_tool.py` risolve il problema dell'overscan su un Raspberry Pi collegato a una TV (l'immagine esce dai bordi dello schermo) **senza cambiare la risoluzione**. Permette di regolare i margini dello schermo con le frecce della tastiera e li salva in `cmdline.txt` tramite il parametro del kernel `video=`.

### Requisiti

- Raspberry Pi con driver video KMS (predefinito su Raspberry Pi OS Bookworm e Trixie, Pi 4 incluso)
- Python 3 (già installato su Raspberry Pi OS)
- Privilegi `sudo` (lo script modifica `cmdline.txt`)

### Utilizzo

1. Copia `overscan_tool.py` sul tuo Raspberry Pi.
2. Apri un terminale e mettilo a schermo intero (F11), così la cornice disegnata dallo script arriva fino ai bordi della TV.
3. Avvia:

   ```bash
   sudo python3 overscan_tool.py
   ```

4. Regola i margini con le frecce (vedi la tabella qui sotto).
5. Premi **S** per salvare.
6. Riavvia per applicare i nuovi margini:

   ```bash
   sudo reboot
   ```

7. Se l'immagine è ancora tagliata, rilancia lo script, aumenta ancora i margini, salva e riavvia.

### Tasti

| Tasto | Azione |
|---|---|
| Freccia destra | Aumenta il margine orizzontale (immagine più piccola) |
| Freccia sinistra | Diminuisce il margine orizzontale (immagine più grande) |
| Freccia su | Aumenta il margine verticale (immagine più piccola) |
| Freccia giù | Diminuisce il margine verticale (immagine più grande) |
| S | Salva in `cmdline.txt` |
| R | Rimuove i margini (torna al valore predefinito) |
| Q | Esci |

Ogni pressione modifica il margine di 5 px. I margini destro/sinistro sono sempre uguali, così come quelli sopra/sotto.

### Da sapere

- I margini vengono applicati **solo dopo il riavvio**. Lo strumento non può mostrare un'anteprima in tempo reale.
- La risoluzione resta 1920x1080@60. Per usare un'altra modalità, modifica la variabile `MODE` all'inizio dello script.
- A ogni salvataggio viene creato un backup del file originale come `cmdline.txt.bak` (in `/boot/firmware/` sulle versioni attuali di Raspberry Pi OS).
- Lo script rileva automaticamente la porta HDMI collegata (`HDMI-A-1` oppure `HDMI-A-2`).
- Lo strumento scrive una sola voce di questo tipo alla fine della riga di `cmdline.txt`:

  ```
  video=HDMI-A-1:1920x1080@60,margin_left=40,margin_right=40,margin_top=20,margin_bottom=20
  ```

- Prima di usare lo strumento, controlla se la TV ha un'impostazione come **Just Scan**, **Pixel Exact**, **Full Pixel** o **1:1** (nelle impostazioni di dimensione immagine / formato). Spesso elimina l'overscan senza bisogno di modifiche software.

### Risoluzione dei problemi

- **Messaggio "Esegui con sudo":** avvia lo script con `sudo`.
- **`cmdline.txt` non trovato:** verifica che esista in `/boot/firmware/` (oppure in `/boot/` sui sistemi più vecchi).
- **Il sistema non si avvia correttamente dopo la modifica:** inserisci la scheda SD in un altro computer, apri la partizione di boot e ripristina `cmdline.txt.bak` come `cmdline.txt`.
