"""
screens/dashboard.py
---------------------
The Home Dashboard (Screen 2 in the mock-up):
    - "New Entry" button -> starts the Select SS -> Select DB -> flow.
    - A card per saved entry, with "Add DB Data" / "Edit" buttons.
    - A Summary card with grand totals.
    - Generate CSV / Share CSV / Reset All Data buttons.
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.scrollview import ScrollView
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from models.entry import get_all_entries, get_entry_totals, get_dashboard_summary
from services.csv_export import generate_csv
from services.share_file import share_csv
from services.reset_service import reset_all_entries
from widgets.buttons import PrimaryButton, DangerButton
from widgets.summary_card import EntryCard, GrandSummaryCard
from widgets.dialogs import show_confirm_dialog
from utils.constants import SCREEN_NEW_ENTRY, SCREEN_PRODUCT_ENTRY
from utils.logger import log


class DashboardScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root_layout = MDBoxLayout(orientation="vertical")
        self.add_widget(self.root_layout)
        self._build_static_ui()

    # -----------------------------------------------------------
    # UI CONSTRUCTION
    # -----------------------------------------------------------
    def _build_static_ui(self):
        """Builds the parts of the screen that never change: the
        title bar and action buttons. The entry-card list is
        rebuilt every time the screen is shown (see on_pre_enter)."""
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(MDLabel(
            text="🏢 P2 SnS - Mila Beaute",
            font_style="H6",
            bold=True,
            adaptive_height=True,
            padding=("12dp", "12dp"),
        ))

        self.root_layout.add_widget(PrimaryButton(
            text="➕ New Entry",
            on_release=lambda *_: self._go_to_new_entry(),
            size_hint_y=None,
            height="48dp",
        ))

        # Scrollable area holding entry cards + summary card.
        self.scroll = ScrollView()
        self.cards_container = MDBoxLayout(
            orientation="vertical", spacing="12dp", padding="12dp",
            adaptive_height=True,
        )
        self.scroll.add_widget(self.cards_container)
        self.root_layout.add_widget(self.scroll)

        # Bottom action bar: Generate CSV / Share CSV / Reset All Data.
        action_bar = MDBoxLayout(
            orientation="vertical", spacing="6dp", padding="12dp",
            adaptive_height=True,
        )
        action_bar.add_widget(PrimaryButton(
            text="📄 Generate CSV", on_release=lambda *_: self._on_generate_csv(),
        ))
        action_bar.add_widget(PrimaryButton(
            text="📤 Share CSV", on_release=lambda *_: self._on_share_csv(),
        ))
        action_bar.add_widget(DangerButton(
            text="🗑 Reset All Data", on_release=lambda *_: self._on_reset_clicked(),
        ))
        self.root_layout.add_widget(action_bar)

    def on_pre_enter(self, *args):
        """Refresh the entry cards + summary every time the Dashboard
        is shown, so newly saved data always appears immediately."""
        self._refresh_entry_cards()

    def _refresh_entry_cards(self):
        self.cards_container.clear_widgets()

        entries = get_all_entries()
        if not entries:
            self.cards_container.add_widget(MDLabel(
                text="No entries yet. Tap 'New Entry' to get started.",
                halign="center", adaptive_height=True,
            ))
        else:
            for entry in entries:
                totals = get_entry_totals(entry["id"])
                self.cards_container.add_widget(EntryCard(
                    entry=entry,
                    totals=totals,
                    on_add_db_data=self._on_add_db_data,
                    on_edit=self._on_edit_entry,
                ))

        summary = get_dashboard_summary()
        self.cards_container.add_widget(GrandSummaryCard(summary))

    # -----------------------------------------------------------
    # ACTIONS
    # -----------------------------------------------------------
    def _go_to_new_entry(self):
        self.manager.current = SCREEN_NEW_ENTRY

    def _on_add_db_data(self, entry: dict):
        """'Add DB Data' opens the Product Entry grid for an
        existing entry (same as editing it)."""
        product_entry_screen = self.manager.get_screen(SCREEN_PRODUCT_ENTRY)
        product_entry_screen.load_entry(entry["id"])
        self.manager.current = SCREEN_PRODUCT_ENTRY

    def _on_edit_entry(self, entry: dict):
        product_entry_screen = self.manager.get_screen(SCREEN_PRODUCT_ENTRY)
        product_entry_screen.load_entry(entry["id"])
        self.manager.current = SCREEN_PRODUCT_ENTRY

    def _on_generate_csv(self):
        path = generate_csv()
        log.info(f"CSV ready at {path}")
        # TODO: show a small MDSnackbar/toast confirming success if desired.

    def _on_share_csv(self):
        path = generate_csv()  # always export the latest data before sharing
        share_csv(path)

    def _on_reset_clicked(self):
        show_confirm_dialog(
            title="⚠ Warning",
            message=("You are about to delete all saved data.\n"
                      "This action cannot be undone.\n"
                      "You will need to enter all data again."),
            on_confirm=self._perform_reset,
        )

    def _perform_reset(self):
        reset_all_entries()
        self._refresh_entry_cards()
