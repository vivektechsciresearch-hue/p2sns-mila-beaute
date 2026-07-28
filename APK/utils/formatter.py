"""
utils/formatter.py
-------------------
Formatting helpers so numbers/dates look the same everywhere in
the app (Dashboard cards, Product Entry totals, CSV export, etc).
"""


def format_currency(amount) -> str:
    """
    Formats a number the "Indian" way, e.g. 118720 -> "₹1,18,720".
    Edit the symbol below if you need a different currency.
    """
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        amount = 0.0

    is_negative = amount < 0
    amount = abs(amount)

    # Split into whole/decimal parts (we only show whole rupees here,
    # matching the mock-up which shows values like ₹38,450).
    whole = str(int(round(amount)))

    if len(whole) <= 3:
        grouped = whole
    else:
        last3 = whole[-3:]
        rest = whole[:-3]
        # Insert a comma every 2 digits for the remaining part (Indian format)
        parts = []
        while len(rest) > 2:
            parts.insert(0, rest[-2:])
            rest = rest[:-2]
        if rest:
            parts.insert(0, rest)
        grouped = ",".join(parts) + "," + last3

    result = f"₹{grouped}"
    return f"-{result}" if is_negative else result


def format_qty(value) -> str:
    """Formats a quantity as a plain integer string, e.g. 245."""
    try:
        return str(int(round(float(value))))
    except (TypeError, ValueError):
        return "0"
