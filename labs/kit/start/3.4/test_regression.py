"""A small regression test checks an example that used to fail.

    python -m unittest test_regression.py
"""

import unittest
from pathlib import Path

from miqyas.anomalies import median
from miqyas.readings import load_readings

TINY = Path("data/tiny.csv")


class RegressionTests(unittest.TestCase):
    def test_first_report(self):
        # Run a small example that reproduces the first report.
        self.fail("add the first regression check")

    def test_second_report(self):
        # Run a small example that reproduces the second report.
        self.fail("add the second regression check")
