"""
services/totals.py
-------------------
Calculates running totals for the Product Entry grid
("Automatic totals while typing" rule) and for Dashboard cards.
"""

from utils.helper import safe_float


def calculate_grid_totals(rows: list) -> dict:
    """
    `rows` = list of dicts with sale_qty / sale_value / closing_qty /
    closing_value (as typed, i.e. possibly strings). Ignores blank
    rows automatically since safe_float() treats blank as 0.

    Returns a dict with 'products_entered' (rows that have at least
    one non-blank numeric value) and the 4 summed totals.
    """
    total_sale_qty = 0.0
    total_sale_value = 0.0
    total_closing_qty = 0.0
    total_closing_value = 0.0
    products_entered = 0

    for row in rows:
        sq = safe_float(row.get("sale_qty"))
        sv = safe_float(row.get("sale_value"))
        cq = safe_float(row.get("closing_qty"))
        cv = safe_float(row.get("closing_value"))

        if sq or sv or cq or cv:
            products_entered += 1

        total_sale_qty += sq
        total_sale_value += sv
        total_closing_qty += cq
        total_closing_value += cv

    return {
        "products_entered": products_entered,
        "total_sale_qty": total_sale_qty,
        "total_sale_value": total_sale_value,
        "total_closing_qty": total_closing_qty,
        "total_closing_value": total_closing_value,
    }
