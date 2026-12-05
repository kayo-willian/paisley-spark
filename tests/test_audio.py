# SPDX-License-Identifier: GPL-3.0-only

"""Unit tests for UPnP audio control."""

import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from paisley_spark import audio


class AudioTests(unittest.TestCase):

    HOST = "192.168.1.100"

    @patch.object(audio, "request")
    def test_get_volume(self, request):
        request.return_value = ElementTree.fromstring(
            "<Response><CurrentVolume>25</CurrentVolume></Response>"
        )
        self.assertEqual(audio.get_volume(self.HOST), 25)

    @patch.object(audio, "request")
    def test_set_volume(self, request):
        audio.set_volume(self.HOST, 20)
        request.assert_called_once_with(
            self.HOST,
            "SetVolume",
            "<DesiredVolume>20</DesiredVolume>",
        )

    @patch.object(audio, "request")
    def test_invalid_volume(self, request):
        for value in (-1, 101):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    audio.set_volume(self.HOST, value)

        request.assert_not_called()

    @patch.object(audio, "request")
    def test_get_mute_enabled(self, request):
        request.return_value = ElementTree.fromstring(
            "<Response><CurrentMute>1</CurrentMute></Response>"
        )
        self.assertTrue(audio.get_mute(self.HOST))

    @patch.object(audio, "request")
    def test_get_mute_disabled(self, request):
        request.return_value = ElementTree.fromstring(
            "<Response><CurrentMute>0</CurrentMute></Response>"
        )
        self.assertFalse(audio.get_mute(self.HOST))

    @patch.object(audio, "request")
    def test_set_mute(self, request):
        audio.set_mute(self.HOST, True)
        request.assert_called_once_with(
            self.HOST,
            "SetMute",
            "<DesiredMute>1</DesiredMute>",
        )

    @patch.object(audio, "request")
    def test_invalid_mute_response(self, request):
        request.return_value = ElementTree.fromstring(
            "<Response><CurrentMute>2</CurrentMute></Response>"
        )
        with self.assertRaises(ValueError):
            audio.get_mute(self.HOST)

    def test_missing_response_field(self):
        root = ElementTree.fromstring("<Response/>")

        with self.assertRaises(ValueError):
            audio.extract(root, "CurrentVolume")

    @patch.object(audio, "get_mute", return_value=False)
    @patch.object(audio, "get_volume", return_value=15)
    def test_get_audio_state(self, volume, mute):
        self.assertEqual(
            audio.get_state(self.HOST),
            (15, False),
        )


if __name__ == "__main__":
    unittest.main()
