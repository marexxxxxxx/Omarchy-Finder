import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gio, GObject, Pango

class DummyItem(GObject.Object):
    __gtype_name__ = 'DummyItem'
    name = GObject.Property(type=str)
    item_type = GObject.Property(type=str) # 'folder', 'pdf', 'image', 'text', 'excel'
    is_selected = GObject.Property(type=bool, default=False)

    def __init__(self, name, item_type, is_selected=False):
        super().__init__()
        self.name = name
        self.item_type = item_type
        self.is_selected = is_selected

class GalleryView(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)

        self.model = Gio.ListStore(item_type=DummyItem)
        self.selection_model = Gtk.NoSelection(model=self.model)

        factory = Gtk.SignalListItemFactory()
        factory.connect("setup", self.on_factory_setup)
        factory.connect("bind", self.on_factory_bind)

        self.grid_view = Gtk.GridView(
            model=self.selection_model,
            factory=factory,
            max_columns=10,
            min_columns=3
        )
        self.grid_view.add_css_class("gallery-grid")
        self.grid_view.set_margin_start(24)
        self.grid_view.set_margin_end(24)
        self.grid_view.set_margin_top(24)
        self.grid_view.set_margin_bottom(24)

        scroll = Gtk.ScrolledWindow()
        scroll.set_child(self.grid_view)
        scroll.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)

        self.append(scroll)

    def on_factory_setup(self, factory, list_item):
        overlay = Gtk.Overlay()

        # Main Card Box
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        card.add_css_class("gallery-card")
        card.set_halign(Gtk.Align.CENTER)
        card.set_valign(Gtk.Align.CENTER)

        # Thumbnail area
        icon = Gtk.Image()
        icon.set_pixel_size(48)
        icon.add_css_class("gallery-thumbnail")
        icon.set_vexpand(True)
        icon.set_valign(Gtk.Align.CENTER)
        card.append(icon)

        # Label area
        label = Gtk.Label()
        label.add_css_class("gallery-label")
        label.set_ellipsize(Pango.EllipsizeMode.MIDDLE)
        label.set_max_width_chars(15)
        label.set_valign(Gtk.Align.END)
        card.append(label)

        overlay.set_child(card)

        # Selection Badge
        badge = Gtk.Label(label="✓")
        badge.add_css_class("selection-badge")
        badge.set_halign(Gtk.Align.END)
        badge.set_valign(Gtk.Align.START)
        badge.set_margin_end(8)
        badge.set_margin_top(8)

        # Pack badge in a box to manage visibility
        badge_box = Gtk.Box()
        badge_box.append(badge)
        overlay.add_overlay(badge_box)

        # Store widgets for bind
        overlay.card = card
        overlay.icon = icon
        overlay.label = label
        overlay.badge_box = badge_box

        list_item.set_child(overlay)

    def on_factory_bind(self, factory, list_item):
        overlay = list_item.get_child()
        item = list_item.get_item()

        # Reset classes
        overlay.card.remove_css_class("gallery-card-selected")
        overlay.card.remove_css_class("gallery-card-top-border")
        overlay.card.remove_css_class("border-blue")
        overlay.card.remove_css_class("border-yellow")
        overlay.card.remove_css_class("border-red")
        overlay.card.remove_css_class("border-green")

        overlay.icon.remove_css_class("icon-folder")
        overlay.icon.remove_css_class("icon-pdf")
        overlay.icon.remove_css_class("icon-text")
        overlay.icon.remove_css_class("icon-image")

        # Set specific types
        if item.item_type == "folder":
            overlay.icon.set_from_icon_name("folder-symbolic")
            overlay.icon.add_css_class("icon-folder")
            overlay.icon.set_pixel_size(48)
            overlay.card.add_css_class("gallery-card-top-border")

            # Map colors based on name like mockup
            if "Projekte" in item.name:
                overlay.card.add_css_class("border-blue")
            elif "Kundenberichte" in item.name or "Rechnungen" in item.name or "Archiv" in item.name or "Assets" in item.name:
                overlay.card.add_css_class("border-yellow")

        elif item.item_type == "pdf":
            overlay.icon.set_from_icon_name("application-pdf-symbolic")
            overlay.icon.add_css_class("icon-pdf")
            overlay.icon.set_pixel_size(48)
            if "Budget" in item.name:
                overlay.card.add_css_class("gallery-card-top-border")
                overlay.card.add_css_class("border-red")

        elif item.item_type == "text":
            overlay.icon.set_from_icon_name("text-x-generic-symbolic")
            overlay.icon.add_css_class("icon-text")
            overlay.icon.set_pixel_size(48)

        elif item.item_type == "excel":
            overlay.icon.set_from_icon_name("x-office-spreadsheet-symbolic")
            overlay.icon.set_pixel_size(48)
            # Mockup shows blue icon

        elif item.item_type == "image":
            # For simplicity, just show an image icon instead of real pixbuf
            overlay.icon.set_from_icon_name("image-x-generic-symbolic")
            overlay.icon.set_pixel_size(64)
            overlay.icon.add_css_class("icon-image")

        overlay.label.set_text(item.name)

        if item.is_selected:
            overlay.card.add_css_class("gallery-card-selected")
            overlay.badge_box.set_visible(True)
        else:
            overlay.badge_box.set_visible(False)

    def load_dummy_data(self):
        self.model.remove_all()

        # Row 1
        self.model.append(DummyItem("Projekte 2024", "folder"))
        self.model.append(DummyItem("Final_Design.png", "image", is_selected=True))
        self.model.append(DummyItem("Budget_Planung.pdf", "pdf"))
        self.model.append(DummyItem("Kundenberichte", "folder"))
        self.model.append(DummyItem("Büro_Referenz.jpg", "image"))
        self.model.append(DummyItem("Notizen.txt", "text"))

        # Row 2
        self.model.append(DummyItem("Rechnungen", "folder"))
        self.model.append(DummyItem("Archiv", "folder"))
        self.model.append(DummyItem("Wall_Texture.png", "image"))
        self.model.append(DummyItem("Vertrag_Neu.pdf", "pdf"))
        self.model.append(DummyItem("Sales_Data.xlsx", "excel"))
        self.model.append(DummyItem("Assets", "folder"))
