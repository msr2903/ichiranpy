from ichiran_py import Ichiran
import unittest
from unittest.mock import MagicMock, patch
import json

class TestIchiranWrapper(unittest.TestCase):
    def setUp(self):
        self.ichiran = Ichiran()

    @patch("subprocess.run")
    def test_romanize(self, mock_run):
        mock_run.return_value.stdout = "konnichiwa"
        mock_run.return_value.return_code = 0

        result = self.ichiran.romanize("こんにちは")
        self.assertEqual(result, "konnichiwa")
        mock_run.assert_called_with(
            ["ichiran-cli", "--", "こんにちは"],
            capture_output=True,
            text=True,
            check=True
        )

    @patch("subprocess.run")
    def test_romanize_with_info(self, mock_run):
        mock_run.return_value.stdout = "konnichiwa\ninfo..."

        result = self.ichiran.romanize("こんにちは", with_info=True)
        self.assertEqual(result, "konnichiwa\ninfo...")
        mock_run.assert_called_with(
            ["ichiran-cli", "-i", "--", "こんにちは"],
            capture_output=True,
            text=True,
            check=True
        )

    @patch("subprocess.run")
    def test_romanize_full(self, mock_run):
        expected_json = [["konnichiwa"]]
        mock_run.return_value.stdout = json.dumps(expected_json)

        result = self.ichiran.romanize_full("こんにちは")
        self.assertEqual(result, expected_json)
        mock_run.assert_called_with(
            ["ichiran-cli", "-f", "--", "こんにちは"],
            capture_output=True,
            text=True,
            check=True
        )

    @patch("subprocess.run")
    def test_romanize_full_limit(self, mock_run):
        expected_json = [["konnichiwa"]]
        mock_run.return_value.stdout = json.dumps(expected_json)

        result = self.ichiran.romanize_full("こんにちは", limit=5)
        self.assertEqual(result, expected_json)
        mock_run.assert_called_with(
            ["ichiran-cli", "-f", "-l", "5", "--", "こんにちは"],
            capture_output=True,
            text=True,
            check=True
        )

    @patch("subprocess.run")
    def test_eval(self, mock_run):
        mock_run.return_value.stdout = "3"

        result = self.ichiran.eval("(+ 1 2)")
        self.assertEqual(result, "3")
        mock_run.assert_called_with(
            ["ichiran-cli", "-e", "--", "(+ 1 2)"],
            capture_output=True,
            text=True,
            check=True
        )

if __name__ == '__main__':
    unittest.main()
