import gi
import os
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk

from omarchy_finder.ui.views.gallery import GalleryView

class OmarchyFinderWindow(Gtk.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_title("Omarchy-Finder")
        self.set_default_size(1024, 768)
        self.add_css_class("background")

        self.setup_headerbar()
        self.setup_ui()

    def setup_headerbar(self):
        self.headerbar = Gtk.HeaderBar()
        self.set_titlebar(self.headerbar)

        # Navigation controls
        nav_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        nav_box.add_css_class("linked")
        self.btn_back = Gtk.Button(icon_name="go-previous-symbolic")
        self.btn_forward = Gtk.Button(icon_name="go-next-symbolic")
        nav_box.append(self.btn_back)
        nav_box.append(self.btn_forward)
        self.headerbar.pack_start(nav_box)

        # Path Entry
        self.entry_path = Gtk.Entry()
        self.entry_path.set_placeholder_text("Suchen oder Pfad eingeben...")
        self.entry_path.set_width_chars(40)
        self.entry_path.set_text(os.path.expanduser("~"))
        self.entry_path.connect("activate", self.on_path_activated)
        self.headerbar.set_title_widget(self.entry_path)

        # View switchers
        view_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        view_box.add_css_class("linked")
        self.btn_view_gallery = Gtk.ToggleButton(icon_name="view-grid-symbolic")
        self.btn_view_gallery.set_active(True)
        self.btn_view_list = Gtk.ToggleButton(icon_name="view-list-symbolic")
        self.btn_view_columns = Gtk.ToggleButton(icon_name="view-column-symbolic")

        view_box.append(self.btn_view_gallery)
        view_box.append(self.btn_view_list)
        view_box.append(self.btn_view_columns)
        self.headerbar.pack_end(view_box)

        # Settings
        self.btn_settings = Gtk.Button(icon_name="emblem-system-symbolic")
        self.headerbar.pack_end(self.btn_settings)

    def on_path_activated(self, entry):
        path = entry.get_text()
        if os.path.exists(path):
            self.gallery_view.load_directory(path)

    def setup_ui(self):
        self.paned = Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL)
        self.set_child(self.paned)
        self.setup_sidebar()

        self.main_content_stack = Gtk.Stack()

        # Gallery View
        self.gallery_view = GalleryView()
        self.main_content_stack.add_named(self.gallery_view, "gallery")

        self.paned.set_end_child(self.main_content_stack)
        self.paned.set_position(240)

        # Load initial directory
        self.gallery_view.load_directory(self.entry_path.get_text())

    def setup_sidebar(self):
        sidebar_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        sidebar_box.add_css_class("macos-sidebar")
        sidebar_box.set_margin_start(10)
        sidebar_box.set_margin_end(10)
        sidebar_box.set_margin_top(10)

        lbl_fav = Gtk.Label(label="<b>Favoriten</b>", use_markup=True, xalign=0)
        sidebar_box.append(lbl_fav)

        fav_list = Gtk.ListBox()
        fav_list.add_css_class("navigation-sidebar")

        def add_sidebar_item(text, icon_name):
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            box.append(Gtk.Image.new_from_icon_name(icon_name))
            box.append(Gtk.Label(label=text))
            row = Gtk.ListBoxRow()
            row.set_child(box)
            fav_list.append(row)

        add_sidebar_item("Home", "user-home-symbolic")
        add_sidebar_item("Dokumente", "folder-documents-symbolic")
        sidebar_box.append(fav_list)

        scrolled_sidebar = Gtk.ScrolledWindow()
        scrolled_sidebar.set_child(sidebar_box)
        scrolled_sidebar.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.paned.set_start_child(scrolled_sidebar)
