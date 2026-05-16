import sys
import gi

gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gio, Gdk

from omarchy_finder.ui.main_window import OmarchyFinderWindow

class OmarchyFinderApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id='com.omarchy.Finder',
                         flags=Gio.ApplicationFlags.FLAGS_NONE)

    def load_css(self):
        import os
        css_provider = Gtk.CssProvider()
        css_path = os.path.join(os.path.dirname(__file__), 'ui', 'style.css')
        if os.path.exists(css_path):
            css_provider.load_from_path(css_path)
            Gtk.StyleContext.add_provider_for_display(
                Gdk.Display.get_default(),
                css_provider,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )

    def do_activate(self):
        self.load_css()
        win = self.props.active_window
        if not win:
            win = OmarchyFinderWindow(application=self)
        win.present()

def main():
    app = OmarchyFinderApp()
    return app.run(sys.argv)

if __name__ == '__main__':
    sys.exit(main())
