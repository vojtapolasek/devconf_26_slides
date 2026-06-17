#!/usr/bin/env python3

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk
from gi.repository import GLib


class DemoWindow(Gtk.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title("demo application")
        self.set_default_size(400, 200)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        box.set_margin_top(18)
        box.set_margin_bottom(18)
        box.set_margin_start(18)
        box.set_margin_end(18)
        self.set_child(box)

        header_label = Gtk.Label(label="Enter your user name and email")
        box.append(header_label)

        # Text field WITH a label
        username_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        username_label = Gtk.Label(label="User name")
        username_entry = Gtk.Entry()
        username_label.set_mnemonic_widget(username_entry)
        username_box.append(username_label)
        username_box.append(username_entry)
        username_entry.set_hexpand(True)
        box.append(username_box)

        # Text field with label — accessibility fix
        unlabelled_entry = Gtk.Entry()
        unlabelled_entry.set_hexpand(True)
        unlabelled_entry.update_property(
            [Gtk.AccessibleProperty.LABEL], ["Email Label"]
        )
        unlabelled_entry.update_property(
            [Gtk.AccessibleProperty.DESCRIPTION], ["Email Description"]
        )
        box.append(unlabelled_entry)

        # Buttons
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        button_box.set_halign(Gtk.Align.END)

        cancel_button = Gtk.Button()
        cancel_content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        cancel_content.append(Gtk.Image.new_from_icon_name("dialog-cancel"))
        cancel_content.append(Gtk.Label(label="Cancel"))
        cancel_button.set_child(cancel_content)
        cancel_button.connect("clicked", lambda _: self.close())
        button_box.append(cancel_button)

        # Button with icon label — accessibility fix
        ok_button = Gtk.Button()
        ok_button.set_icon_name("object-select")
        ok_button.update_property(
            [Gtk.AccessibleProperty.LABEL], ["OK Label"]
        )
        ok_button.update_property(
            [Gtk.AccessibleProperty.DESCRIPTION], ["OK Description"]
        )
        ok_button.connect("clicked", lambda _: self.close())
        button_box.append(ok_button)

        box.append(button_box)


def on_activate(app):
    win = DemoWindow(application=app)
    win.present()

GLib.set_prgname("a11y-demo-app")
GLib.set_application_name("My Good Demo App")

app = Gtk.Application(application_id="com.example.a11y.demo")
app.connect("activate", on_activate)
app.run()
