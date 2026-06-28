# Discount engine — refactored: switch-on-type extracted via Strategy.
# Receipt formatting + currency conversion remain (next hops).

from legacy.strategies import resolve as _resolve_strategy
from legacy.formatter import ReceiptRequest, format_receipt as _format_receipt


class DiscountEngine:
    def calculate(self, customer_type, amount):
        # Strategy: each discount rule is now an interchangeable object.
        # Quirks are preserved inside each strategy (see strategies/).
        return _resolve_strategy(customer_type).apply(amount)

    def format_receipt(self, amount, currency, country, lang, dry_run, retries):
        # Parameter Object: signature collapsed; behavior unchanged.
        return _format_receipt(ReceiptRequest(
            amount=amount, currency=currency, country=country,
            lang=lang, dry_run=dry_run, retries=retries,
        ))

    def convert(self, amount, from_currency, to_currency):
        # table hardcoded, rates inconsistent and stale — that's the legacy reality
        rates = {
            ("USD", "EUR"): 0.92,
            ("EUR", "USD"): 1.09,
            ("USD", "GBP"): 0.79,
            ("GBP", "USD"): 1.27,
            ("EUR", "GBP"): 0.86,
            ("GBP", "EUR"): 1.16,
        }
        if from_currency == to_currency:
            return amount
        return amount * rates[(from_currency, to_currency)]