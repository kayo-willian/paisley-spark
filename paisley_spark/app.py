"""Paisley Spark graphical application."""

import os
import threading
from collections import deque

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk, Adw, GLib

from . import remote


class PaisleySpark(Adw.Application):

    def __init__(self):
        super().__init__(
            application_id="io.github.kayowillian.PaisleySpark"
        )

    def do_activate(self):
        if self.get_active_window():
            self.get_active_window().present()
            return

        self.host = ""
        self.pending = deque()
        self.sending = False
        self.repeat_source = None
        self.repeat_key = None
        self.repeat_deadline = 0
        self.window = Adw.ApplicationWindow(application=self)
        self.window.set_title("Paisley Spark")
        self.window.set_default_size(320, 580)
        self.window.set_resizable(False)
        self.window.connect(
            "notify::is-active",
            lambda window, *_: (
                self.stop_repeat()
                if not window.is_active()
                else None
            ),
        )
        self.window.connect("unmap", self.stop_repeat)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.window.set_content(root)

        header = Adw.HeaderBar()
        header.set_title_widget(
            Adw.WindowTitle(title="Paisley Spark", subtitle="")
        )
        root.append(header)

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
        )

        content.set_margin_top(16)
        content.set_margin_bottom(16)
        content.set_margin_start(16)
        content.set_margin_end(16)

        root.append(content)

        self.address = Gtk.Entry()
        self.address.set_placeholder_text("TV IPv4 address")
        self.address.set_text(remote.load_host())
        self.address.connect("changed", self.address_changed)
        content.append(self.address)

        self.connect_button = Gtk.Button(label="Connect")
        self.connect_button.add_css_class("suggested-action")
        self.connect_button.connect("clicked", self.connect_tv)
        content.append(self.connect_button)

        self.status = Gtk.Label(label="Not connected")
        self.status.set_wrap(True)
        self.status.add_css_class("dim-label")
        content.append(self.status)

        self.controls = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
        )

        self.controls.set_sensitive(False)
        content.append(self.controls)

        self.section("Volume")

        volume = self.grid()

        self.add_button(
            volume, "−", "KEY_VOLDOWN", 0, 0
        )
        self.add_button(
            volume, "Mute", "KEY_MUTE", 1, 0
        )
        self.add_button(
            volume, "+", "KEY_VOLUP", 2, 0
        )

        self.controls.append(volume)

        self.section("Navigation")

        navigation = self.grid()

        self.add_button(
            navigation, "↑", "KEY_UP", 1, 0
        )
        self.add_button(
            navigation, "←", "KEY_LEFT", 0, 1
        )
        self.add_button(
            navigation, "OK", "KEY_ENTER", 1, 1
        )
        self.add_button(
            navigation, "→", "KEY_RIGHT", 2, 1
        )
        self.add_button(
            navigation, "↓", "KEY_DOWN", 1, 2
        )

        self.controls.append(navigation)

        self.section("Television")

        functions = self.grid()

        self.add_button(
            functions, "Back", "KEY_RETURN", 0, 0
        )
        self.add_button(
            functions, "Exit", "KEY_EXIT", 1, 0
        )
        self.add_button(
            functions, "TV Settings", "KEY_MENU", 0, 1
        )
        self.add_button(
            functions, "Source", "KEY_SOURCE", 1, 1
        )

        self.controls.append(functions)
        self.controls.append(
            Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
        )

        power = Gtk.Button(label="Power")
        power.add_css_class("destructive-action")
        power.connect(
            "clicked",
            lambda *_: self.confirm_action("KEY_POWER")
        )
        self.controls.append(power)

        footer = Gtk.Label(label="Local network only")
        footer.add_css_class("dim-label")
        footer.add_css_class("caption")
        content.append(footer)

        self.window.present()

    def section(self, title):
        label = Gtk.Label(label=title, xalign=0)
        label.add_css_class("heading")
        self.controls.append(label)

    @staticmethod
    def grid():
        return Gtk.Grid(
            column_spacing=8,
            row_spacing=8,
            column_homogeneous=True,
        )

    def add_button(self, grid, label, key, column, row):
        button = Gtk.Button(label=label)
        button.set_size_request(-1, 42)
        button.set_hexpand(True)

        if key == "KEY_SOURCE":
            button.connect(
                "clicked",
                lambda *_: self.confirm_action(key)
            )
        else:
            button.connect(
                "clicked",
                lambda *_: self.execute(key)
            )

        if key in {"KEY_VOLUP", "KEY_VOLDOWN"}:
            self.enable_repeat(button, key)

        grid.attach(button, column, row, 1, 1)

    def enable_repeat(self, button, key):
        gesture = Gtk.GestureClick()
        gesture.set_button(1)
        gesture.set_propagation_phase(
            Gtk.PropagationPhase.CAPTURE
        )

        def pressed(gesture, *_):
            gesture.set_state(
                Gtk.EventSequenceState.CLAIMED
            )
            self.start_repeat(key)

        gesture.connect("pressed", pressed)
        gesture.connect("released", self.stop_repeat)
        gesture.connect("cancel", self.stop_repeat)

        button.add_controller(gesture)

        motion = Gtk.EventControllerMotion()
        motion.connect("leave", self.stop_repeat)
        button.add_controller(motion)

        button.set_tooltip_text(
            "Click or hold to adjust volume"
        )

    def start_repeat(self, key):
        self.stop_repeat()

        if not self.host:
            return

        self.repeat_key = key
        self.repeat_deadline = (
            GLib.get_monotonic_time() + 8_000_000
        )

        self.execute(key)

        self.repeat_source = GLib.timeout_add(
            350, self.begin_repeat
        )

    def begin_repeat(self):
        self.repeat_source = None

        if not self.repeat_tick():
            return GLib.SOURCE_REMOVE

        self.repeat_source = GLib.timeout_add(
            150, self.repeat_tick
        )

        return GLib.SOURCE_REMOVE

    def repeat_tick(self):
        if (
            not self.repeat_key
            or not self.host
            or not self.window.is_active()
            or GLib.get_monotonic_time() >= self.repeat_deadline
        ):
            self.repeat_source = None
            self.repeat_key = None
            return GLib.SOURCE_REMOVE

        if not self.sending and not self.pending:
            self.execute(self.repeat_key)

        return GLib.SOURCE_CONTINUE

    def stop_repeat(self, *_):
        if self.repeat_source is not None:
            GLib.source_remove(self.repeat_source)
            self.repeat_source = None

        self.repeat_key = None

    def address_changed(self, *_):
        if hasattr(self, "controls"):
            self.host = ""
            self.controls.set_sensitive(False)
            self.status.set_text("Not connected")

    def run_task(self, task, callback):
        self.controls.set_sensitive(False)
        self.connect_button.set_sensitive(False)
        self.address.set_sensitive(False)

        def worker():
            try:
                result = task()
                GLib.idle_add(finish, result, None)
            except Exception as error:
                GLib.idle_add(
                    finish, None, type(error).__name__
                )

        def finish(result, error):
            self.address.set_sensitive(True)
            self.connect_button.set_sensitive(True)
            callback(result, error)
            self.controls.set_sensitive(bool(self.host))
            return GLib.SOURCE_REMOVE

        threading.Thread(
            target=worker, daemon=True
        ).start()

    def connect_tv(self, *_):
        self.stop_repeat()
        address = self.address.get_text().strip()
        self.host = ""
        self.status.set_text("Checking television...")

        def task():
            host = remote.validate_host(address)
            info = remote.device_info(host)
            remote.connect(host)
            remote.save_host(host)
            return host, info

        def finished(result, error):
            if error:
                self.status.set_text(
                    f"Connection failed ({error})"
                )
                return

            self.host, info = result
            self.status.set_text(
                f"{info['model']} — TV reachable"
            )

        self.run_task(task, finished)

    def execute(self, key):
        if not self.host:
            return

        if key in {"KEY_POWER", "KEY_SOURCE"} and self.sending:
            self.status.set_text("Wait for pending commands.")
            return

        if len(self.pending) >= 6:
            return

        self.pending.append(key)

        if not self.sending:
            self.send_next()

    def send_next(self):
        if not self.pending:
            self.sending = False
            self.connect_button.set_sensitive(True)
            self.address.set_sensitive(True)
            self.controls.set_sensitive(bool(self.host))
            return

        self.sending = True
        host = self.host
        key = self.pending.popleft()

        self.connect_button.set_sensitive(False)
        self.address.set_sensitive(False)

        if key in {"KEY_POWER", "KEY_SOURCE"}:
            self.controls.set_sensitive(False)

        self.status.set_text("Sending command...")

        def worker():
            try:
                remote.send_key(host, key)
                GLib.idle_add(finished, None)
            except Exception as error:
                GLib.idle_add(
                    finished, type(error).__name__
                )

        def finished(error):
            if error:
                self.stop_repeat()
                self.pending.clear()
                self.status.set_text(
                    f"Command failed ({error}). Try again."
                )
            else:
                self.status.set_text("Command sent")

            self.send_next()
            return GLib.SOURCE_REMOVE

        threading.Thread(
            target=worker, daemon=True
        ).start()

    def confirm_action(self, key):
        self.stop_repeat()
        dialog = Adw.AlertDialog(
            heading="Continue?",
            body=(
                "This action may interrupt your HDMI display. "
                "Keep your physical remote nearby."
            ),
        )

        dialog.add_response("cancel", "Cancel")
        dialog.add_response("continue", "Continue")
        dialog.set_default_response("cancel")
        dialog.set_close_response("cancel")
        dialog.set_response_appearance(
            "continue",
            Adw.ResponseAppearance.DESTRUCTIVE,
        )

        dialog.connect(
            "response",
            lambda _, response: (
                self.execute(key)
                if response == "continue"
                else None
            ),
        )

        dialog.present(self.window)


def main():
    os.umask(0o077)
    app = PaisleySpark()
    try:
        return app.run(None)
    finally:
        remote.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
