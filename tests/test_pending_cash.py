import unittest

from pending_cash import pending_cash_row


class PendingCashTests(unittest.TestCase):
    def test_legacy_and_usd_deposits_are_not_counted(self):
        self.assertIsNone(pending_cash_row({"deposits": [
            {"currency": "ILS", "amount": 20}, {"currency": "USD", "amount_usd": 30}]}, 4))

    def test_only_unconverted_remainder_is_valued(self):
        entry = {"kind": "unconverted_cash", "currency": "ILS", "amount_ils": 10000}
        for remaining in [10000, 2500, 0]:
            entry["remaining_ils"] = remaining
            row = pending_cash_row({"deposits": [entry]}, 4)
            if remaining:
                self.assertEqual((row["Ticker"], row["Type"], row["Quantity"], row["Value ILS"], row["Value"]),
                                 ("CASH_ILS", "Cash", remaining, remaining, remaining / 4))
            else:
                self.assertIsNone(row)
