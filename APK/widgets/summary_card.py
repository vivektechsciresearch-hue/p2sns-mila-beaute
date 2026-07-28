"""
widgets/summary_card.py
------------------------
Two card widgets used on the Dashboard:

1. EntryCard      -> one card per saved SS+DB entry (with Add DB
                      Data / Edit buttons), matching the
                      "ABC Traders / Delhi DB" cards in the mock-up.
2. GrandSummaryCard -> the single card at the bottom showing totals
                        across ALL entries.
"""

from kivymd.uix.card import MDCard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from utils.formatter import format_currency, format_qty
from utils.constants import STATUS_ICON
from widgets.buttons import SecondaryButton


class EntryCard(MDCard):
    """
    A single Dashboard card for one SS+DB entry.

    `entry`  -> dict from models.entry.get_entry()
    `totals` -> dict from models.entry.get_entry_totals()
    `on_add_db_data` / `on_edit` -> callbacks fired with `entry` when
        their respective buttons are tapped.
    """

    def __init__(self, entry: dict, totals: dict, on_add_db_data, on_edit, **kwargs):
        super().__init__(
            orientation="vertical",
            padding="12dp",
            spacing="6dp",
            size_hint_y=None,
            height="230dp",
            elevation=2,
            **kwargs,
        )

        title = MDLabel(
            text=f"{entry['ss_name']}\n{entry['db_name']} DB",
            bold=True,
            adaptive_height=True,
        )
        self.add_widget(title)

        self.add_widget(MDLabel(
            text=f"Products : {totals['product_count']}",
            adaptive_height=True,
        ))

        self.add_widget(MDLabel(
            text=(f"Sale Qty : {format_qty(totals['sale_qty'])}   "
                  f"Sale Value : {format_currency(totals['sale_value'])}"),
            adaptive_height=True,
        ))

        self.add_widget(MDLabel(
            text=(f"Closing Qty : {format_qty(totals['closing_qty'])}   "
                  f"Closing Value : {format_currency(totals['closing_value'])}"),
            adaptive_height=True,
        ))

        icon = STATUS_ICON.get(entry["status"], "")
        self.add_widget(MDLabel(
            text=f"Last Modified: {entry['modified_date']}\nStatus : {icon} {entry['status']}",
            adaptive_height=True,
            font_style="Caption",
        ))

        button_row = MDBoxLayout(adaptive_height=True, spacing="8dp")
        button_row.add_widget(SecondaryButton(
            text="➕ Add DB Data",
            on_release=lambda *_: on_add_db_data(entry),
        ))
        button_row.add_widget(SecondaryButton(
            text="✏ Edit",
            on_release=lambda *_: on_edit(entry),
        ))
        self.add_widget(button_row)


class GrandSummaryCard(MDCard):
    """The single 'Summary' card at the bottom of the Dashboard,
    showing totals across every entry."""

    def __init__(self, summary: dict, **kwargs):
        super().__init__(
            orientation="vertical",
            padding="12dp",
            spacing="4dp",
            size_hint_y=None,
            height="220dp",
            elevation=1,
            **kwargs,
        )

        self.add_widget(MDLabel(text="Summary", bold=True, adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total SS Covered : {summary['total_ss']}", adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total DB Covered : {summary['total_db']}", adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total Products : {summary['total_products']}", adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total Sale Qty : {format_qty(summary['total_sale_qty'])}",
            adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total Sale Value : {format_currency(summary['total_sale_value'])}",
            adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total Closing Qty : {format_qty(summary['total_closing_qty'])}",
            adaptive_height=True))
        self.add_widget(MDLabel(
            text=f"Total Closing Value : {format_currency(summary['total_closing_value'])}",
            adaptive_height=True))
