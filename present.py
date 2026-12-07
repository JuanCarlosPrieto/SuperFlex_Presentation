"""Launch Pympress with notes, current slide and next slide visible."""

from copy import deepcopy

from pympress.config import Config
from pympress.__main__ import main


original_load = Config.load_window_layouts
original_save = Config.save_config


def load_layout(self):
    """Use a local layout while retaining the user's original notes layout."""
    original_load(self)
    self.original_note_pages = deepcopy(self.layout["note_pages"])
    self.update_layout_tree("note_pages", {
        "resizeable": True,
        "orientation": "horizontal",
        "proportions": [0.6, 0.4],
        "children": ["notes", {
            "resizeable": False,
            "orientation": "vertical",
            "children": ["current", "next", "annotations"],
        }],
    })


def save_layout(self):
    """Save other preferences without changing the standard notes layout."""
    self.layout["note_pages"] = self.original_note_pages
    original_save(self)


Config.widget_reqs["note_pages"] = ({"notes", "next", "annotations"}, {"current"})
Config.load_window_layouts = load_layout
Config.save_config = save_layout

if __name__ == "__main__":
    main()
