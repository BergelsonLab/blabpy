import unittest

import pandas as pd

from blabpy.utils import days_to_months


class TestDaysToMonths(unittest.TestCase):
    def test_whole_days(self):
        for days, months in [(0, 0), (15, 0), (16, 1), (45, 1), (46, 2), (365, 12)]:
            with self.subTest(days=days):
                self.assertEqual(days_to_months(days), months)

    def test_half_months_round_to_even(self):
        for half, months in [(0.5, 0), (1.5, 2), (2.5, 2)]:
            days = half * 30.435
            self.assertEqual(days / 30.435, half)
            with self.subTest(days=days):
                self.assertEqual(days_to_months(days), months)

    def test_series_preserves_index_and_missing_values(self):
        days = pd.Series([15, 16, None], index=['a', 'b', 'c'])
        expected = pd.Series([0, 1, None], index=days.index)
        pd.testing.assert_series_equal(days_to_months(days), expected)
