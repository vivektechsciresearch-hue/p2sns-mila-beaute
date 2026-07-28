"""
services/date_time.py
----------------------
All date/time formatting for the app goes through here, so the
format (e.g. "27-Jul-2026 04:15 PM") stays consistent everywhere:
Dashboard cards, CSV export, Audit info, etc.
"""

from datetime import datetime


# Change this ONE line if you want a different date/time display format.
DISPLAY_FORMAT = "%d-%b-%Y %I:%M %p"   # e.g. 27-Jul-2026 04:15 PM
EXPORT_DATE_FORMAT = "%d-%b-%Y"        # e.g. 27-Jul-2026


def now_string() -> str:
    """Current timestamp, stored in the DB and shown as 'Last Modified'."""
    return datetime.now().strftime(DISPLAY_FORMAT)


def today_string() -> str:
    """Used as the 'Export Date' column value in the generated CSV."""
    return datetime.now().strftime(EXPORT_DATE_FORMAT)
