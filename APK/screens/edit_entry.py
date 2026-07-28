"""
screens/edit_entry.py
-----------------------
Per the spec's "Edit Existing Entry" section:

    Dashboard -> ABC Traders -> Delhi DB -> Edit
    The original data opens for editing.
    When saved: Last Modified Date updates automatically,
    Created Date remains unchanged.

Editing an entry uses EXACTLY the same Excel-style grid as adding
new data (screens/product_entry.py) -- there is no separate UI for
"edit" vs "add", only different starting data (pre-filled values).

This file is kept as its own module (matching the project's folder
structure / future roadmap) as a place to add edit-only behaviour
later -- e.g. a read-only "view submitted data" mode, or an extra
confirmation step before editing a Submitted entry. For now it
simply delegates to ProductEntryScreen so both flows can never
drift out of sync.

USAGE:
    edit_screen = manager.get_screen(SCREEN_EDIT_ENTRY)
    edit_screen.load_entry(entry_id)
    manager.current = SCREEN_EDIT_ENTRY
"""

from screens.product_entry import ProductEntryScreen


class EditEntryScreen(ProductEntryScreen):
    """
    Currently identical behaviour to ProductEntryScreen. Kept as a
    separate class (rather than just reusing ProductEntryScreen
    directly under two names) so you can override/extend
    edit-specific behaviour here in future without touching the
    "Add DB Data" flow.
    """
    pass
