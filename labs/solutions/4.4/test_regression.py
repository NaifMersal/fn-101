import unittest

from work_order import WorkOrder


class RegressionTests(unittest.TestCase):
    def test_updates_belong_to_one_order(self) -> None:
        first = WorkOrder("WO-1")
        second = WorkOrder("WO-2")

        first.add_update("Crew assigned")

        self.assertEqual(first.updates, ["Crew assigned"])
        self.assertEqual(second.updates, [])
