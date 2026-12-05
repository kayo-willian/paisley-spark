# SPDX-License-Identifier: GPL-3.0-only

"""Persistent settings and native GNOME preferences."""

import json

from gi.repository import Adw, Gtk

from . import remote

SETTINGS_FILE = remote.CONFIG_DIR / "preferences.json"

DEFAULTS = {
    "auto_connect": False,
    "refresh_interval": 2,
    "theme": "system",
    "language": "en",
}

TRANSLATIONS = {
    "Preferences": "Preferências",
    "Connection": "Conexão",
    "Appearance": "Aparência",
    "Device": "Dispositivo",
    "Auto-connect": "Conexão automática",
    "Connect on startup": "Conectar ao iniciar",
    "Refresh interval": "Intervalo de atualização",
    "Theme": "Tema",
    "System": "Sistema",
    "Light": "Claro",
    "Dark": "Escuro",
    "Language": "Idioma",
    "Restart the application to apply": "Reinicie o aplicativo para aplicar",
    "Forget television": "Esquecer televisão",
    "Remove saved address and token": "Remover endereço e token salvos",
    "About Paisley Spark": "Sobre o Paisley Spark",
    "Connect": "Conectar",
    "Disconnect": "Desconectar",
    "Connected": "Conectado",
    "Disconnected": "Desconectado",
    "Connecting...": "Conectando...",
    "Not connected": "Desconectado",
    "TV IP address": "Endereço IP da TV",
    "Samsung TV": "TV Samsung",
    "Volume": "Volume",
    "Audio": "Áudio",
    "Audio enabled": "Áudio ativo",
    "Muted": "Silenciado",
    "Mute": "Silenciar",
    "Unmute": "Ativar áudio",
    "Increase volume": "Aumentar volume",
    "Decrease volume": "Diminuir volume",
    "Device information": "Informações do dispositivo",
    "Power off": "Desligar TV",
    "Local network only": "Somente rede local",
    "Close": "Fechar",
    "Cancel": "Cancelar",
    "Forget": "Esquecer",
    "Model": "Modelo",
    "Address": "Endereço",
    "Remote": "Controle remoto",
    "Turn off the television?": "Desligar a televisão?",
    "Your HDMI display will become unavailable.":
        "Sua tela HDMI ficará indisponível.",
    "Please try again.": "Tente novamente.",
    "Disconnect the television first.":
        "Desconecte a televisão primeiro.",
    "Forget the saved television?":
        "Esquecer a televisão salva?",
    "The saved address and local token will be removed.":
        "O endereço salvo e o token local serão removidos.",
    "Television forgotten": "Televisão esquecida",
    "Connection closed with error": "Conexão encerrada com erro",
    "Connection failed": "Falha de conexão",
    "Audio request failed": "Falha na solicitação de áudio",
    "Power command failed": "Falha no comando de energia",
    "Could not save preferences": "Não foi possível salvar as preferências",
    "Could not forget device": "Não foi possível esquecer o dispositivo",
    "Native Samsung TV control for Linux.":
        "Controle nativo de televisores Samsung para Linux.",
}


def translate(text, language):
    if language == "pt-BR":
        return TRANSLATIONS.get(text, text)
    return text


def load():
    settings = DEFAULTS.copy()

    try:
        data = json.loads(SETTINGS_FILE.read_text())

        if not isinstance(data, dict):
            return settings

        if type(data.get("auto_connect")) is bool:
            settings["auto_connect"] = data["auto_connect"]

        if data.get("refresh_interval") in (1, 2, 5, 10):
            settings["refresh_interval"] = data["refresh_interval"]

        if data.get("theme") in ("system", "light", "dark"):
            settings["theme"] = data["theme"]

        if data.get("language") in ("en", "pt-BR"):
            settings["language"] = data["language"]

    except (OSError, ValueError, TypeError):
        pass

    return settings


def save(settings):
    remote.prepare_config()

    SETTINGS_FILE.write_text(
        json.dumps(settings, indent=2) + "\n",
        encoding="utf-8",
    )
    SETTINGS_FILE.chmod(0o600)


def apply_theme(theme):
    schemes = {
        "system": Adw.ColorScheme.DEFAULT,
        "light": Adw.ColorScheme.FORCE_LIGHT,
        "dark": Adw.ColorScheme.FORCE_DARK,
    }

    Adw.StyleManager.get_default().set_color_scheme(
        schemes[theme]
    )


