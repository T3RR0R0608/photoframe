# Raspberry Pi 4 photo-frame requirements

## Hardware

- Raspberry Pi 4 Model B, preferably 2 GB RAM or more.
- Reliable 5 V / 3 A USB-C power supply.
- High-endurance microSD card, 32 GB or larger. A 64 GB card gives more room for logs and future features.
- HDMI display. The display should be able to stay powered continuously and fit the intended frame.
- Micro-HDMI-to-HDMI cable.
- Case with ventilation or a heatsink/fan, especially for an always-on installation.
- Wi-Fi access or an Ethernet cable. Ethernet is recommended during initial setup.
- USB keyboard and mouse for the first boot.
- A separate computer with an SD-card reader for Raspberry Pi Imager.
- Optional: USB flash drive or network storage for backing up the photo library.

## Software and accounts

- Raspberry Pi Imager installed on the setup computer.
- Raspberry Pi OS 64-bit with desktop. The desktop is required for the fullscreen Tkinter photo-frame UI.
- A unique Raspberry Pi username and strong password.
- Wi-Fi name and password, or Ethernet access.
- Your timezone and preferred hostname, for example `photo-frame`.
- Python 3, `python3-tk`, `python3-venv`, and Pillow.
- Latitude and longitude for the display location.
- Optional: a published read-only Outlook.com calendar ICS URL.

## Privacy and safety decisions

- Re-imaging the microSD card erases the existing operating system and files. Back up anything important first.
- Do not put an Outlook calendar URL in a public repository or share it casually. Microsoft states that published calendars are read-only but viewable by anyone with the link.
- Keep the Raspberry Pi on a trusted home network and use SSH keys later if remote administration will be enabled.
- Keep the photo library backed up separately from the Raspberry Pi.

## Project files

- [`test_script.py`](./test_script.py): first photo-frame prototype.
- [`library/`](./library): local image folder.
- [`requirements.txt`](./requirements.txt): Python package requirement.
- [`README.md`](./README.md): project-level quick start.
- [`PI_SETUP_GUIDE.md`](./PI_SETUP_GUIDE.md): clean-slate installation and configuration steps.
