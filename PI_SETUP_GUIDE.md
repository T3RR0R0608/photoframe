# Clean-slate Raspberry Pi 4 setup guide

This guide prepares a Raspberry Pi 4 for the photo-frame project. It assumes you
are willing to erase the microSD card and start with a new Raspberry Pi OS
installation.

## Phase 0: back up and identify the hardware

1. Copy any files you want to keep from the existing Pi or microSD card.
2. Confirm the board is a Raspberry Pi 4 Model B.
3. Gather the items in [`PI_REQUIREMENTS.md`](./PI_REQUIREMENTS.md).
4. Decide where the display will live and record the display resolution.

## Phase 1: re-image the microSD card

1. On another computer, install and open **Raspberry Pi Imager**.
2. Insert the microSD card. Double-check the selected storage device; the next steps erase it.
3. Select the Raspberry Pi 4 as the device.
4. Select **Raspberry Pi OS (64-bit) with desktop**. Choose the recommended current version shown by Imager.
5. Select the microSD card as storage.
6. Open OS customisation and set:
   - hostname: `photo-frame`
   - a non-default username, such as `frameuser`
   - a strong password
   - your Wi-Fi country, timezone, and keyboard layout
   - Wi-Fi details, if using Wi-Fi
   - SSH enabled for remote administration, preferably with key authentication when available
7. Review the warning and write the image.
8. Wait for writing and verification to finish, then safely eject the card.

Raspberry Pi recommends Raspberry Pi Imager for installing Raspberry Pi OS. A
new image is preferable to an in-place major-version upgrade for a clean slate.

## Phase 2: first boot

1. Connect the display, keyboard, mouse, network, and microSD card.
2. Connect power and allow the Pi to boot.
3. Complete any first-boot prompts.
4. Open a terminal and run:

   ```bash
   sudo apt update
   sudo apt full-upgrade -y
   sudo reboot
   ```

5. After reboot, confirm the hostname and OS:

   ```bash
   hostname
   grep VERSION_CODENAME /etc/os-release
   uname -m
   ```

The expected architecture for the 64-bit installation is `aarch64`.

## Phase 3: install the project runtime

Open a terminal on the Pi:

```bash
sudo apt install -y python3-tk python3-venv git
cd ~
mkdir -p projects
```

Copy this project into `~/projects/First Project`, using a USB drive, Git, or
your preferred file-transfer method. Then run:

```bash
cd "$HOME/projects/First Project"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
mkdir -p library
```

Copy a few test images into `library/`. Start the prototype with:

```bash
source .venv/bin/activate
python test_script.py
```

Press **Escape** to exit fullscreen.

## Phase 4: configure weather and calendar

Set the location and optional calendar URL in the shell before starting the app:

```bash
export PHOTO_FRAME_LAT="YOUR_LATITUDE"
export PHOTO_FRAME_LON="YOUR_LONGITUDE"
export PHOTO_FRAME_ICS_URL="YOUR_PUBLISHED_OUTLOOK_ICS_URL"
python test_script.py
```

Open-Meteo supplies the weather endpoint and does not require an API key for this
prototype. For Outlook.com, publish the calendar from **Settings > Calendar >
Shared calendars > Publish a calendar**, then use the ICS link. Treat that link
as private because anyone who has it can view the published calendar.

For persistence, create a local file named `.env` in the project folder and keep
it out of source control:

```bash
PHOTO_FRAME_LAT=YOUR_LATITUDE
PHOTO_FRAME_LON=YOUR_LONGITUDE
PHOTO_FRAME_ICS_URL=YOUR_PUBLISHED_OUTLOOK_ICS_URL
```

The current prototype does not load `.env` automatically yet; export the values
in the terminal or add a later configuration step before using this file.

## Phase 5: make the display reliable

After the basic test works:

1. Set the display to the desired resolution and disable screen blanking.
2. Test the Pi for several hours with the display connected.
3. Confirm the image changes every 60 seconds.
4. Confirm weather and calendar failures do not stop the photo rotation.
5. Add automatic startup only after manual testing is stable.
6. Keep a backup copy of the `library` folder and the project configuration.

## Troubleshooting checklist

- **No picture:** verify the micro-HDMI cable, display input, and power supply.
- **No photos:** verify that files are inside `library/` and use `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, or `.webp`.
- **Pillow error:** activate `.venv` and rerun `python -m pip install -r requirements.txt`.
- **No weather:** check latitude/longitude and network access.
- **No calendar:** check that the Outlook ICS URL is current and still published.
- **Remote access unavailable:** use Ethernet for first setup and verify SSH was enabled in Imager.

## Official references

- Raspberry Pi OS and installation: <https://www.raspberrypi.com/documentation/computers/os.html>
- Raspberry Pi Imager: <https://www.raspberrypi.com/documentation/computers/imager.html>
- Raspberry Pi getting started: <https://www.raspberrypi.com/documentation/computers/getting-started.html>
- Outlook.com calendar publishing: <https://support.microsoft.com/en-us/outlook/share-your-calendar-in-outlook-com>
- Open-Meteo API documentation: <https://open-meteo.com/en/docs>
