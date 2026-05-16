import os
import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gio, GObject, Pango

class FileItem(GObject.Object):
    __gtype_name__ = 'FileItem'
    name = GObject.Property(type=str)
    icon_name = GObject.Property(type=str)

    def __init__(self, name, is_dir):
        super().__init__()
        self.name = name
        self.icon_name = "folder-symbolic" if is_dir else "text-x-generic-symbolic"

class GalleryView(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)

        # Overlay to show Empty State on top of the Grid
        self.overlay = Gtk.Overlay()
        self.append(self.overlay)

        self.model = Gio.ListStore(item_type=FileItem)
        self.selection_model = Gtk.SingleSelection(model=self.model)

        factory = Gtk.SignalListItemFactory()
        factory.connect("setup", self.on_factory_setup)
        factory.connect("bind", self.on_factory_bind)

        self.grid_view = Gtk.GridView(
            model=self.selection_model,
            factory=factory,
            max_columns=10,
            min_columns=3
        )
        self.grid_view.set_margin_start(16)
        self.grid_view.set_margin_end(16)
        self.grid_view.set_margin_top(16)
        self.grid_view.set_margin_bottom(16)

        scroll = Gtk.ScrolledWindow()
        scroll.set_child(self.grid_view)
        scroll.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)

        self.overlay.set_child(scroll)

        # Setup Empty State UI
        self.setup_empty_state()

    def setup_empty_state(self):
        self.empty_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self.empty_box.set_halign(Gtk.Align.CENTER)
        self.empty_box.set_valign(Gtk.Align.CENTER)

        # Big Icon
        icon = Gtk.Image.new_from_icon_name("folder-symbolic")
        icon.set_pixel_size(128)
        # Apply CSS for gray/blue tint
        icon.add_css_class("dim-label")

        # Text
        label = Gtk.Label(label="Dieser Ordner ist leer.\nZiehen Sie Dateien hierher.")
        label.set_justify(Gtk.Justification.CENTER)
        label.add_css_class("title-2")

        # Button
        btn = Gtk.Button(label="Neue Datei erstellen")
        btn.add_css_class("suggested-action") # Makes it light blue primary
        btn.set_halign(Gtk.Align.CENTER)

        self.empty_box.append(icon)
        self.empty_box.append(label)
        self.empty_box.append(btn)

        self.overlay.add_overlay(self.empty_box)
        # Hide by default
        self.empty_box.set_visible(False)

    def on_factory_setup(self, factory, list_item):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        box.set_margin_start(12)
        box.set_margin_end(12)
        box.set_margin_top(12)
        box.set_margin_bottom(12)
        box.set_halign(Gtk.Align.CENTER)
        box.set_valign(Gtk.Align.CENTER)

        icon = Gtk.Image()
        icon.set_pixel_size(64)

        label = Gtk.Label()
        label.set_ellipsize(Pango.EllipsizeMode.MIDDLE)
        label.set_max_width_chars(15)

        box.append(icon)
        box.append(label)

        list_item.set_child(box)

    def on_factory_bind(self, factory, list_item):
        box = list_item.get_child()
        icon = box.get_first_child()
        label = box.get_last_child()
        item = list_item.get_item()

        icon.set_from_icon_name(item.icon_name)
        label.set_text(item.name)

    def load_directory(self, path):
        self.model.remove_all()
        try:
            entries = os.listdir(path)
            # Filter hidden files for now
            entries = [e for e in entries if not e.startswith('.')]

            for entry in entries:
                full_path = os.path.join(path, entry)
                is_dir = os.path.isdir(full_path)
                self.model.append(FileItem(entry, is_dir))

            if len(entries) == 0:
                self.show_empty_state()
            else:
                self.hide_empty_state()
        except PermissionError:
            self.show_empty_state() # Simple fallback for permission error

    def show_empty_state(self):
        self.empty_box.set_visible(True)
        self.grid_view.set_visible(False)

    def hide_empty_state(self):
        self.empty_box.set_visible(False)
        self.grid_view.set_visible(True)
