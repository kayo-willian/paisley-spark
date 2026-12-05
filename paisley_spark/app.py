# SPDX-License-Identifier: GPL-3.0-only

"""Paisley Spark native Linux television controller."""

import os
import time
from concurrent.futures import ThreadPoolExecutor

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gtk, Adw, GLib, Gdk

from . import remote, audio, preferences


class PaisleySpark(Adw.Application):

    def __init__(self):
        super().__init__(
            application_id="io.github.kayowillian.PaisleySpark"
        )

        self.settings = preferences.load()
        self.language = self.settings["language"]
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.host = ""
        self.info = {}
        self.busy = False
        self.muted = False
        self.updating = False
        self.pending_volume = None
        self.pending_mute = None
        self.volume_due = 0
        self.next_poll = 0
        self.revision = 0
        self.repeat_source = None
        self.repeat_delta = 0
        self.repeat_deadline = 0

    def tr(self, text):
        return preferences.translate(text, self.language)

    def do_activate(self):
        if self.get_active_window():
            self.get_active_window().present()
            return

        self.window = Adw.ApplicationWindow(application=self)
        self.window.set_title("Paisley Spark")
        self.window.set_default_size(300, 420)
        self.window.set_resizable(True)

        preferences.apply_theme(self.settings["theme"])
        self.apply_styles()

        root = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL
        )
        self.window.set_content(root)

        header = Adw.HeaderBar()
        header.set_title_widget(
            Adw.WindowTitle(title="Paisley Spark")
        )
        settings_button = Gtk.Button.new_from_icon_name(
            "preferences-system-symbolic"
        )
        settings_button.set_tooltip_text(
            self.tr("Preferences")
        )
        settings_button.connect(
            "clicked",
            lambda *_: preferences.show(self)
        )
        header.pack_end(settings_button)
        root.append(header)

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
        )

        for side in ("top", "bottom", "start", "end"):
            getattr(content, f"set_margin_{side}")(12)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(
            Gtk.PolicyType.NEVER,
            Gtk.PolicyType.AUTOMATIC,
        )
        scroll.set_vexpand(True)
        scroll.set_child(content)
        root.append(scroll)

        card = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=8,
        )
        card.add_css_class("card")
        card.add_css_class("device-card")
        content.append(card)

        device_row = Gtk.Box(spacing=8)

        monitor = Gtk.Image.new_from_icon_name(
            "video-display-symbolic"
        )
        monitor.set_pixel_size(28)
        device_row.append(monitor)

        self.device = Gtk.Label(label=self.tr("Samsung TV"), xalign=0)
        self.device.add_css_class("heading")
        self.device.set_wrap(True)
        self.device.set_hexpand(True)
        device_row.append(self.device)
        card.append(device_row)

        address_row = Gtk.Box(spacing=6)

        self.address = Gtk.Entry()
        self.address.set_placeholder_text(self.tr("TV IP address"))
        self.address.set_text(remote.load_host())
        self.address.set_width_chars(12)
        self.address.set_hexpand(True)

        address_row.append(self.address)

        self.connection = Gtk.Button(label=self.tr("Connect"))
        self.connection.add_css_class("suggested-action")
        self.connection.connect("clicked", self.toggle_connection)

        address_row.append(self.connection)
        card.append(address_row)

        self.status = Gtk.Label(label=self.tr("Not connected"))
        self.status.add_css_class("caption")
        self.status.add_css_class("dim-label")
        self.status.set_wrap(True)
        card.append(self.status)

        self.controls = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=10,
        )
        self.controls.set_sensitive(False)
        content.append(self.controls)

        volume_row = Gtk.Box(spacing=8)

        title = Gtk.Label(label=self.tr("Volume"), xalign=0)
        title.add_css_class("heading")
        title.set_hexpand(True)

        self.volume_label = Gtk.Label(label="--")
        self.volume_label.add_css_class("volume-value")

        volume_row.append(title)
        volume_row.append(self.volume_label)
        self.controls.append(volume_row)

        self.scale = Gtk.Scale.new_with_range(
            Gtk.Orientation.HORIZONTAL, 0, 100, 1
        )
        self.scale.set_draw_value(False)
        self.scale.set_hexpand(True)
        self.scale.connect("value-changed", self.volume_changed)

        self.controls.append(self.scale)

        buttons = Gtk.Box(spacing=8)
        buttons.set_homogeneous(True)

        down = self.icon_button("list-remove-symbolic")
        down.set_tooltip_text(self.tr("Decrease volume"))
        self.enable_repeat(down, -1)

        self.mute_button = self.icon_button(
            "audio-volume-high-symbolic"
        )
        self.mute_button.connect("clicked", self.toggle_mute)

        up = self.icon_button("list-add-symbolic")
        up.set_tooltip_text(self.tr("Increase volume"))
        self.enable_repeat(up, 1)

        buttons.append(down)
        buttons.append(self.mute_button)
        buttons.append(up)

        self.controls.append(buttons)

        self.audio_status = Gtk.Label(label=self.tr("Audio"))
        self.audio_status.add_css_class("dim-label")
        self.audio_status.add_css_class("caption")
        self.controls.append(self.audio_status)

        self.controls.append(Gtk.Separator())

        info_button = Gtk.Button(label=self.tr("Device information"))
        info_button.connect("clicked", self.show_info)
        self.controls.append(info_button)

        power = Gtk.Button(label=self.tr("Power off"))
        power.add_css_class("destructive-action")
        power.connect("clicked", self.confirm_power)
        self.controls.append(power)

        footer = Gtk.Label(label=self.tr("Local network only"))
        footer.add_css_class("dim-label")
        footer.add_css_class("caption")
        content.append(footer)

        self.window.connect("unmap", self.stop_repeat)

        self.window.connect(
            "notify::is-active",
            lambda window, *_: (
                self.stop_repeat()
                if not window.is_active()
                else None
            ),
        )

        GLib.timeout_add(100, self.tick)
        self.window.present()

        if self.settings["auto_connect"] and remote.load_host():
            GLib.idle_add(self.connect_tv)

    @staticmethod
    def apply_styles():
        css = """
        .device-card {
            padding: 12px;
            border-radius: 14px;
        }

        .volume-value {
            font-size: 26px;
            font-weight: bold;
            color: #c061cb;
        }

        .audio-button {
            border-radius: 12px;
            min-height: 38px;
        }

        scale highlight {
            background-color: #c061cb;
        }
        """

        provider = Gtk.CssProvider()
        provider.load_from_string(css)

        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    @staticmethod
    def icon_button(icon):
        button = Gtk.Button.new_from_icon_name(icon)
        button.add_css_class("audio-button")
        return button

    def run_job(self, task, callback):
        self.busy = True
        self.connection.set_sensitive(False)

        def worker():
            try:
                result = task()
                GLib.idle_add(finish, result, None)
            except Exception as error:
                GLib.idle_add(
                    finish, None, type(error).__name__
                )

        def finish(result, error):
            self.busy = False
            self.connection.set_sensitive(True)
            callback(result, error)
            return GLib.SOURCE_REMOVE

        self.executor.submit(worker)

    def toggle_connection(self, *_):
        if self.busy:
            return

        if self.host:
            self.disconnect_tv()
        else:
            self.connect_tv()

    def connect_tv(self):
        address = self.address.get_text().strip()
        self.status.set_text(self.tr("Connecting..."))
        self.address.set_sensitive(False)

        def task():
            host = remote.validate_host(address)

            try:
                info = remote.device_info(host)
                remote.connect(host)
                state = audio.get_state(host)
                remote.save_host(host)
                return host, info, state
            except Exception:
                remote.disconnect()
                raise

        def finished(result, error):
            if error:
                self.address.set_sensitive(True)
                self.status.set_text(f"{self.tr('Connection failed')} ({error})")
                return

            self.host, self.info, state = result
            self.device.set_text(self.info["name"])
            self.connection.set_label(self.tr("Disconnect"))
            self.connection.remove_css_class("suggested-action")
            self.controls.set_sensitive(True)
            self.apply_state(state)
            self.status.set_text(self.tr("Connected"))
            self.next_poll = time.monotonic() + self.settings["refresh_interval"]

        self.run_job(task, finished)

    def disconnect_tv(self):
        self.stop_repeat()
        self.pending_volume = None
        self.pending_mute = None
        self.host = ""
        self.controls.set_sensitive(False)

        def finished(_, error):
            self.address.set_sensitive(True)
            self.connection.set_label(self.tr("Connect"))
            self.connection.add_css_class("suggested-action")
            self.device.set_text(self.tr("Samsung TV"))
            self.volume_label.set_text("--")
            self.status.set_text(
                self.tr("Disconnected") if not error else self.tr("Connection closed with error")
            )

        self.run_job(remote.disconnect, finished)

    def apply_state(self, state):
        volume, muted = state

        self.updating = True
        try:
            self.scale.set_value(volume)
            self.volume_label.set_text(str(volume))
            self.muted = muted
            self.update_mute_button()
        finally:
            self.updating = False

    def update_mute_button(self):
        self.mute_button.set_icon_name(
            "audio-volume-muted-symbolic"
            if self.muted
            else "audio-volume-high-symbolic"
        )

        self.audio_status.set_text(
            self.tr("Muted") if self.muted else self.tr("Audio enabled")
        )

        self.mute_button.set_tooltip_text(
            self.tr("Unmute") if self.muted else self.tr("Mute")
        )

    def volume_changed(self, scale):
        if self.updating or not self.host:
            return

        value = round(scale.get_value())

        self.volume_label.set_text(str(value))
        self.pending_volume = value
        self.volume_due = time.monotonic() + 0.2
        self.revision += 1

    def toggle_mute(self, *_):
        if not self.host:
            return

        self.muted = not self.muted
        self.pending_mute = self.muted
        self.revision += 1
        self.update_mute_button()

    def step_volume(self, delta):
        if not self.host:
            return

        value = round(self.scale.get_value()) + delta
        self.scale.set_value(max(0, min(100, value)))
        self.volume_due = time.monotonic()

    def enable_repeat(self, button, delta):
        keyboard = Gtk.EventControllerKey()

        def key_pressed(controller, keyval, keycode, state):
            if keyval in (
                Gdk.KEY_space,
                Gdk.KEY_Return,
                Gdk.KEY_KP_Enter,
            ):
                self.step_volume(delta)
                return True

            return False

        keyboard.connect("key-pressed", key_pressed)
        button.add_controller(keyboard)

        gesture = Gtk.GestureClick()
        gesture.set_button(1)
        gesture.set_propagation_phase(
            Gtk.PropagationPhase.CAPTURE
        )

        def pressed(gesture, *_):
            gesture.set_state(
                Gtk.EventSequenceState.CLAIMED
            )
            self.stop_repeat()

            self.repeat_delta = delta
            self.repeat_deadline = time.monotonic() + 8
            self.step_volume(delta)

            self.repeat_source = GLib.timeout_add(
                350, self.begin_repeat
            )

        gesture.connect("pressed", pressed)
        gesture.connect("released", self.stop_repeat)
        gesture.connect("cancel", self.stop_repeat)
        button.add_controller(gesture)

        motion = Gtk.EventControllerMotion()
        motion.connect("leave", self.stop_repeat)
        button.add_controller(motion)

    def begin_repeat(self):
        self.repeat_source = None

        if self.repeat_tick():
            self.repeat_source = GLib.timeout_add(
                150, self.repeat_tick
            )

        return GLib.SOURCE_REMOVE

    def repeat_tick(self):
        if (
            not self.repeat_delta
            or not self.host
            or not self.window.is_active()
            or time.monotonic() >= self.repeat_deadline
        ):
            self.repeat_source = None
            self.repeat_delta = 0
            return GLib.SOURCE_REMOVE

        self.step_volume(self.repeat_delta)
        return GLib.SOURCE_CONTINUE

    def stop_repeat(self, *_):
        if self.repeat_source is not None:
            GLib.source_remove(self.repeat_source)
            self.repeat_source = None

        self.repeat_delta = 0

    def tick(self):
        if not self.host or self.busy:
            return GLib.SOURCE_CONTINUE

        now = time.monotonic()
        host = self.host
        revision = self.revision

        volume = None
        muted = None

        if self.pending_mute is not None:
            muted = self.pending_mute
            self.pending_mute = None

        if (
            self.pending_volume is not None
            and now >= self.volume_due
        ):
            volume = self.pending_volume
            self.pending_volume = None

        if volume is None and muted is None:
            if self.pending_volume is not None or now < self.next_poll:
                return GLib.SOURCE_CONTINUE

        def task():
            if volume is not None:
                audio.set_volume(host, volume)

            if muted is not None:
                audio.set_mute(host, muted)

            return audio.get_state(host)

        def finished(result, error):
            self.next_poll = time.monotonic() + self.settings["refresh_interval"]

            if error:
                self.stop_repeat()
                self.pending_volume = None
                self.pending_mute = None
                self.status.set_text(
                    f"{self.tr('Audio request failed')} ({error})"
                )
                return

            if (
                revision == self.revision
                and self.pending_volume is None
                and self.pending_mute is None
            ):
                self.apply_state(result)

            self.status.set_text(self.tr("Connected"))

        self.run_job(task, finished)
        return GLib.SOURCE_CONTINUE

    def show_info(self, *_):
        if not self.host:
            return

        body = (
            f"{self.tr('Model')}: {self.info['model']}\n"
            f"{self.tr('Address')}: {self.host}\n"
            "System: Tizen\n\n"
            f"{self.tr('Audio')}: UPnP / SOAP (9197)\n"
            f"{self.tr('Remote')}: WebSocket TLS (8002)"
        )

        dialog = Adw.AlertDialog(
            heading=self.tr("Device information"),
            body=body,
        )
        dialog.add_response("close", self.tr("Close"))
        dialog.present(self.window)

    def confirm_power(self, *_):
        self.stop_repeat()

        dialog = Adw.AlertDialog(
            heading=self.tr("Turn off the television?"),
            body=self.tr("Your HDMI display will become unavailable."),
        )

        dialog.add_response("cancel", self.tr("Cancel"))
        dialog.add_response("power", self.tr("Power off"))
        dialog.set_default_response("cancel")
        dialog.set_close_response("cancel")
        dialog.set_response_appearance(
            "power", Adw.ResponseAppearance.DESTRUCTIVE
        )

        dialog.connect(
            "response",
            lambda _, response: (
                self.power_off()
                if response == "power"
                else None
            ),
        )

        dialog.present(self.window)

    def power_off(self):
        if not self.host:
            return

        if self.busy:
            self.status.set_text(self.tr("Please try again."))
            return

        self.stop_repeat()
        self.pending_volume = None
        self.pending_mute = None

        host = self.host

        def finished(_, error):
            if error:
                self.status.set_text(f"{self.tr('Power command failed')} ({error})")
                return

            self.disconnect_tv()

        self.run_job(
            lambda: remote.send_key(host, "KEY_POWER"),
            finished,
        )


def main():
    os.umask(0o077)
    app = PaisleySpark()

    try:
        return app.run(None)
    finally:
        app.executor.shutdown(wait=True, cancel_futures=True)
        remote.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
