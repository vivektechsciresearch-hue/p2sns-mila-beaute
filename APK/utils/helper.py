"""
utils/helper.py
----------------
Small, generic helper functions used across the app.
Add any new "utility" function here instead of copy-pasting
logic into multiple screens.
"""

import uuid
import re


def new_id() -> str:
    """
    Generates a short unique ID (used as primary key for local
    records such as a new Super Stockist / DB / Product added
    through "Other (+)").
    """
    return uuid.uuid4().hex[:12]


def is_numeric(value: str) -> bool:
    """
    Returns True if the given string can be safely converted to a
    number (int or float). Used by product_table.py to validate
    Sale Qty / Sale Value / Closing Qty / Closing Value inputs.

    Empty string is treated as valid (blank rows are ignored, per
    the "Blank rows ignored" validation rule in the spec).
    """
    if value is None or value.strip() == "":
        return True
    return bool(re.match(r"^-?\d+(\.\d+)?$", value.strip()))


def safe_float(value: str, default: float = 0.0) -> float:
    """Converts a string to float, returning `default` if blank/invalid."""
    try:
        if value is None or str(value).strip() == "":
            return default
        return float(value)
    except (ValueError, TypeError):
        return default


def clean_text(value: str) -> str:
    """Trims whitespace and collapses internal double spaces."""
    if not value:
        return ""
    return re.sub(r"\s+", " ", value.strip())
