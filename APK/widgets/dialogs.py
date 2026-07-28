"""
widgets/dialogs.py
-------------------
Reusable confirmation / "Other (+)" input dialogs.

WHY SEPARATE FROM SCREENS:
Multiple screens need a "type a new SS/DB/Product name" popup and a
"are you sure?" popup. Keeping them here means one consistent look
everywhere instead of re-styling a popup in every screen file.
"""

from kivymd.uix.dialog import MDDialog
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFlatButton
from kivymd.uix.boxlayout import MDBoxLayout

from widgets.buttons import DangerButton


def show_confirm_dialog(title: str, message: str, on_confirm):
    """
    Generic Yes/No confirmation dialog.
    Used for: Reset All Data warning ("This action cannot be undone").
    """
    dialog = None

    def _confirm(*_):
        dialog.dismiss()
        on_confirm()

    def _cancel(*_):
        dialog.dismiss()

    dialog = MDDialog(
        title=title,
        text=message,
        buttons=[
            MDFlatButton(text="Cancel", on_release=_cancel),
            DangerButton(text="Proceed", on_release=_confirm),
        ],
    )
    dialog.open()
    return dialog


def show_text_input_dialog(title: str, hint_text: str, on_submit,
                            second_hint_text: str = None):
    """
    Popup with 1 or 2 text fields, used for the "Other (+)" flow:
        - Adding a new Super Stockist / DB -> 1 field (name).
        - Adding a new Product -> 2 fields (code, name).

    `on_submit(value1, value2)` is called with the typed text.
    If `second_hint_text` is None, value2 will always be "".
    """
    dialog = None
    field1 = MDTextField(hint_text=hint_text)
    field2 = MDTextField(hint_text=second_hint_text) if second_hint_text else None

    def _save(*_):
        value1 = field1.text.strip()
        value2 = field2.text.strip() if field2 else ""
        if not value1:
            field1.error = True
            return
        dialog.dismiss()
        on_submit(value1, value2)

    def _cancel(*_):
        dialog.dismiss()

    content_fields = [field1] + ([field2] if field2 else [])

    # MDDialog needs a single widget for `content_cls` when using
    # multiple fields, so we stack them in a simple vertical box.
    box = MDBoxLayout(orientation="vertical", spacing="12dp",
                       adaptive_height=True, padding="12dp")
    for f in content_fields:
        box.add_widget(f)

    dialog = MDDialog(
        title=title,
        type="custom",
        content_cls=box,
        buttons=[
            MDFlatButton(text="Cancel", on_release=_cancel),
            MDFlatButton(text="SAVE", on_release=_save),
        ],
    )
    dialog.open()
    return dialog
