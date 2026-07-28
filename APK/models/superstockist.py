"""
models/superstockist.py
------------------------
All database access related to "Super Stockist" master data lives
here. Screens should call these functions instead of writing raw
SQL directly, so the query logic stays in one place.
"""

from database.database import get_connection
from utils.helper import new_id, clean_text


def get_all_super_stockists():
    """Returns list of dicts: [{'id':..., 'name':...}, ...] sorted A-Z."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, name FROM super_stockists ORDER BY name ASC"
    ).fetchall()
    return [dict(r) for r in rows]


def search_super_stockists(query: str):
    """Case-insensitive partial-match search, used by the searchable
    dropdown on 'Select Super Stockist' screen."""
    conn = get_connection()
    like = f"%{query.strip()}%"
    rows = conn.execute(
        "SELECT id, name FROM super_stockists WHERE name LIKE ? ORDER BY name ASC",
        (like,),
    ).fetchall()
    return [dict(r) for r in rows]


def add_super_stockist(name: str) -> dict:
    """
    Adds a new Super Stockist (used when the user picks "Other (+)").
    Returns the created record. If the name already exists, returns
    the existing record instead of creating a duplicate.
    """
    name = clean_text(name)
    conn = get_connection()

    existing = conn.execute(
        "SELECT id, name FROM super_stockists WHERE name = ?", (name,)
    ).fetchone()
    if existing:
        return dict(existing)

    new_ss_id = new_id()
    conn.execute(
        "INSERT INTO super_stockists (id, name) VALUES (?, ?)", (new_ss_id, name)
    )
    conn.commit()
    return {"id": new_ss_id, "name": name}
