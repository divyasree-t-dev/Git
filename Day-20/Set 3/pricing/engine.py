"""Retail price calculation utilities."""
from dataclasses import dataclass

@dataclass(frozen=True)
class PriceRule:
    name: str
    discount_percent: float
    active: bool = True

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Rule name is required")
        if not 0 <= self.discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100")


def calculate_price(original_price: float, rule: PriceRule | None = None) -> float:
    """Calculate the final price after applying an optional active discount."""
    if isinstance(original_price, bool) or not isinstance(original_price, (int, float)):
        raise ValueError("Original price must be numeric")
    if original_price < 0:
        raise ValueError("Original price cannot be negative")
    if rule is None or not rule.active:
        return round(float(original_price), 2)
    discounted = original_price * (1 - rule.discount_percent / 100)
    return round(discounted, 2)
