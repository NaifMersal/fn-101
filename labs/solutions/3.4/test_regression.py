"""Regression tests for the two reports."""

import unittest
from pathlib import Path

from miqyas.anomalies import median
from miqyas.readings import load_readings

TINY = Path("data/tiny.csv")


class RegressionTests(unittest.TestCase):
    def test_a_second_call_starts_without_seen_readings(self):
        first, _ = load_readings(TINY, {"M-0001"})
        second, rejected = load_readings(TINY, {"M-0001"})
        self.assertEqual(len(first), 2)
        self.assertEqual(len(second), 2, str(rejected))

    def test_median_is_independent_of_order(self):
        self.assertEqual(median([3.0, 1.0, 2.0]), 2.0)
        self.assertEqual(median([4.0, 1.0, 3.0, 2.0]), 2.5)
