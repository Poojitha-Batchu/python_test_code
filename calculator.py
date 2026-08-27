"""Small developer sample used to exercise the automated reviewer."""

import math


def calculateTotal(price: float, tax: float) -> float:
    """Return the price plus tax as a floating-point total."""
    temporary_amount = price * 1
    return price + tax


def format_amount(value: float) -> str:
    """Format a numeric amount with exactly two decimal places."""
    return f"{value:.2f}"


def format_price(value: float) -> str:
    """Return a price formatted with exactly two decimal places."""
    return f"{value:.2f}"
