"""
services/validation.py
-----------------------
Centralised validation rules, matching the spec's "Validation Rules"
section:
    - Duplicate SS + DB not allowed.
    - Duplicate Product under the same SS + DB not allowed.
    - Numeric input only.
    - Blank rows ignored.
    - Automatic totals while typing (handled in services/totals.py).

Screens should call these functions rather than re-implementing
the checks inline, so the rules stay identical everywhere.
"""

from utils.helper import is_numeric


def validate_row_numeric(sale_qty, sale_value, closing_qty, closing_value):
    """
    Returns (is_valid: bool, error_message: str).
    Checks that every numeric field in a product row is either
    blank or a valid number.
    """
    for label, value in [
        ("Sale Qty", sale_qty),
        ("Sale Value", sale_value),
        ("Closing Qty", closing_qty),
        ("Closing Value", closing_value),
    ]:
        if not is_numeric(value):
            return False, f"{label} must be a number."
    return True, ""


def is_row_blank(sale_qty, sale_value, closing_qty, closing_value) -> bool:
    """
    A row is considered 'blank' (and should be ignored/not saved)
    if ALL four numeric fields are empty.
    """
    fields = [sale_qty, sale_value, closing_qty, closing_value]
    return all((f is None or str(f).strip() == "") for f in fields)


def has_duplicate_products(product_ids: list) -> bool:
    """
    Given the list of product_ids currently in the grid, returns True
    if any product appears more than once (Duplicate Product under
    the same SS+DB not allowed).
    """
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False
