"""
widgets/product_table.py
-------------------------
The Excel-style grid used on the Product Entry Screen:

    | Product | Sale Qty | Sale Value | Closing Qty | Closing Value |

Each row = one product. Typing a number in any cell instantly
recalculates the totals (calls `on_totals_changed`).

This widget purposely keeps things simple (a scrollable list of
rows built from GridLayout) rather than trying to force KivyMD's
MDDataTable into an editable shape -- editable-cell data tables are
notoriously fiddly, so a hand-rolled grid is more reliable and much
easier for you to extend later (e.g. add a new column).
"""

from kivy.uix.scrollview import ScrollView
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout

from services.validation import validate_row_numeric, is_row_blank
from services.totals import calculate_grid_totals
from utils.constants import PRODUCT_GRID_COLUMNS


class ProductRow(MDBoxLayout):
    """One editable row: product name label + 4 numeric inputs."""

    def __init__(self, product: dict, existing_item: dict, on_change, **kwargs):
        super().__init__(orientation="horizontal", adaptive_height=True,
                          spacing="4dp", **kwargs)
        self.product = product  # {'id', 'code', 'name'}
        self.on_change_callback = on_change

        self.add_widget(MDLabel(
            text=product["name"], size_hint_x=0.28, adaptive_height=True,
        ))

        existing_item = existing_item or {}

        self.sale_qty_field = self._make_input(existing_item.get("sale_qty"))
        self.sale_value_field = self._make_input(existing_item.get("sale_value"))
        self.closing_qty_field = self._make_input(existing_item.get("closing_qty"))
        self.closing_value_field = self._make_input(existing_item.get("closing_value"))

        for field in (self.sale_qty_field, self.sale_value_field,
                      self.closing_qty_field, self.closing_value_field):
            self.add_widget(field)

    def _make_input(self, initial_value):
        text = "" if not initial_value else str(initial_value)
        field = MDTextField(
            text=text,
            input_filter=None,  # we validate manually so we can show our own error text
            size_hint_x=0.18,
        )
        field.bind(text=lambda *_: self.on_change_callback())
        return field

    def get_values(self):
        """Returns the raw (string) values currently typed in this row."""
        return {
            "product_id": self.product["id"],
            "product_code": self.product["code"],
            "product_name": self.product["name"],
            "sale_qty": self.sale_qty_field.text,
            "sale_value": self.sale_value_field.text,
            "closing_qty": self.closing_qty_field.text,
            "closing_value": self.closing_value_field.text,
        }

    def validate(self):
        v = self.get_values()
        return validate_row_numeric(
            v["sale_qty"], v["sale_value"], v["closing_qty"], v["closing_value"]
        )

    def is_blank(self):
        v = self.get_values()
        return is_row_blank(
            v["sale_qty"], v["sale_value"], v["closing_qty"], v["closing_value"]
        )


class ProductTable(ScrollView):
    """
    The full scrollable grid: header row + one ProductRow per product
    currently shown (after search filtering).

    `products`       -> list of product dicts to show as rows
    `existing_items`  -> {product_id: item_dict} to pre-fill saved values
    `on_totals_changed(totals_dict)` -> called live as the user types
    """

    def __init__(self, products: list, existing_items: dict, on_totals_changed,
                 **kwargs):
        super().__init__(**kwargs)
        self.on_totals_changed_callback = on_totals_changed
        self.rows = []

        self.container = MDGridLayout(cols=1, adaptive_height=True, spacing="6dp")
        self.add_widget(self.container)

        self._build_header()
        self.set_products(products, existing_items)

    def _build_header(self):
        header = MDBoxLayout(orientation="horizontal", adaptive_height=True)
        widths = [0.28, 0.18, 0.18, 0.18, 0.18]
        for col_name, w in zip(PRODUCT_GRID_COLUMNS, widths):
            header.add_widget(MDLabel(text=col_name, bold=True, size_hint_x=w,
                                       adaptive_height=True))
        self.container.add_widget(header)

    def set_products(self, products: list, existing_items: dict):
        """(Re)builds the row list -- called on initial load and whenever
        the search box filters the product list."""
        # Remove old rows (keep header, which is container's first child).
        for row in self.rows:
            self.container.remove_widget(row)
        self.rows = []

        for product in products:
            existing = existing_items.get(product["id"])
            row = ProductRow(product, existing, on_change=self._recalculate)
            self.container.add_widget(row)
            self.rows.append(row)

        self._recalculate()

    def _recalculate(self):
        values = [r.get_values() for r in self.rows]
        totals = calculate_grid_totals(values)
        self.on_totals_changed_callback(totals)

    def validate_all(self):
        """Returns (is_valid, error_message) checking every row."""
        for row in self.rows:
            valid, message = row.validate()
            if not valid:
                return False, f"{row.product['name']}: {message}"
        return True, ""

    def get_non_blank_rows(self):
        """Returns the list of row-value dicts, skipping blank rows
        (per the 'Blank rows ignored' rule)."""
        result = []
        for row in self.rows:
            if row.is_blank():
                continue
            result.append(row.get_values())
        return result
