"""Tests for restock transition rules."""

import unittest

from src.inventory import StockStatus
from src.transitions import should_notify_restock


class RestockTransitionTests(unittest.TestCase):
    def test_out_of_stock_to_in_stock_triggers_alert(self):
        self.assertTrue(
            should_notify_restock(
                StockStatus.OUT_OF_STOCK.value,
                StockStatus.IN_STOCK.value,
            )
        )

    def test_in_stock_to_in_stock_does_not_trigger(self):
        self.assertFalse(
            should_notify_restock(
                StockStatus.IN_STOCK.value,
                StockStatus.IN_STOCK.value,
            )
        )

    def test_unknown_to_in_stock_does_not_trigger(self):
        self.assertFalse(
            should_notify_restock(
                StockStatus.UNKNOWN.value,
                StockStatus.IN_STOCK.value,
            )
        )

    def test_in_stock_to_out_of_stock_does_not_trigger(self):
        self.assertFalse(
            should_notify_restock(
                StockStatus.IN_STOCK.value,
                StockStatus.OUT_OF_STOCK.value,
            )
        )

    def test_unknown_current_state_does_not_trigger(self):
        self.assertFalse(
            should_notify_restock(
                StockStatus.OUT_OF_STOCK.value,
                StockStatus.UNKNOWN.value,
            )
        )


if __name__ == "__main__":
    unittest.main()
