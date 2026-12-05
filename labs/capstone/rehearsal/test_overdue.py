import unittest
from datetime import date

from overdue import WorkOrder


class OverdueTests(unittest.TestCase):
    def test_open_order_wo_10001(self):
        order = WorkOrder(opened=date(2026, 10, 16))
        self.assertTrue(order.is_overdue(date(2026, 10, 31)))

    def test_closed_order_stays_off_the_overdue_list(self):
        order = WorkOrder(opened=date(2026, 10, 1), closed=date(2026, 10, 22))
        self.assertFalse(order.is_overdue(date(2026, 10, 31)))
