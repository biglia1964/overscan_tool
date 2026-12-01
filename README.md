What it does

overscan_tool.py fixes the overscan problem on a Raspberry Pi connected to a TV (the picture extends beyond the edges of the screen) without changing the resolution. It lets you adjust the screen margins with the keyboard arrow keys and saves them in cmdline.txt using the kernel video= parameter.

Requirements
Raspberry Pi with the KMS video driver (default on Raspberry Pi OS Bookworm and Trixie, Pi 4 included)
Python 3 (already installed on Raspberry Pi OS)
sudo privileges (the script edits cmdline.txt)
