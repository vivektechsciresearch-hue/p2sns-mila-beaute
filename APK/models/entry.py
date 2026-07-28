"""
models/entry.py
----------------
An "Entry" = one Super Stockist + one DB combination (e.g.
"ABC Traders - Delhi DB"). Each Entry contains many "entry_items"
(one row per product), which is what the Product Entry Screen
edits.

This file is the heart of the app's data layer -- Dashboard,
New Entry, Product Entry and Edit Entry screens all go through
these functions rather than touching SQL directly.
"""

from database.database import get_connection
from utils.helper import new_id
from services.date_time import now_string
from config import STATUS_DRAFT, STATUS_MODIFIED


# ---------------------------------------------------------------
# ENTRY (header) LEVEL
# ---------------------------------------------------------------

def get_all_entries():
    """Used by the Dashboard to list every saved SS+DB entry card."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM entries ORDER BY modified_date DESC"
    ).fetchall()
    return [dict(r) for r in rows]


def get_entry(entry_id: str):
    conn = get_connection()
    row = conn.execute("SELECT * FROM entries WHERE id = ?", (entry_id,)).fetchone()
    return dict(row) if row else None


def find_entry_by_ss_db(ss_id: str, db_id: str):
    """Used to enforce the 'Duplicate SS + DB not allowed' rule."""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM entries WHERE ss_id = ? AND db_id = ?", (ss_id, db_id)
    ).fetchone()
    return dict(row) if row else None


def create_entry(ss_id: str, ss_name: str, db_id: str, db_name: str) -> dict:
    """
    Creates a new (empty) entry header for a SS+DB combination.
    Raises ValueError if that combination already exists (duplicate
    check happens here AND should also be checked in the UI before
    calling this, so the user gets an immediate friendly message).
    """
    if find_entry_by_ss_db(ss_id, db_id):
        raise ValueError("An entry for this Super Stockist + DB already exists.")

    conn = get_connection()
    entry_id = new_id()
    now = now_string()
    conn.execute(
        """INSERT INTO entries
           (id, ss_id, ss_name, db_id, db_name, status, created_date, modified_date)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (entry_id, ss_id, ss_name, db_id, db_name, STATUS_DRAFT, now, now),
    )
    conn.commit()
    return get_entry(entry_id)


def touch_entry_modified(entry_id: str, was_submitted: bool):
    """
    Updates 'Last Modified Date' whenever an entry is saved.
    If the entry was already Submitted, status flips to
    'Modified After Submission' (per the Audit Information rule).
    Created Date is intentionally left untouched.
    """
    conn = get_connection()
    new_status = STATUS_MODIFIED if was_submitted else None
    now = now_string()

    if new_status:
        conn.execute(
            "UPDATE entries SET modified_date = ?, status = ? WHERE id = ?",
            (now, new_status, entry_id),
        )
    else:
        conn.execute(
            "UPDATE entries SET modified_date = ? WHERE id = ?", (now, entry_id)
        )
    conn.commit()


def set_entry_status(entry_id: str, status: str):
    """Explicitly change status, e.g. Draft -> Submitted."""
    conn = get_connection()
    conn.execute("UPDATE entries SET status = ? WHERE id = ?", (status, entry_id))
    conn.commit()


def delete_all_entries():
    """Used by 'Reset All Data'. Wipes entries + their line items,
    but keeps master data (SS/DB/Product) intact."""
    conn = get_connection()
    conn.execute("DELETE FROM entry_items")
    conn.execute("DELETE FROM entries")
    conn.commit()


# ---------------------------------------------------------------
# ENTRY ITEM (product row) LEVEL
# ---------------------------------------------------------------

def get_items_for_entry(entry_id: str):
    """Returns all product rows for a given entry (for Product Entry
    / Edit Entry screens to pre-fill the grid)."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM entry_items WHERE entry_id = ? ORDER BY product_name ASC",
        (entry_id,),
    ).fetchall()
    return [dict(r) for r in rows]


def save_entry_items(entry_id: str, items: list):
    """
    Replaces all product rows for an entry with the given list.
    `items` = list of dicts, each with:
        product_id, product_code, product_name,
        sale_qty, sale_value, closing_qty, closing_value

    We simply delete-and-reinsert on every Save -- simplest approach
    for a grid-style editor and avoids tricky partial-update bugs.
    (Blank rows should already be filtered out by the caller, per
    the "Blank rows ignored" validation rule.)
    """
    conn = get_connection()
    conn.execute("DELETE FROM entry_items WHERE entry_id = ?", (entry_id,))

    for item in items:
        conn.execute(
            """INSERT INTO entry_items
               (id, entry_id, product_id, product_code, product_name,
                sale_qty, sale_value, closing_qty, closing_value)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                new_id(),
                entry_id,
                item["product_id"],
                item["product_code"],
                item["product_name"],
                item.get("sale_qty", 0),
                item.get("sale_value", 0),
                item.get("closing_qty", 0),
                item.get("closing_value", 0),
            ),
        )
    conn.commit()


# ---------------------------------------------------------------
# DASHBOARD SUMMARY
# ---------------------------------------------------------------

def get_dashboard_summary():
    """
    Returns the aggregate numbers shown at the bottom of the
    Dashboard: total SS covered, total DB covered, total products,
    total sale qty/value, total closing qty/value.
    """
    conn = get_connection()

    ss_count = conn.execute(
        "SELECT COUNT(DISTINCT ss_id) as cnt FROM entries"
    ).fetchone()["cnt"]

    db_count = conn.execute(
        "SELECT COUNT(DISTINCT db_id) as cnt FROM entries"
    ).fetchone()["cnt"]

    totals = conn.execute("""
        SELECT
            COUNT(*) as product_rows,
            COALESCE(SUM(sale_qty), 0) as sale_qty,
            COALESCE(SUM(sale_value), 0) as sale_value,
            COALESCE(SUM(closing_qty), 0) as closing_qty,
            COALESCE(SUM(closing_value), 0) as closing_value
        FROM entry_items
    """).fetchone()

    return {
        "total_ss": ss_count,
        "total_db": db_count,
        "total_products": totals["product_rows"],
        "total_sale_qty": totals["sale_qty"],
        "total_sale_value": totals["sale_value"],
        "total_closing_qty": totals["closing_qty"],
        "total_closing_value": totals["closing_value"],
    }


def get_entry_totals(entry_id: str):
    """Per-entry totals, shown on each Dashboard card."""
    conn = get_connection()
    row = conn.execute("""
        SELECT
            COUNT(*) as product_count,
            COALESCE(SUM(sale_qty), 0) as sale_qty,
            COALESCE(SUM(sale_value), 0) as sale_value,
            COALESCE(SUM(closing_qty), 0) as closing_qty,
            COALESCE(SUM(closing_value), 0) as closing_value
        FROM entry_items WHERE entry_id = ?
    """, (entry_id,)).fetchone()
    return dict(row)
