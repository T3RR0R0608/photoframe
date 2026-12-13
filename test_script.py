"""Simple Raspberry Pi photo-frame prototype."""

from __future__ import annotations

import json
import os
import random
import threading
import tkinter as tk
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None


ROTATION_SECONDS = 60
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"}


class PhotoFrame:
    """Display local photos with optional weather and Outlook calendar text."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Raspberry Pi Photo Frame")
        self.root.configure(background="black")
        self.library = Path(__file__).parent / "library"
        self.library.mkdir(exist_ok=True)
        self.images = self._find_images()
        self.image_index = 0
        self.current_photo: ImageTk.PhotoImage | None = None

        self.photo_label = tk.Label(root, background="black")
        self.photo_label.pack(expand=True, fill="both")
        self.info_label = tk.Label(
            root, background="black", foreground="white", font=("Arial", 16), justify="left"
        )
        self.info_label.pack(fill="x", padx=20, pady=12)
        self.root.bind("<Escape>", lambda _event: self.root.destroy())
        self.show_next_image()
        self.refresh_info()

    def _find_images(self) -> list[Path]:
        return sorted(
            path for path in self.library.iterdir()
            if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
        )

    def show_next_image(self) -> None:
        """Display the next image and schedule another rotation in one minute."""
        if Image is None or ImageTk is None:
            self.photo_label.configure(text="Install Pillow to display photos", foreground="white")
        elif self.images:
            image = Image.open(self.images[self.image_index % len(self.images)])
            image.thumbnail((self.root.winfo_screenwidth(), self.root.winfo_screenheight() - 100))
            self.current_photo = ImageTk.PhotoImage(image)
            self.photo_label.configure(image=self.current_photo, text="")
            self.image_index += 1
            if self.image_index >= len(self.images):
                random.shuffle(self.images)
                self.image_index = 0
        else:
            self.photo_label.configure(
                text=f"Add photos to:\n{self.library}", foreground="white", font=("Arial", 24)
            )
        self.root.after(ROTATION_SECONDS * 1000, self.show_next_image)

    def refresh_info(self) -> None:
        """Fetch network information in the background so the UI stays responsive."""
        threading.Thread(target=self._fetch_info, daemon=True).start()
        self.root.after(10 * 60 * 1000, self.refresh_info)

    def _fetch_info(self) -> None:
        text = "\n".join(filter(None, (fetch_weather(), fetch_calendar())))
        self.root.after(0, lambda: self.info_label.configure(
            text=text or "Set PHOTO_FRAME_LAT, PHOTO_FRAME_LON, and PHOTO_FRAME_ICS_URL"
        ))


def fetch_weather() -> str:
    """Fetch current weather from Open-Meteo, with no API key required."""
    latitude = os.getenv("PHOTO_FRAME_LAT")
    longitude = os.getenv("PHOTO_FRAME_LON")
    if not latitude or not longitude:
        return ""
    query = urlencode({"latitude": latitude, "longitude": longitude, "current": "temperature_2m,weather_code"})
    request = Request(f"https://api.open-meteo.com/v1/forecast?{query}", headers={"User-Agent": "PhotoFrame/1.0"})
    try:
        with urlopen(request, timeout=10) as response:
            current = json.loads(response.read().decode("utf-8"))["current"]
        return f"Weather: {current['temperature_2m']}°C (code {current['weather_code']})"
    except (OSError, KeyError, TypeError, ValueError):
        return "Weather unavailable"


def fetch_calendar() -> str:
    """Read event summaries from a published, read-only Outlook ICS URL."""
    calendar_url = os.getenv("PHOTO_FRAME_ICS_URL")
    if not calendar_url:
        return ""
    request = Request(calendar_url, headers={"User-Agent": "PhotoFrame/1.0"})
    try:
        with urlopen(request, timeout=10) as response:
            lines = response.read().decode("utf-8", errors="replace").splitlines()
        events = [line.removeprefix("SUMMARY:") for line in lines if line.startswith("SUMMARY:")]
        return "Calendar: " + ", ".join(events[:3]) if events else "Calendar: no events found"
    except OSError:
        return "Calendar unavailable"


def main() -> None:
    root = tk.Tk()
    root.attributes("-fullscreen", True)
    PhotoFrame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
