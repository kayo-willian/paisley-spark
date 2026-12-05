# SPDX-License-Identifier: GPL-3.0-only

"""Visual styling for Paisley Spark."""

from gi.repository import Gtk, Gdk

CSS = """
.paisley-device-card {
    border-radius: 16px;
    padding: 5px;
}

.paisley-control {
    border-radius: 12px;
    padding: 5px;
}

.paisley-volume {
    border-radius: 14px;
    min-height: 34px;
}

.paisley-direction {
    border-radius: 999px;
    min-width: 34px;
    min-height: 34px;
    padding: 0;
}

.paisley-ok {
    background-color: #7041aa;
    color: white;
    font-weight: bold;
}

.paisley-ok:hover {
    background-color: #8656c2;
}

.paisley-ok:active {
    background-color: #593088;
}

.paisley-section {
    font-size: 10pt;
    font-weight: bold;
}

.paisley-power {
    border-radius: 12px;
    min-height: 30px;
}
"""

ICONS = {
    "KEY_VOLUP": "audio-volume-high-symbolic",
    "KEY_VOLDOWN": "audio-volume-low-symbolic",
    "KEY_MUTE": "audio-volume-muted-symbolic",
    "KEY_UP": "go-up-symbolic",
    "KEY_DOWN": "go-down-symbolic",
    "KEY_LEFT": "go-previous-symbolic",
    "KEY_RIGHT": "go-next-symbolic",
    "KEY_RETURN": "edit-undo-symbolic",
    "KEY_EXIT": "window-close-symbolic",
    "KEY_MENU": "preferences-system-symbolic",
    "KEY_SOURCE": "video-display-symbolic",
    "KEY_POWER": "system-shutdown-symbolic",
}

VOLUME_LABELS = {
    "KEY_VOLUP": "Up",
    "KEY_VOLDOWN": "Down",
    "KEY_MUTE": "Mute",
}


def apply_styles():
    provider = Gtk.CssProvider()
    provider.load_from_string(CSS)

    Gtk.StyleContext.add_provider_for_display(
        Gdk.Display.get_default(),
        provider,
        Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
    )


def style_button(button, key, label):
    button.add_css_class("paisley-control")

    if key == "KEY_ENTER":
        button.add_css_class("paisley-direction")
        button.add_css_class("paisley-ok")
        return

    icon_name = ICONS.get(key)

    if not icon_name:
        return

    icon = Gtk.Image.new_from_icon_name(icon_name)
    icon.set_pixel_size(18)

    if key in {
        "KEY_UP", "KEY_DOWN", "KEY_LEFT", "KEY_RIGHT"
    }:
        button.add_css_class("paisley-direction")
        button.set_child(icon)
        return

    vertical = key in VOLUME_LABELS

    content = Gtk.Box(
        orientation=(
            Gtk.Orientation.VERTICAL
            if vertical
            else Gtk.Orientation.HORIZONTAL
        ),
        spacing=5,
    )

    content.set_halign(Gtk.Align.CENTER)
    content.set_valign(Gtk.Align.CENTER)

    content.append(icon)
    if not vertical:
        content.append(Gtk.Label(label=label))

    if vertical:
        button.add_css_class("paisley-volume")

    button.set_child(content)
    button.set_tooltip_text(
        VOLUME_LABELS.get(key, label)
    )
