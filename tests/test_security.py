# SPDX-License-Identifier: GPL-3.0-only

"""Network input and response validation tests."""

import unittest
from unittest.mock import patch

from paisley_spark import remote


class SecurityTests(unittest.TestCase):

    def test_invalid_host_types(self):
        for value in (None, 123, [], {}, True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    remote.validate_host(value)

    def test_redirect_rejected(self):
        handler = remote.NoRedirect()
        self.assertIsNone(
            handler.redirect_request(
                None, None, 302, "Found", {},
                "http://example.com"
            )
        )

    @patch.object(remote, "build_opener")
    def test_oversized_response(self, opener):
        response = (
            opener.return_value.open.return_value
            .__enter__.return_value
        )
        response.read.return_value = b"x" * 65537

        with self.assertRaises(ValueError):
            remote.device_info("192.168.1.100")

    @patch.object(remote, "build_opener")
    def test_invalid_device_response(self, opener):
        response = (
            opener.return_value.open.return_value
            .__enter__.return_value
        )
        response.read.return_value = b'{"device":null}'

        with self.assertRaises(ValueError):
            remote.device_info("192.168.1.100")

    @patch.object(remote, "build_opener")
    def test_valid_device_response(self, opener):
        response = (
            opener.return_value.open.return_value
            .__enter__.return_value
        )
        response.read.return_value = (
            b'{"device":{"OS":"Tizen","name":"Samsung TV"}}'
        )

        result = remote.device_info("192.168.1.100")

        self.assertEqual(result["name"], "Samsung TV")


if __name__ == "__main__":
    unittest.main()
