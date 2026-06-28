"""Characterization tests for legacy DiscountEngine.

PIN CURRENT BEHAVIOR — these tests describe what the code DOES, not what it
SHOULD do. Several asserts lock known quirks (':' comments); a refactor must
keep them green or consciously decide to change behavior later.

These tests stayed UNCHANGED across the whole refactor (Strategy + Parameter
Object). That unchanged-green suite is the proof behavior was preserved.
"""
import unittest
from legacy.discount import DiscountEngine


class TestCalculate(unittest.TestCase):
    def setUp(self):
        self.e = DiscountEngine()

    def test_regular_no_discount(self):
        self.assertEqual(self.e.calculate("regular", 100), 100)

    def test_silver_ten_percent_rounded_down_to_5(self):
        # quirk: 90 -> rounded DOWN to nearest multiple of 5 -> 90 (already)
        self.assertEqual(self.e.calculate("silver", 100), 90)
        # quirk: 1003*0.9=902.7 -> 900
        self.assertEqual(self.e.calculate("silver", 1003), 900)
        # quirk: 101*0.9=90.9 -> 90
        self.assertEqual(self.e.calculate("silver", 101), 90)

    def test_gold_twenty_percent(self):
        self.assertEqual(self.e.calculate("gold", 100), 80)

    def test_gold_big_order_100_voucher(self):
        # quirk: gold orders > 500 get extra flat 100 off after 20%
        self.assertEqual(self.e.calculate("gold", 600), 600 * 0.8 - 100)  # 380
        self.assertEqual(self.e.calculate("gold", 500), 400)   # not > 500: no voucher
        self.assertEqual(self.e.calculate("gold", 501), 501 * 0.8 - 100)  # 300.8

    def test_vip_thirty_percent_with_floor_50(self):
        self.assertEqual(self.e.calculate("vip", 1000), 700)
        # quirk: vip never below 50
        self.assertEqual(self.e.calculate("vip", 10), 50.0)
        self.assertEqual(self.e.calculate("vip", 100), 70)   # 0.7*100=70 > floor
        self.assertEqual(self.e.calculate("vip", 1), 50.0)

    def test_unknown_type_silently_returns_full_amount(self):
        # quirk: unknown customer type is NOT an error -> returns amount unchanged
        self.assertEqual(self.e.calculate("platinum", 100), 100)
        self.assertEqual(self.e.calculate("", 42), 42)
        self.assertEqual(self.e.calculate(None, 42), 42)


class TestFormatReceipt(unittest.TestCase):
    def setUp(self):
        self.e = DiscountEngine()

    def test_basic_format_eur_it(self):
        s = self.e.format_receipt(12.5, "EUR", "IT", "it", False, 0)
        self.assertEqual(s, "Totale: €12.50 (retries=0)")

    def test_dry_run_prefix(self):
        s = self.e.format_receipt(1.0, "USD", "US", "en", True, 3)
        self.assertEqual(s, "[DRY] Total: $1.00 (retries=3)")

    def test_unknown_currency_symbol_question_mark(self):
        # quirk: unknown currency -> "?" symbol
        s = self.e.format_receipt(9.99, "JPY", "JP", "en", False, 0)
        self.assertEqual(s, "Total: ?9.99 (retries=0)")

    def test_lang_overrides_country_label(self):
        # quirk: lang has priority over country for the label
        s = self.e.format_receipt(1.0, "EUR", "US", "it", False, 0)
        self.assertEqual(s, "Totale: €1.00 (retries=0)")
        s = self.e.format_receipt(1.0, "EUR", "IT", "en", False, 0)
        self.assertEqual(s, "Total: €1.00 (retries=0)")


class TestConvert(unittest.TestCase):
    def setUp(self):
        self.e = DiscountEngine()

    def test_identity(self):
        self.assertEqual(self.e.convert(100, "EUR", "EUR"), 100)

    def test_usd_to_eur(self):
        self.assertEqual(self.e.convert(100, "USD", "EUR"), 92)

    def test_eur_to_usd(self):
        # quirk: float multiply -> 109.00000000000001 (pin the EXACT legacy output)
        self.assertEqual(self.e.convert(100, "EUR", "USD"), 109.00000000000001)

    def test_usd_to_gbp(self):
        self.assertEqual(self.e.convert(100, "USD", "GBP"), 79)


if __name__ == "__main__":
    unittest.main(verbosity=2)