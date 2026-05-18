import gi
import os
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gdk, Pango

from omarchy_finder.ui.views.gallery import GalleryView

class OmarchyFinderWindow(Gtk.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_title("Omarchy-Finder")
        self.set_default_size(1024, 768)
        self.add_css_class("background")

        # Disable standard GTK window decorations to replace with macOS dots
        # self.set_decorated(False) # Wait, keeping decorated might be safer for window manager, let's just hide the headerbar buttons

        # Main layout
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.set_child(self.main_box)

        self.setup_headerbar()
        self.setup_ui()
        self.setup_statusbar()

    def setup_headerbar(self):
        self.headerbar = Gtk.HeaderBar()
        self.headerbar.set_show_title_buttons(False) # Hide standard buttons
        self.set_titlebar(self.headerbar)

        # macOS Window Controls
        mac_ctrl_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        mac_ctrl_box.set_margin_start(4)
        mac_ctrl_box.set_margin_end(16)
        mac_ctrl_box.set_valign(Gtk.Align.CENTER)

        btn_close = Gtk.Button()
        btn_close.add_css_class("mac-btn")
        btn_close.add_css_class("mac-btn-close")
        btn_min = Gtk.Button()
        btn_min.add_css_class("mac-btn")
        btn_min.add_css_class("mac-btn-min")
        btn_max = Gtk.Button()
        btn_max.add_css_class("mac-btn")
        btn_max.add_css_class("mac-btn-max")

        mac_ctrl_box.append(btn_close)
        mac_ctrl_box.append(btn_min)
        mac_ctrl_box.append(btn_max)
        self.headerbar.pack_start(mac_ctrl_box)

        # Navigation controls (Arrows)
        nav_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        btn_back = Gtk.Button(icon_name="go-previous-symbolic")
        btn_back.add_css_class("header-btn")
        btn_forward = Gtk.Button(icon_name="go-next-symbolic")
        btn_forward.add_css_class("header-btn")
        nav_box.append(btn_back)
        nav_box.append(btn_forward)
        self.headerbar.pack_start(nav_box)

        # Breadcrumbs
        breadcrumbs_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        breadcrumbs_box.add_css_class("breadcrumbs")
        breadcrumbs_box.set_valign(Gtk.Align.CENTER)

        lbl_users = Gtk.Label(label="Users")
        img_sep1 = Gtk.Image.new_from_icon_name("pan-end-symbolic")
        img_sep1.set_pixel_size(12)
        lbl_admin = Gtk.Label(label="Admin")
        img_sep2 = Gtk.Image.new_from_icon_name("pan-end-symbolic")
        img_sep2.set_pixel_size(12)
        lbl_docs = Gtk.Label(label="<b>Documents</b>", use_markup=True)

        breadcrumbs_box.append(lbl_users)
        breadcrumbs_box.append(img_sep1)
        breadcrumbs_box.append(lbl_admin)
        breadcrumbs_box.append(img_sep2)
        breadcrumbs_box.append(lbl_docs)

        self.headerbar.pack_start(breadcrumbs_box)

        # Spacer (Title widget empty to push search right)
        self.headerbar.set_title_widget(Gtk.Label(label=""))

        # Right side: Settings, View Modes, Search
        btn_settings = Gtk.Button(icon_name="emblem-system-symbolic")
        btn_settings.add_css_class("header-btn")
        self.headerbar.pack_end(btn_settings)

        view_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        view_box.add_css_class("linked")
        view_box.set_margin_end(8)

        btn_view_gallery = Gtk.Button(icon_name="view-grid-symbolic")
        btn_view_gallery.add_css_class("header-btn")
        btn_view_gallery.add_css_class("active")
        btn_view_list = Gtk.Button(icon_name="view-list-symbolic")
        btn_view_list.add_css_class("header-btn")
        btn_view_columns = Gtk.Button(icon_name="view-column-symbolic")
        btn_view_columns.add_css_class("header-btn")

        view_box.append(btn_view_gallery)
        view_box.append(btn_view_list)
        view_box.append(btn_view_columns)
        self.headerbar.pack_end(view_box)

        # Search Entry
        search_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        search_box.set_margin_end(16)

        self.search_entry = Gtk.Entry()
        self.search_entry.set_placeholder_text("Suchen")
        self.search_entry.set_icon_from_icon_name(Gtk.EntryIconPosition.PRIMARY, "system-search-symbolic")
        self.search_entry.add_css_class("search-entry")
        self.search_entry.set_width_chars(20)
        self.headerbar.pack_end(self.search_entry)

    def setup_ui(self):
        self.paned = Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL)
        self.paned.set_vexpand(True)
        self.main_box.append(self.paned)

        self.setup_sidebar()

        self.main_content_stack = Gtk.Stack()

        # Gallery View
        self.gallery_view = GalleryView()
        self.main_content_stack.add_named(self.gallery_view, "gallery")

        self.paned.set_end_child(self.main_content_stack)
        self.paned.set_position(240)

        # Load dummy directory
        self.gallery_view.load_dummy_data()

    def setup_sidebar(self):
        sidebar_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        sidebar_box.add_css_class("macos-sidebar")

        # Title
        lbl_title = Gtk.Label(label="Omarchy-Finder", xalign=0)
        lbl_title.add_css_class("sidebar-title")
        sidebar_box.append(lbl_title)

        lbl_subtitle = Gtk.Label(label="File Explorer System", xalign=0)
        lbl_subtitle.add_css_class("sidebar-subtitle")
        sidebar_box.append(lbl_subtitle)

        # Navigation ListBox factory function
        def create_nav_list():
            lst = Gtk.ListBox()
            lst.add_css_class("navigation-sidebar")
            lst.set_selection_mode(Gtk.SelectionMode.SINGLE)
            return lst

        def add_item(lst, text, icon_name, is_selected=False):
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            box.append(Gtk.Image.new_from_icon_name(icon_name))
            box.append(Gtk.Label(label=text))
            row = Gtk.ListBoxRow()
            row.set_child(box)
            lst.append(row)
            if is_selected:
                lst.select_row(row)

        # FAVORITEN
        lbl_fav = Gtk.Label(label="FAVORITEN", xalign=0)
        lbl_fav.add_css_class("sidebar-section-title")
        sidebar_box.append(lbl_fav)

        fav_list = create_nav_list()
        add_item(fav_list, "Home", "user-home-symbolic")
        add_item(fav_list, "Desktop", "computer-symbolic")
        add_item(fav_list, "Documents", "folder-documents-symbolic", is_selected=True)
        add_item(fav_list, "Downloads", "folder-download-symbolic")
        sidebar_box.append(fav_list)

        # GERÄTE
        lbl_devices = Gtk.Label(label="GERÄTE", xalign=0)
        lbl_devices.add_css_class("sidebar-section-title")
        sidebar_box.append(lbl_devices)

        dev_list = create_nav_list()

        def add_device(text, fill_percent):
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            box.append(Gtk.Image.new_from_icon_name("drive-harddisk-symbolic"))

            vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
            vbox.append(Gtk.Label(label=text, xalign=0))

            bar_bg = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
            bar_bg.add_css_class("storage-bar-bg")
            bar_fill = Gtk.Box()
            bar_fill.add_css_class("storage-bar-fill")
            # Width simulation
            bar_bg.set_size_request(80, -1)
            bar_fill.set_size_request(int(80 * fill_percent), -1)

            bar_overlay = Gtk.Overlay()
            bar_overlay.set_child(bar_bg)
            bar_overlay.add_overlay(bar_fill)
            bar_fill.set_halign(Gtk.Align.START)

            vbox.append(bar_overlay)
            box.append(vbox)

            row = Gtk.ListBoxRow()
            row.set_child(box)
            dev_list.append(row)

        add_device("Macintosh HD", 0.6)
        add_device("Backups", 0.8)
        sidebar_box.append(dev_list)

        # TAGS
        lbl_tags = Gtk.Label(label="TAGS", xalign=0)
        lbl_tags.add_css_class("sidebar-section-title")
        sidebar_box.append(lbl_tags)

        tags_list = create_nav_list()

        def add_tag(text, color_class):
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            dot = Gtk.Box()
            dot.add_css_class("tag-dot")
            dot.add_css_class(color_class)
            box.append(dot)
            box.append(Gtk.Label(label=text))

            row = Gtk.ListBoxRow()
            row.set_child(box)
            tags_list.append(row)

        add_tag("Wichtig", "tag-red")
        add_tag("Arbeit", "tag-blue")
        add_tag("Privat", "tag-green")
        add_tag("Drafts", "tag-yellow")
        sidebar_box.append(tags_list)

        scrolled_sidebar = Gtk.ScrolledWindow()
        scrolled_sidebar.set_child(sidebar_box)
        scrolled_sidebar.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.paned.set_start_child(scrolled_sidebar)

    def setup_statusbar(self):
        self.statusbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.statusbar.add_css_class("statusbar")

        # Left: Path
        path_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        path_box.append(Gtk.Image.new_from_icon_name("folder-symbolic"))
        path_box.append(Gtk.Label(label="Users > Admin > Documents"))

        # Center: Info
        info_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        info_box.set_halign(Gtk.Align.CENTER)
        info_box.set_hexpand(True)
        info_box.append(Gtk.Label(label="12 Items"))
        info_box.append(Gtk.Image.new_from_icon_name("drive-harddisk-symbolic"))
        info_box.append(Gtk.Label(label="1.2 TB free"))

        # Right: System Status
        status_lbl = Gtk.Label(label="OMARCHY-FINDER SYSTEM STATUS")

        self.statusbar.append(path_box)
        self.statusbar.append(info_box)
        self.statusbar.append(status_lbl)

        self.main_box.append(self.statusbar)
