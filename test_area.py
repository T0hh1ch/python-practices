import unittest
from unittest.mock import patch
from geometry import area
from display import show_area


class AreaTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(area(3, 4), 12)

    def test_zero(self):
        with self.assertRaises(ValueError):
            area(0, 4)

    def test_negative(self):
        with self.assertRaises(ValueError):
            area(3, -1)

    @patch("builtins.print")
    def test_print(self, mock_print):
        show_area(3, 4)
        mock_print.assert_called_once_with("Площадь: 12 м²")
