"""
services/share_file.py
-----------------------
Opens the native "Share" dialog so the generated CSV can be sent
via WhatsApp, Gmail, Drive, Outlook, Files, Bluetooth, etc.

NOTE ON PLATFORMS:
- On Android, this uses `plyer.share` (via Kivy/KivyMD + Buildozer),
  which triggers Android's real share sheet.
- On Desktop (Windows/Mac/Linux, while you're developing/testing),
  there is no native "share sheet", so we fall back to simply
  opening the folder containing the file so you can see it.

You don't need to change anything here for Version 1 -- just make
sure `plyer` is installed (see requirements.txt) before building
the APK with Buildozer.
"""

import os
import platform
import subprocess

from utils.logger import log


def share_csv(filepath: str):
    """
    Shares the given file. Tries the Android share sheet first;
    falls back to opening the containing folder on Desktop so the
    developer can verify the export while testing.
    """
    if not os.path.exists(filepath):
        log.error(f"Cannot share -- file not found: {filepath}")
        return False

    try:
        # --- Android path (requires plyer + Buildozer permissions) ---
        from plyer import share
        share.share(
            title="Share P2 SnS Export",
            text="P2 Sales & Closing Stock data",
            filepath=filepath,
        )
        log.info(f"Shared via Android share sheet: {filepath}")
        return True
    except Exception as e:
        log.info(f"Native share unavailable ({e}); falling back to Desktop open.")
        return _open_in_file_explorer(filepath)


def _open_in_file_explorer(filepath: str) -> bool:
    """Desktop-only fallback: reveals the exported file in the OS file browser."""
    try:
        folder = os.path.dirname(filepath)
        system = platform.system()

        if system == "Windows":
            subprocess.run(["explorer", "/select,", filepath])
        elif system == "Darwin":  # macOS
            subprocess.run(["open", "-R", filepath])
        else:  # Linux
            subprocess.run(["xdg-open", folder])

        return True
    except Exception as e:
        log.error(f"Could not open file explorer: {e}")
        return False
