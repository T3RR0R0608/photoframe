# Raspberry Pi Photo Frame

## First milestone

1. Put `.jpg`, `.png`, or other supported images in [`library/`](./library).
2. Install Pillow: `python -m pip install -r requirements.txt`.
3. Optionally set `PHOTO_FRAME_LAT`, `PHOTO_FRAME_LON`, and `PHOTO_FRAME_ICS_URL`.
4. Run `python test_script.py`.

The calendar URL should be a published, read-only Outlook.com ICS link. Press **Escape** to exit fullscreen.

Future milestones: Microsoft Graph sign-in, better calendar parsing, offline caching, boot startup, and display power management.
