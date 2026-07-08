from __future__ import annotations

import unittest
from unittest.mock import patch

from assistant.commands import CommandHandler
from assistant.config import AssistantConfig


class CommandHandlerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.handler = CommandHandler(
            AssistantConfig(
                assistant_name="Test Assistant",
                default_city="Delhi",
                custom_commands={"college": "Check your portal."},
            )
        )

    def test_hello(self) -> None:
        result = self.handler.handle("hello")
        self.assertEqual(result.message, "Hello! I am Test Assistant.")

    def test_exit(self) -> None:
        result = self.handler.handle("exit")
        self.assertTrue(result.should_exit)

    def test_custom_command(self) -> None:
        result = self.handler.handle("college")
        self.assertEqual(result.message, "Check your portal.")

    @patch("assistant.commands.webbrowser.open")
    def test_search_opens_browser(self, open_mock) -> None:
        result = self.handler.handle("search python voice assistant")
        self.assertIn("python voice assistant", result.message)
        open_mock.assert_called_once()

    @patch("assistant.commands.webbrowser.open")
    def test_open_shortcut(self, open_mock) -> None:
        result = self.handler.handle("open youtube")
        self.assertEqual(result.message, "I opened youtube.")
        open_mock.assert_called_once_with("https://www.youtube.com")


if __name__ == "__main__":
    unittest.main()

