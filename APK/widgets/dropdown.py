"""
widgets/dropdown.py
--------------------
A reusable "searchable dropdown" -- a text field that, as you type,
shows a filtered list of matching options below it. Used for:
    - Select Super Stockist
    - Select DB
    - Select Product (inside the product grid)

An "Other (+)" option is always appended at the bottom of the
filtered results, per the spec, so the user can add a brand-new
value on the fly.

HOW TO USE:
    dropdown = SearchableDropdown(
        hint_text="Search Super Stockist",
        search_function=lambda q: search_super_stockists(q),
        on_select=lambda item: print("picked", item),
        on_other=lambda: print("user chose Other (+)"),
    )
`search_function(query)` must return a list of dicts each containing
at least a "name" key (and any other keys you want back in on_select).
"""

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.menu import MDDropdownMenu

from utils.constants import OTHER_OPTION


class SearchableDropdown(MDBoxLayout):
    """
    A text input that opens a dropdown menu of filtered results
    every time the user types, plus an "Other (+)" option at the end.
    """

    def __init__(self, hint_text, search_function, on_select, on_other,
                 initial_results=None, **kwargs):
        super().__init__(orientation="vertical", adaptive_height=True, **kwargs)

        self.search_function = search_function
        self.on_select_callback = on_select
        self.on_other_callback = on_other

        self.text_field = MDTextField(
            hint_text=hint_text,
            mode="rectangle",
        )
        self.text_field.bind(text=self._on_text_changed)
        self.add_widget(self.text_field)

        self.menu = None

        # Show initial (unfiltered) results immediately if provided,
        # e.g. show all Super Stockists before the user types anything.
        if initial_results is not None:
            self._show_results(initial_results)

    def _on_text_changed(self, instance, value):
        results = self.search_function(value)
        self._show_results(results)

    def _show_results(self, results):
        menu_items = []

        for item in results:
            menu_items.append({
                "text": item["name"],
                "on_release": lambda x=item: self._select(x),
            })

        # Always add "Other (+)" at the end so a new value can be added.
        menu_items.append({
            "text": OTHER_OPTION,
            "on_release": self._choose_other,
        })

        if self.menu:
            self.menu.dismiss()

        self.menu = MDDropdownMenu(
            caller=self.text_field,
            items=menu_items,
            max_height="200dp",
        )
        self.menu.open()

    def _select(self, item):
        self.text_field.text = item["name"]
        if self.menu:
            self.menu.dismiss()
        self.on_select_callback(item)

    def _choose_other(self, *args):
        if self.menu:
            self.menu.dismiss()
        self.on_other_callback()
