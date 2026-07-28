"""
screens/new_entry.py
---------------------
Implements the "Entry Flow" from the spec:

    New Entry -> Select Super Stockist -> Select DB -> Product Entry

This single screen internally toggles between "Step 1: Select SS"
and "Step 2: Select DB" (rebuilding its own contents), rather than
being split into two separate Screen classes, since they're really
one continuous flow with shared Cancel/Back behaviour.
"""

from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel

from models.superstockist import get_all_super_stockists, search_super_stockists, add_super_stockist
from models.distributor import get_dbs_for_ss, search_dbs_for_ss, add_db
from models.entry import find_entry_by_ss_db, create_entry
from widgets.dropdown import SearchableDropdown
from widgets.dialogs import show_text_input_dialog
from widgets.buttons import SecondaryButton
from utils.constants import SCREEN_DASHBOARD, SCREEN_PRODUCT_ENTRY
from utils.logger import log


class NewEntryScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selected_ss = None  # dict {'id','name'} once chosen
        self.selected_db = None  # dict {'id','ss_id','name'} once chosen

        self.root_layout = MDBoxLayout(orientation="vertical", padding="16dp", spacing="12dp")
        self.add_widget(self.root_layout)

    def on_pre_enter(self, *args):
        # Always restart the flow fresh at Step 1 when this screen is opened.
        self.selected_ss = None
        self.selected_db = None
        self._show_step_1_select_ss()

    # -----------------------------------------------------------
    # STEP 1 -- Select Super Stockist
    # -----------------------------------------------------------
    def _show_step_1_select_ss(self):
        self.root_layout.clear_widgets()
        self.root_layout.add_widget(MDLabel(
            text="Step 1 - Select Super Stockist", font_style="H6", adaptive_height=True,
        ))

        dropdown = SearchableDropdown(
            hint_text="🔍 Search Super Stockist",
            search_function=search_super_stockists,
            on_select=self._on_ss_selected,
            on_other=self._on_ss_other,
            initial_results=get_all_super_stockists(),
        )
        self.root_layout.add_widget(dropdown)

        self.root_layout.add_widget(SecondaryButton(
            text="Cancel", on_release=lambda *_: self._go_to_dashboard(),
        ))

    def _on_ss_selected(self, ss: dict):
        self.selected_ss = ss
        self._show_step_2_select_db()

    def _on_ss_other(self):
        show_text_input_dialog(
            title="New Super Stockist",
            hint_text="Enter Super Stockist Name",
            on_submit=lambda name, _unused: self._create_and_select_ss(name),
        )

    def _create_and_select_ss(self, name: str):
        ss = add_super_stockist(name)
        log.info(f"Added new Super Stockist: {ss['name']}")
        self._on_ss_selected(ss)

    # -----------------------------------------------------------
    # STEP 2 -- Select DB (only DBs mapped to the chosen SS)
    # -----------------------------------------------------------
    def _show_step_2_select_db(self):
        self.root_layout.clear_widgets()
        self.root_layout.add_widget(MDLabel(
            text=f"Step 2 - Select DB\nSuper Stockist: {self.selected_ss['name']}",
            font_style="H6", adaptive_height=True,
        ))

        dropdown = SearchableDropdown(
            hint_text="🔍 Search DB",
            search_function=lambda q: search_dbs_for_ss(self.selected_ss["id"], q),
            on_select=self._on_db_selected,
            on_other=self._on_db_other,
            initial_results=get_dbs_for_ss(self.selected_ss["id"]),
        )
        self.root_layout.add_widget(dropdown)

        self.root_layout.add_widget(SecondaryButton(
            text="◀ Back", on_release=lambda *_: self._show_step_1_select_ss(),
        ))

    def _on_db_selected(self, db: dict):
        self.selected_db = db
        self._proceed_to_product_entry()

    def _on_db_other(self):
        show_text_input_dialog(
            title="New DB",
            hint_text="Enter DB Name",
            on_submit=lambda name, _unused: self._create_and_select_db(name),
        )

    def _create_and_select_db(self, name: str):
        db = add_db(self.selected_ss["id"], name)
        log.info(f"Added new DB: {db['name']} under {self.selected_ss['name']}")
        self._on_db_selected(db)

    # -----------------------------------------------------------
    # FINAL STEP -- create (or reuse) the entry, then go to grid
    # -----------------------------------------------------------
    def _proceed_to_product_entry(self):
        existing = find_entry_by_ss_db(self.selected_ss["id"], self.selected_db["id"])

        if existing:
            # Duplicate SS + DB not allowed as a NEW entry -- but the
            # user can still open the existing one to add/edit data.
            entry = existing
        else:
            entry = create_entry(
                self.selected_ss["id"], self.selected_ss["name"],
                self.selected_db["id"], self.selected_db["name"],
            )

        product_entry_screen = self.manager.get_screen(SCREEN_PRODUCT_ENTRY)
        product_entry_screen.load_entry(entry["id"])
        self.manager.current = SCREEN_PRODUCT_ENTRY

    def _go_to_dashboard(self):
        self.manager.current = SCREEN_DASHBOARD
