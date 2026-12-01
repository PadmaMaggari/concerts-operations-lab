import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def is_valid_order(path):
    order = ET.parse(path).getroot()
    order_id = (order.findtext("OrderId") or "").strip()
    customer_id = (order.findtext("CustomerId") or "").strip()
    amount_text = (order.findtext("TotalAmount") or "").strip()
    currency = (order.findtext("Currency") or "").strip()

    try:
        amount = Decimal(amount_text)
    except InvalidOperation:
        return False

    return bool(
        order_id
        and customer_id
        and amount.is_finite()
        and amount > 0
        and len(currency) == 3
        and currency.isascii()
        and currency.isalpha()
        and currency.isupper()
    )


class OrderFixtureTests(unittest.TestCase):
    def test_valid_fixture_passes_order_rules(self):
        self.assertTrue(is_valid_order(ROOT / "test-data/valid-order.xml"))

    def test_invalid_fixture_is_rejected_for_missing_order_id(self):
        self.assertFalse(is_valid_order(ROOT / "test-data/invalid-order.xml"))


if __name__ == "__main__":
    unittest.main()
