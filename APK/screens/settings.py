"""
screens/settings.py
---------------------
Placeholder Settings screen (listed in the "Future Roadmap" nav
tree: P2 SnS -> Settings). Not detailed in the mock-up spec, so
this currently just shows app info and a couple of stub toggles
you can wire up later (e.g. theme, default export folder, auto
backup).

HOW TO EXTEND:
Add new MDLabel/MDSwitch/MDTextField rows inside _build_ui() and
wire their callbacks to config.py values or a future
Settings table in the database.
"""

from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from widgets.buttons import SecondaryButton
from utils.constants import SCREEN_DASHBOARD
from config import APP_NAME, APP_VERSION


class SettingsScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._build_ui()

    def _build_ui(self):
        layout = MDBoxLayout(orientation="vertical", padding="16dp", spacing="12dp")

        layout.add_widget(MDLabel(text="Settings", font_style="H6", adaptive_height=True))
        layout.add_widget(MDLabel(
            text=f"{APP_NAME} — Version {APP_VERSION}", adaptive_height=True,
        ))
        layout.add_widget(MDLabel(
            text=("More settings (theme, backup, default export folder) "
                  "will be added here in a future update."),
            adaptive_height=True,
        ))

        layout.add_widget(SecondaryButton(
            text="◀ Back to Dashboard",
            on_release=lambda *_: self._go_back(),
        ))

        self.add_widget(layout)

    def _go_back(self):
        self.manager.current = SCREEN_DASHBOARD
