"""
config.py
----------
Central place for all app-wide configuration values.

WHY THIS FILE EXISTS:
Instead of hard-coding paths / names / versions all over the app,
we keep them here. If you rename the app, change the DB filename,
or move export folders, you only need to change it in ONE place.

You can freely edit any value below to match your requirements.
"""

import os

# ---------------------------------------------------------------
# BASE DIRECTORY
# ---------------------------------------------------------------
# Automatically points to the folder where this config.py file
# lives, so the app works no matter where you copy the project.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------
# APP INFO (shown on Splash Screen / About Screen)
# ---------------------------------------------------------------
APP_NAME = "P2 SnS"
APP_SUBTITLE = "Mila Beaute"
APP_FOOTER = "Internal Use Only"
APP_DESIGNED_BY = "Designed by MIS Team"
APP_VERSION = "1.0"

# ---------------------------------------------------------------
# DATABASE
# ---------------------------------------------------------------
DATABASE_PATH = os.path.join(BASE_DIR, "database", "app.db")
DATABASE_BACKUP_DIR = os.path.join(BASE_DIR, "database", "backup")

# ---------------------------------------------------------------
# MASTER DATA (CSV files used to seed dummy/starting data)
# ---------------------------------------------------------------
MASTERS_DIR = os.path.join(BASE_DIR, "masters")
SUPER_STOCKIST_CSV = os.path.join(MASTERS_DIR, "super_stockist.csv")
DB_MASTER_CSV = os.path.join(MASTERS_DIR, "db_master.csv")
PRODUCT_MASTER_CSV = os.path.join(MASTERS_DIR, "product_master.csv")
PRICE_MASTER_CSV = os.path.join(MASTERS_DIR, "price_master.csv")

# ---------------------------------------------------------------
# EXPORTS
# ---------------------------------------------------------------
EXPORT_CSV_DIR = os.path.join(BASE_DIR, "exports", "csv")
EXPORT_ZIP_DIR = os.path.join(BASE_DIR, "exports", "zip")
EXPORT_TEMP_DIR = os.path.join(BASE_DIR, "exports", "temp")

# ---------------------------------------------------------------
# ENTRY STATUS VALUES
# (Edit these strings if you want different wording)
# ---------------------------------------------------------------
STATUS_DRAFT = "Draft"
STATUS_SUBMITTED = "Submitted"
STATUS_MODIFIED = "Modified After Submission"

# ---------------------------------------------------------------
# UI / THEME (used by KivyMD screens)
# ---------------------------------------------------------------
THEME_PRIMARY_COLOR = "Blue"
THEME_ACCENT_COLOR = "Amber"
THEME_STYLE = "Light"  # "Light" or "Dark"

# ---------------------------------------------------------------
# WINDOW SIZE (only applies when testing on Desktop, ignored on Android)
# ---------------------------------------------------------------
DESKTOP_WINDOW_WIDTH = 420
DESKTOP_WINDOW_HEIGHT = 780

# ---------------------------------------------------------------
# SPLASH SCREEN DELAY (seconds before auto-navigating to Dashboard)
# ---------------------------------------------------------------
SPLASH_DELAY_SECONDS = 2
