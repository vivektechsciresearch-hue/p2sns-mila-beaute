"""
widgets/searchbox.py
---------------------
A plain search input with a magnifying-glass icon, used for the
"Search Product" bar above the Excel-style grid. Unlike
widgets/dropdown.py, this one does NOT open a dropdown menu -- it
just fires a callback so the caller can filter whatever list/grid
it's displaying.
"""

from kivymd.uix.textfield import MDTextField


class SearchBox(MDTextField):
    """
    Usage:
        SearchBox(hint_text="Search Product", on_query=my_filter_function)
    `on_query(text)` is called on every keystroke.
    """

    def __init__(self, hint_text="Search", on_query=None, **kwargs):
        super().__init__(hint_text=hint_text, mode="rectangle", icon_right="magnify", **kwargs)
        self.on_query_callback = on_query
        self.bind(text=self._fire_query)

    def _fire_query(self, instance, value):
        if self.on_query_callback:
            self.on_query_callback(value)
