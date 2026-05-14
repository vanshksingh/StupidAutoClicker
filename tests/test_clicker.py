import unittest
from unittest.mock import patch
from clicker import AutoClicker


class TestAutoClicker(unittest.TestCase):
    def test_invalid_cps_raises(self):
        with patch('clicker.Controller'):
            with self.assertRaises(ValueError):
                AutoClicker(0)

    def test_delay_calculation(self):
        with patch('clicker.Controller'):
            c = AutoClicker(20)
            self.assertAlmostEqual(c.delay, 0.05)
