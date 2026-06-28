"""Parameter Object for receipt formatting — collapses the 6-param method
signature into a single, self-documenting value object. Behavior is unchanged.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class ReceiptRequest:
    amount: float
    currency: str
    country: str
    lang: str
    dry_run: bool = False
    retries: int = 0


def format_receipt(req: ReceiptRequest) -> str:
    # exact same logic as the legacy method, no behavior change
    symbol = {"EUR": "€", "USD": "$", "GBP": "£"}.get(req.currency, "?")
    prefix = "[DRY] " if req.dry_run else ""
    label = {"IT": "Totale", "US": "Total", "GB": "Total"}.get(req.country, "Total")
    if req.lang == "it":
        label = "Totale"
    elif req.lang == "en":
        label = "Total"
    return f"{prefix}{label}: {symbol}{req.amount:.2f} (retries={req.retries})"