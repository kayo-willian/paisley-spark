# SPDX-License-Identifier: GPL-3.0-only

"""Unit tests for Paisley Spark."""

import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from paisley_spark import remote


class RemoteTests(unittest.TestCase):

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)

        config = Path(self.directory.name) / "config"

        directory_patch = patch.object(
            remote, "CONFIG_DIR", config
        )
        file_patch = patch.object(
            remote, "CONFIG_FILE", config / "config.json"
        )

        directory_patch.start()
        file_patch.start()

        self.addCleanup(directory_patch.stop)
        self.addCleanup(file_patch.stop)

        remote.disconnect()
        self.addCleanup(remote.disconnect)

    def test_private_addresses(self):
        for host in (
            "192.168.1.37",
            "10.0.0.10",
            "172.16.0.10",
        ):
            with self.subTest(host=host):
                self.assertEqual(
                    remote.validate_host(host), host
                )

    def test_invalid_addresses(self):
        for host in (
            "",
            "999.999.999.999",
            "example.com",
            "127.0.0.1",
            "8.8.8.8",
            "192.168.1.300",
            "::1",
        ):
            with self.subTest(host=host):
                with self.assertRaises(ValueError):
                    remote.validate_host(host)

    def test_missing_configuration(self):
        self.assertEqual(remote.load_host(), "")

    def test_save_and_load_configuration(self):
        remote.save_host("192.168.1.37")
        self.assertEqual(
            remote.load_host(), "192.168.1.37"
        )

    def test_configuration_permissions(self):
        remote.save_host("192.168.1.37")

        self.assertEqual(
            remote.CONFIG_DIR.stat().st_mode & 0o777,
            0o700,
        )

        self.assertEqual(
            remote.CONFIG_FILE.stat().st_mode & 0o777,
            0o600,
        )

    def test_corrupted_configuration(self):
        remote.prepare_config()
        remote.CONFIG_FILE.write_text("invalid json")
        self.assertEqual(remote.load_host(), "")

    def test_unsupported_key(self):
        with self.assertRaises(ValueError):
            remote.send_key(
                "192.168.1.37", "KEY_INVALID"
            )

    @patch.dict("os.environ", {})
    @patch.object(remote, "SamsungTVWS")
    def test_persistent_connection(self, factory):
        client = factory.return_value
        client.host = "192.168.1.37"
        client.is_alive.return_value = True

        remote.send_key("192.168.1.37", "KEY_VOLUP")
        remote.send_key("192.168.1.37", "KEY_VOLDOWN")

        factory.assert_called_once()
        client.open.assert_called_once()

        self.assertEqual(
            client.send_key.call_count, 2
        )

    @patch.dict("os.environ", {})
    @patch.object(remote, "SamsungTVWS")
    def test_connection_failure(self, factory):
        client = factory.return_value

        client.send_key.side_effect = OSError(
            "Connection lost"
        )

        with self.assertRaises(OSError):
            remote.send_key(
                "192.168.1.37", "KEY_VOLUP"
            )

        client.close.assert_called_once()
        self.assertIsNone(remote._client)


if __name__ == "__main__":
    unittest.main()
