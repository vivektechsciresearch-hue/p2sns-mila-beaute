"""
models/product.py
------------------
Database access for the Product master.
"""

from database.database import get_connection
from utils.helper import new_id, clean_text


def get_all_products():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, code, name FROM products ORDER BY name ASC"
    ).fetchall()
    return [dict(r) for r in rows]


def search_products(query: str):
    """Search box filtering, matches against both code and name,
    e.g. searching '110' or 'lip' both work."""
    conn = get_connection()
    like = f"%{query.strip()}%"
    rows = conn.execute(
        "SELECT id, code, name FROM products WHERE code LIKE ? OR name LIKE ? ORDER BY name ASC",
        (like, like),
    ).fetchall()
    return [dict(r) for r in rows]


def add_product(code: str, name: str) -> dict:
    """
    Adds a new product (used when the user picks "Other (+)" while
    entering a product row). Product code must be unique.
    """
    code = clean_text(code)
    name = clean_text(name)
    conn = get_connection()

    existing = conn.execute(
        "SELECT id, code, name FROM products WHERE code = ?", (code,)
    ).fetchone()
    if existing:
        return dict(existing)

    new_product_id = new_id()
    conn.execute(
        "INSERT INTO products (id, code, name) VALUES (?, ?, ?)",
        (new_product_id, code, name),
    )
    conn.commit()
    return {"id": new_product_id, "code": code, "name": name}
