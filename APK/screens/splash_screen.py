"""
screens/splash_screen.py
-------------------------
The very first screen shown when the app opens (Screen 1 in the
mock-up): logo, app name, subtitle, footer and version, then it
auto-navigates to the Dashboard after SPLASH_DELAY_SECONDS.
"""

from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from config import (
    APP_NAME, APP_SUBTITLE, APP_FOOTER, APP_DESIGNED_BY,
    APP_VERSION, SPLASH_DELAY_SECONDS,
)
from utils.constants import SCREEN_DASHBOARD


class SplashScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._build_ui()

    def _build_ui(self):
        layout = MDBoxLayout(
            orientation="vertical",
            padding="24dp",
            spacing="8dp",
        )

        # NOTE: replace this MDLabel with an Image widget pointing at
        # assets/logo.png once you have the real Mila Beaute logo file.
        layout.add_widget(MDLabel(
            text="🧴 Mila Beaute Logo",
            halign="center",
            font_style="H5",
        ))
        layout.add_widget(MDLabel(text=f"P2 SnS", halign="center", font_style="H4", bold=True))
        layout.add_widget(MDLabel(text=APP_SUBTITLE, halign="center", font_style="H6"))
        layout.add_widget(MDLabel(text=APP_FOOTER, halign="center", font_style="Caption"))
        layout.add_widget(MDLabel(text=APP_DESIGNED_BY, halign="center", font_style="Caption"))
        layout.add_widget(MDLabel(text=f"Version {APP_VERSION}", halign="center", font_style="Caption"))

        self.add_widget(layout)

    def on_enter(self):
        # Auto-navigate to Dashboard after a short delay, like a
        # typical splash screen. Change SPLASH_DELAY_SECONDS in
        # config.py to adjust the timing.
        Clock.schedule_once(self._go_to_dashboard, SPLASH_DELAY_SECONDS)

    def _go_to_dashboard(self, *_):
        self.manager.current = SCREEN_DASHBOARD
