"""
widgets/buttons.py
-------------------
Custom button styles reused across screens, so every "primary"
button (SAVE, Generate CSV, etc.) and "danger" button (Reset,
Delete) looks consistent without repeating style code everywhere.

Edit the colors/sizes here to re-skin every button in the app at once.
"""

from kivymd.uix.button import MDRaisedButton, MDFlatButton


class PrimaryButton(MDRaisedButton):
    """
    Main call-to-action button (e.g. SAVE, New Entry, Generate CSV).
    Usage:
        PrimaryButton(text="SAVE", on_release=my_function)
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.md_bg_color = (0.13, 0.39, 0.80, 1)  # blue
        self.text_color = (1, 1, 1, 1)


class DangerButton(MDRaisedButton):
    """Destructive action button (e.g. Reset All Data, Delete)."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.md_bg_color = (0.80, 0.20, 0.20, 1)  # red
        self.text_color = (1, 1, 1, 1)


class SecondaryButton(MDFlatButton):
    """Low-emphasis action button (e.g. Cancel, Edit)."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text_color = (0.13, 0.39, 0.80, 1)
