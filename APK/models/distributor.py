"""
models/distributor.py
----------------------
Database access for "DB" (Distributor) master data. Every DB is
mapped to exactly one Super Stockist (ss_id), matching the rule
in the spec: "Only DBs mapped to the selected SS are shown."
"""

from database.database import get_connection
from utils.helper import new_id, clean_text


def get_dbs_for_ss(ss_id: str):
    """Returns all DBs mapped to the given Super Stockist."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, ss_id, name FROM distributors WHERE ss_id = ? ORDER BY name ASC",
        (ss_id,),
    ).fetchall()
    return [dict(r) for r in rows]


def search_dbs_for_ss(ss_id: str, query: str):
    """Search box filtering within a single SS's mapped DBs."""
    conn = get_connection()
    like = f"%{query.strip()}%"
    rows = conn.execute(
        "SELECT id, ss_id, name FROM distributors WHERE ss_id = ? AND name LIKE ? ORDER BY name ASC",
        (ss_id, like),
    ).fetchall()
    return [dict(r) for r in rows]


def add_db(ss_id: str, name: str) -> dict:
    """
    Adds a new DB under the given Super Stockist (used when the user
    picks "Other (+)" on the Select DB screen). Returns existing
    record if that SS+DB name combination already exists.
    """
    name = clean_text(name)
    conn = get_connection()

    existing = conn.execute(
        "SELECT id, ss_id, name FROM distributors WHERE ss_id = ? AND name = ?",
        (ss_id, name),
    ).fetchone()
    if existing:
        return dict(existing)

    new_db_id = new_id()
    conn.execute(
        "INSERT INTO distributors (id, ss_id, name) VALUES (?, ?, ?)",
        (new_db_id, ss_id, name),
    )
    conn.commit()
    return {"id": new_db_id, "ss_id": ss_id, "name": name}
