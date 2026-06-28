"""Strategy family for the discount engine.

Each strategy preserves the EXACT legacy behavior including quirks:
  - Silver: 10% then round DOWN to nearest multiple of 5
  - Gold:   20% then flat 100 voucher for orders > 500
  - Vip:    30% but never below 50
  - Identity (default for unknown types): return amount unchanged
"""
from typing import Protocol, runtime_checkable


@runtime_checkable
class DiscountStrategy(Protocol):
    def apply(self, amount): ...


class RegularStrategy:
    def apply(self, amount):
        return amount


class SilverStrategy:
    def apply(self, amount):
        # quirk preserved: round DOWN to nearest multiple of 5
        raw = amount * 0.9
        return int(raw // 5 * 5)


class GoldStrategy:
    def apply(self, amount):
        discounted = amount * 0.8
        if amount > 500:  # quirk preserved: voucher only when strictly > 500
            discounted -= 100
        return discounted


class VipStrategy:
    def apply(self, amount):
        discounted = amount * 0.7
        return max(discounted, 50.0)  # quirk preserved: floor 50


class IdentityStrategy:
    """Default for unknown customer types — returns amount unchanged (legacy silent behavior)."""
    def apply(self, amount):
        return amount


# Registry: stable lookup instead of switch-on-type.
REGISTRY = {
    "regular": RegularStrategy(),
    "silver": SilverStrategy(),
    "gold":   GoldStrategy(),
    "vip":    VipStrategy(),
}


def resolve(customer_type) -> DiscountStrategy:
    # unknown -> Identity, preserving legacy silent fallback.
    return REGISTRY.get(customer_type, IdentityStrategy())