def notify(app, message):
    dialog = Adw.AlertDialog(heading=app.tr(message))
    dialog.add_response("close", app.tr("Close"))
    dialog.present(app.window)


def forget_device(app):
    if app.host or app.busy:
        notify(app, "Disconnect the television first.")
        return

    dialog = Adw.AlertDialog(
        heading=app.tr("Forget the saved television?"),
        body=app.tr(
            "The saved address and local token will be removed."
        ),
    )

    dialog.add_response("cancel", app.tr("Cancel"))
    dialog.add_response("forget", app.tr("Forget"))
    dialog.set_default_response("cancel")
    dialog.set_close_response("cancel")
    dialog.set_response_appearance(
        "forget", Adw.ResponseAppearance.DESTRUCTIVE
    )

    def confirmed(_, response):
        if response != "forget" or app.host or app.busy:
            return

        try:
            host = remote.load_host()

            if host:
                token = remote.CONFIG_DIR / f"{host}.token"
                token.unlink(missing_ok=True)

            remote.CONFIG_FILE.unlink(missing_ok=True)

            app.address.set_text("")
            app.status.set_text(
                app.tr("Television forgotten")
            )

        except OSError:
            notify(app, "Could not forget device")

    dialog.connect("response", confirmed)
    dialog.present(app.window)


def show_about(app):
    dialog = Adw.AboutDialog(
        application_name="Paisley Spark",
        application_icon="io.github.kayowillian.PaisleySpark",
        developer_name="kayo-willian",
        version="1.1.0",
        website="https://github.com/kayo-willian/paisley-spark",
        issue_url=(
            "https://github.com/kayo-willian/paisley-spark/issues"
        ),
        comments=app.tr(
            "Native Samsung TV control for Linux."
        ),
        license_type=Gtk.License.GPL_3_0_ONLY,
    )

    dialog.add_credit_section(
        "Network communication",
        ["samsung-tv-ws-api — xchwarze"],
    )

    dialog.present(app.window)


def show(app):
    t = app.tr

    dialog = Adw.PreferencesDialog()
    dialog.set_title(t("Preferences"))

    page = Adw.PreferencesPage()

    def update(key, value):
        settings = app.settings.copy()
        settings[key] = value

        try:
            save(settings)
        except OSError:
            notify(app, "Could not save preferences")
            return

        app.settings = settings

        if key == "theme":
            apply_theme(value)

    def group(title):
        item = Adw.PreferencesGroup(title=t(title))
        page.add(item)
        return item

    def combo(parent, title, key, values, labels):
        row = Adw.ComboRow(title=t(title))

        row.set_model(Gtk.StringList.new(labels))
        row.set_selected(values.index(app.settings[key]))

        row.connect(
            "notify::selected",
            lambda widget, *_: update(
                key, values[widget.get_selected()]
            ),
        )

        parent.add(row)
        return row

    def action(parent, title, icon, callback, subtitle=""):
        row = Adw.ActionRow(
            title=t(title),
            subtitle=t(subtitle),
            activatable=True,
        )

        row.add_suffix(Gtk.Image.new_from_icon_name(icon))
        row.connect("activated", lambda *_: callback(app))
        parent.add(row)
        return row

    connection = group("Connection")

    auto = Adw.SwitchRow(
        title=t("Auto-connect"),
        subtitle=t("Connect on startup"),
    )

    auto.set_active(app.settings["auto_connect"])

    auto.connect(
        "notify::active",
        lambda widget, *_: update(
            "auto_connect", widget.get_active()
        ),
    )

    connection.add(auto)

    combo(
        connection,
        "Refresh interval",
        "refresh_interval",
        [1, 2, 5, 10],
        ["1 s", "2 s", "5 s", "10 s"],
    )

    appearance = group("Appearance")

    combo(
        appearance,
        "Theme",
        "theme",
        ["system", "light", "dark"],
        [t("System"), t("Light"), t("Dark")],
    )

    language = combo(
        appearance,
        "Language",
        "language",
        ["en", "pt-BR"],
        ["English", "Português brasileiro"],
    )

    language.set_subtitle(
        t("Restart the application to apply")
    )

    device = group("Device")

    action(
        device,
        "Forget television",
        "user-trash-symbolic",
        forget_device,
        "Remove saved address and token",
    )

    about = Adw.PreferencesGroup()
    page.add(about)

    action(
        about,
        "About Paisley Spark",
        "go-next-symbolic",
        show_about,
    )

    dialog.add(page)
    dialog.present(app.window)
