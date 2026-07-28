"""
services/csv_export.py
-----------------------
Generates the CSV file described in the spec:

    Export Date | Super Stockist | DB | Product Code | Product Name |
    Sale Qty | Sale Value | Closing Qty | Closing Value

"Export Date" is stamped automatically at generation time.
"""

import csv
import os

from database.database import get_connection
from services.date_time import today_string
from utils.logger import log
from config import EXPORT_CSV_DIR
from utils.constants import CSV_COLUMNS


def generate_csv(filename: str = None) -> str:
    """
    Builds the CSV from every entry + entry_item currently saved in
    the database and writes it to /exports/csv/.

    Returns the full path to the generated file.
    """
    os.makedirs(EXPORT_CSV_DIR, exist_ok=True)

    if filename is None:
        filename = f"P2_SnS_Export_{today_string()}.csv"
    filepath = os.path.join(EXPORT_CSV_DIR, filename)

    conn = get_connection()
    rows = conn.execute("""
        SELECT e.ss_name, e.db_name,
               i.product_code, i.product_name,
               i.sale_qty, i.sale_value, i.closing_qty, i.closing_value
        FROM entry_items i
        JOIN entries e ON e.id = i.entry_id
        ORDER BY e.ss_name, e.db_name, i.product_name
    """).fetchall()

    export_date = today_string()

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(CSV_COLUMNS)

        for row in rows:
            writer.writerow([
                export_date,
                row["ss_name"],
                row["db_name"],
                row["product_code"],
                row["product_name"],
                row["sale_qty"],
                row["sale_value"],
                row["closing_qty"],
                row["closing_value"],
            ])

    log.info(f"CSV generated: {filepath} ({len(rows)} rows)")
    return filepath
