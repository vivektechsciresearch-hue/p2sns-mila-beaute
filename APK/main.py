"""
main.py
--------
Application entry point.

Run this file to start the app:
    python main.py

WHAT THIS FILE DOES:
1. Sets up the Kivy window size (desktop testing only).
2. Initialises the database + seeds dummy data (safe to run every time).
3. Registers every screen with a ScreenManager.
4. Starts the MDApp main loop, opening on the Splash Screen.

You should NOT need to add business logic here -- add new screens
in /screens, new widgets in /widgets, new data logic in /models or
/services, then just register the new screen in `build()` below.
"""

from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivymd.app import MDApp

from config import (
    DESKTOP_WINDOW_WIDTH, DESKTOP_WINDOW_HEIGHT,
    THEME_PRIMARY_COLOR, THEME_ACCENT_COLOR, THEME_STYLE,
    APP_NAME,
)
from utils.constants import (
    SCREEN_SPLASH, SCREEN_DASHBOARD, SCREEN_NEW_ENTRY,
    SCREEN_PRODUCT_ENTRY, SCREEN_EDIT_ENTRY, SCREEN_SETTINGS, SCREEN_ABOUT,
)
from utils.logger import log

from database.tables import create_tables, seed_dummy_data
from database.database import close_connection

from screens.splash_screen import SplashScreen
from screens.dashboard import DashboardScreen
from screens.new_entry import NewEntryScreen
from screens.product_entry import ProductEntryScreen
from screens.edit_entry import EditEntryScreen
from screens.settings import SettingsScreen
from screens.about import AboutScreen


# Desktop-only window sizing (Android ignores this and uses full screen).
Window.size = (DESKTOP_WINDOW_WIDTH, DESKTOP_WINDOW_HEIGHT)


class P2SnSApp(MDApp):
    """Main application class."""

    def build(self):
        self.title = APP_NAME

        # --- Theme (edit these in config.py to re-skin the whole app) ---
        self.theme_cls.primary_palette = THEME_PRIMARY_COLOR
        self.theme_cls.accent_palette = THEME_ACCENT_COLOR
        self.theme_cls.theme_style = THEME_STYLE

        # --- Database setup (creates tables + loads dummy data) ---
        create_tables()
        seed_dummy_data()

        # --- Screen registration ---
        # To add a new screen later: create screens/your_screen.py,
        # give it a SCREEN_XXX constant in utils/constants.py, then
        # add one line here.
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(SplashScreen(name=SCREEN_SPLASH))
        sm.add_widget(DashboardScreen(name=SCREEN_DASHBOARD))
        sm.add_widget(NewEntryScreen(name=SCREEN_NEW_ENTRY))
        sm.add_widget(ProductEntryScreen(name=SCREEN_PRODUCT_ENTRY))
        sm.add_widget(EditEntryScreen(name=SCREEN_EDIT_ENTRY))
        sm.add_widget(SettingsScreen(name=SCREEN_SETTINGS))
        sm.add_widget(AboutScreen(name=SCREEN_ABOUT))

        sm.current = SCREEN_SPLASH
        return sm

    def on_stop(self):
        # Close the DB connection cleanly when the app closes.
        close_connection()
        log.info("App closed, database connection released.")


if __name__ == "__main__":
    P2SnSApp().run()
