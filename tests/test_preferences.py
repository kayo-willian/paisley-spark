# SPDX-License-Identifier: GPL-3.0-only

"""Unit tests for persistent application preferences."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from paisley_spark import preferences


class PreferencesTests(unittest.TestCase):

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        self.path = Path(directory.name) / "preferences.json"

        settings_patch = patch.object(
            preferences, "SETTINGS_FILE", self.path
        )
        config_patch = patch.object(
            preferences.remote, "prepare_config"
        )

        settings_patch.start()
        config_patch.start()

        self.addCleanup(settings_patch.stop)
        self.addCleanup(config_patch.stop)

    def test_default_settings(self):
        self.assertEqual(
            preferences.load(),
            preferences.DEFAULTS,
        )

    def test_save_and_load(self):
        settings = preferences.DEFAULTS.copy()
        settings["theme"] = "dark"
        settings["language"] = "pt-BR"
        settings["auto_connect"] = True

        preferences.save(settings)

        self.assertEqual(preferences.load(), settings)

    def test_file_permissions(self):
        preferences.save(preferences.DEFAULTS)

        self.assertEqual(
            self.path.stat().st_mode & 0o777,
            0o600,
        )

    def test_corrupted_settings(self):
        self.path.write_text("invalid json")
        self.assertEqual(
            preferences.load(),
            preferences.DEFAULTS,
        )

    def test_invalid_settings(self):
        self.path.write_text(
            '{"theme":"invalid","refresh_interval":999}'
        )
        self.assertEqual(
            preferences.load(),
            preferences.DEFAULTS,
        )

    def test_portuguese_translation(self):
        self.assertEqual(
            preferences.translate("Connect", "pt-BR"),
            "Conectar",
        )

    def test_english_translation(self):
        self.assertEqual(
            preferences.translate("Connect", "en"),
            "Connect",
        )


if __name__ == "__main__":
    unittest.main()
