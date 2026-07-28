"""
utils/constants.py
-------------------
Fixed values that are reused in many places (screen names, column
headers, dummy "Other (+)" markers, etc).

Keeping these as named constants (instead of typing the raw string
"dashboard" everywhere) avoids typos when you expand the app later.
"""

# ---------------------------------------------------------------
# SCREEN NAMES
# Used by ScreenManager.current = SCREEN_XXX
# Add a new constant here whenever you add a new screen.
# ---------------------------------------------------------------
SCREEN_SPLASH = "splash_screen"
SCREEN_DASHBOARD = "dashboard"
SCREEN_NEW_ENTRY = "new_entry"
SCREEN_PRODUCT_ENTRY = "product_entry"
SCREEN_EDIT_ENTRY = "edit_entry"
SCREEN_SETTINGS = "settings"
SCREEN_ABOUT = "about"

# ---------------------------------------------------------------
# SPECIAL DROPDOWN OPTION
# Shown at the bottom of every searchable dropdown (SS / DB / Product)
# so the user can type a brand-new value.
# ---------------------------------------------------------------
OTHER_OPTION = "Other (+)"

# ---------------------------------------------------------------
# PRODUCT ENTRY GRID COLUMNS
# Edit this list if you want to add/remove a column in the
# Excel-style product entry sheet.
# ---------------------------------------------------------------
PRODUCT_GRID_COLUMNS = [
    "Product",
    "Sale Qty",
    "Sale Value",
    "Closing Qty",
    "Closing Value",
]

# ---------------------------------------------------------------
# CSV EXPORT COLUMN ORDER
# ---------------------------------------------------------------
CSV_COLUMNS = [
    "Export Date",
    "Super Stockist",
    "DB",
    "Product Code",
    "Product Name",
    "Sale Qty",
    "Sale Value",
    "Closing Qty",
    "Closing Value",
]

# ---------------------------------------------------------------
# STATUS ICONS (for Dashboard cards)
# ---------------------------------------------------------------
STATUS_ICON = {
    "Draft": "🟡",
    "Submitted": "🟢",
    "Modified After Submission": "🟠",
}
