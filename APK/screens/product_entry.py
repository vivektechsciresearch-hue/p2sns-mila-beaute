"""
screens/product_entry.py
--------------------------
The Excel-style Product Entry Screen from the spec: shows the
Super Stockist + DB header, a searchable product grid, live totals,
and a SAVE button.

Both "Add DB Data" and "Edit" on the Dashboard, and the final step
of the New Entry flow, all land here via `load_entry(entry_id)`.
"""

from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from models.entry import get_entry, get_items_for_entry, save_entry_items, touch_entry_modified
from models.product import get_all_products, search_products, add_product
from widgets.product_table import ProductTable
from widgets.searchbox import SearchBox
from widgets.dialogs import show_text_input_dialog
from widgets.buttons import PrimaryButton, SecondaryButton
from utils.formatter import format_currency, format_qty
from utils.constants import SCREEN_DASHBOARD
from utils.logger import log
from config import STATUS_SUBMITTED


class ProductEntryScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.entry_id = None
        self.entry = None
        self.all_products = []

        self.root_layout = MDBoxLayout(orientation="vertical", padding="12dp", spacing="8dp")
        self.add_widget(self.root_layout)

    def load_entry(self, entry_id: str):
        """Called by Dashboard/NewEntry before navigating here."""
        self.entry_id = entry_id
        self._build_ui()

    def _build_ui(self):
        self.entry = get_entry(self.entry_id)
        self.all_products = get_all_products()
        existing_items = {i["product_id"]: i for i in get_items_for_entry(self.entry_id)}

        self.root_layout.clear_widgets()

        # --- Header: Super Stockist / DB ----------------------------
        self.root_layout.add_widget(MDLabel(
            text=f"Super Stockist : {self.entry['ss_name']}\nDB : {self.entry['db_name']}",
            adaptive_height=True,
        ))

        # --- Search bar ------------------------------------------------
        self.search_box = SearchBox(
            hint_text="🔍 Search Product", on_query=self._on_search,
        )
        self.root_layout.add_widget(self.search_box)

        # --- Grid --------------------------------------------------
        self._existing_items_cache = existing_items
        self.table = ProductTable(
            products=self.all_products,
            existing_items=existing_items,
            on_totals_changed=self._on_totals_changed,
        )
        self.root_layout.add_widget(self.table)

        # --- "Other (+)" quick-add product ------------------------
        self.root_layout.add_widget(SecondaryButton(
            text="➕ Add New Product",
            on_release=lambda *_: self._on_add_product(),
        ))

        # --- Totals row ---------------------------------------------
        self.totals_label = MDLabel(text="", adaptive_height=True)
        self.root_layout.add_widget(self.totals_label)
        self._on_totals_changed({
            "products_entered": len(existing_items),
            "total_sale_qty": sum(i["sale_qty"] for i in existing_items.values()),
            "total_sale_value": sum(i["sale_value"] for i in existing_items.values()),
            "total_closing_qty": sum(i["closing_qty"] for i in existing_items.values()),
            "total_closing_value": sum(i["closing_value"] for i in existing_items.values()),
        })

        # --- Save / Back buttons -------------------------------------
        button_row = MDBoxLayout(adaptive_height=True, spacing="8dp")
        button_row.add_widget(SecondaryButton(
            text="◀ Back", on_release=lambda *_: self._go_to_dashboard(),
        ))
        button_row.add_widget(PrimaryButton(
            text="SAVE", on_release=lambda *_: self._on_save(),
        ))
        self.root_layout.add_widget(button_row)

    # -----------------------------------------------------------
    # SEARCH
    # -----------------------------------------------------------
    def _on_search(self, query: str):
        filtered = search_products(query) if query.strip() else self.all_products
        self.table.set_products(filtered, self._existing_items_cache)

    # -----------------------------------------------------------
    # LIVE TOTALS
    # -----------------------------------------------------------
    def _on_totals_changed(self, totals: dict):
        self.totals_label.text = (
            f"Products Entered : {totals['products_entered']}\n"
            f"Total Sale Qty : {format_qty(totals['total_sale_qty'])}\n"
            f"Total Sale Value : {format_currency(totals['total_sale_value'])}\n"
            f"Total Closing Qty : {format_qty(totals['total_closing_qty'])}\n"
            f"Total Closing Value : {format_currency(totals['total_closing_value'])}"
        )

    # -----------------------------------------------------------
    # ADD NEW PRODUCT ("Other (+)")
    # -----------------------------------------------------------
    def _on_add_product(self):
        show_text_input_dialog(
            title="New Product",
            hint_text="Product Code",
            second_hint_text="Product Name",
            on_submit=self._create_product_and_refresh,
        )

    def _create_product_and_refresh(self, code: str, name: str):
        product = add_product(code, name)
        log.info(f"Added new product: {product['code']} - {product['name']}")
        self.all_products = get_all_products()
        self.table.set_products(self.all_products, self._existing_items_cache)

    # -----------------------------------------------------------
    # SAVE
    # -----------------------------------------------------------
    def _on_save(self):
        valid, message = self.table.validate_all()
        if not valid:
            log.error(f"Validation failed: {message}")
            # TODO: show this message in an MDSnackbar/toast for the user.
            return

        rows = self.table.get_non_blank_rows()  # blank rows ignored automatically

        # Convert typed strings -> numbers before saving.
        from utils.helper import safe_float
        items = []
        for r in rows:
            items.append({
                "product_id": r["product_id"],
                "product_code": r["product_code"],
                "product_name": r["product_name"],
                "sale_qty": safe_float(r["sale_qty"]),
                "sale_value": safe_float(r["sale_value"]),
                "closing_qty": safe_float(r["closing_qty"]),
                "closing_value": safe_float(r["closing_value"]),
            })

        save_entry_items(self.entry_id, items)
        was_submitted = self.entry["status"] == STATUS_SUBMITTED
        touch_entry_modified(self.entry_id, was_submitted)

        log.info(f"Saved {len(items)} product rows for entry {self.entry_id}")
        self._go_to_dashboard()

    def _go_to_dashboard(self):
        self.manager.current = SCREEN_DASHBOARD
