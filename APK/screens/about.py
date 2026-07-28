"""
screens/about.py
------------------
Placeholder About screen (P2 SnS -> About in the future nav tree).
Shows app/version/credit info, matching the Splash Screen details.
"""

from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from widgets.buttons import SecondaryButton
from utils.constants import SCREEN_DASHBOARD
from config import APP_NAME, APP_SUBTITLE, APP_FOOTER, APP_DESIGNED_BY, APP_VERSION


class AboutScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._build_ui()

    def _build_ui(self):
        layout = MDBoxLayout(orientation="vertical", padding="16dp", spacing="8dp")

        layout.add_widget(MDLabel(text="About", font_style="H6", adaptive_height=True))
        layout.add_widget(MDLabel(text=f"{APP_NAME} — {APP_SUBTITLE}", adaptive_height=True))
        layout.add_widget(MDLabel(text=APP_FOOTER, adaptive_height=True))
        layout.add_widget(MDLabel(text=APP_DESIGNED_BY, adaptive_height=True))
        layout.add_widget(MDLabel(text=f"Version {APP_VERSION}", adaptive_height=True))

        layout.add_widget(SecondaryButton(
            text="◀ Back to Dashboard",
            on_release=lambda *_: self._go_back(),
        ))

        self.add_widget(layout)

    def _go_back(self):
        self.manager.current = SCREEN_DASHBOARD
