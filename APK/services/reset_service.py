"""
services/reset_service.py
--------------------------
Handles the "Reset All Data" action.

IMPORTANT: This file does NOT show the confirmation dialog itself
-- that's a UI concern, handled by widgets/dialogs.py + the
Dashboard screen. This file only performs the actual deletion once
the user has confirmed, keeping "are you sure?" UI logic separate
from the "do the deletion" data logic.
"""

from models.entry import delete_all_entries
from utils.logger import log


def reset_all_entries():
    """
    Deletes every saved Entry + its product rows.
    Master data (Super Stockists / DBs / Products) is intentionally
    KEPT, since re-adding masters every time would be painful for
    the Sales Officer. Only transactional entry data is wiped.
    """
    delete_all_entries()
    log.info("All entry data has been reset (masters were kept).")
