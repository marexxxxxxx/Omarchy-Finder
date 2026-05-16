import sys
import gi

gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gio

from omarchy_finder.ui.main_window import OmarchyFinderWindow

class OmarchyFinderApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id='com.omarchy.Finder',
                         flags=Gio.ApplicationFlags.FLAGS_NONE)

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = OmarchyFinderWindow(application=self)
        win.present()

def main():
    app = OmarchyFinderApp()
    return app.run(sys.argv)

if __name__ == '__main__':
    sys.exit(main())
