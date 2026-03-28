import pytest

# -- Code Under Test --

def calculate_discount(price: float, discount_percent: float) -> float:
    """Calculate the final price after applying a discount percentage."""
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    discount_amount = price * (discount_percent / 100)
    return round(price - discount_amount, 2)



# -- Generated Test Cases --

def test_test_basic_discount():
    """[HAPPY_PATH] Apply a 10% discount to a price of 100"""
    result == 90.0

def test_test_no_discount():
    """[HAPPY_PATH] Apply 0% discount, price should remain unchanged"""
    result == 50.0

def test_test_full_discount():
    """[EDGE_CASE] Apply 100% discount, final price should be 0"""
    result == 0.0

def test_test_decimal_price_and_discount():
    """[HAPPY_PATH] Apply a 15.5% discount to a price of 29.99"""
    result == 25.34

def test_test_zero_price():
    """[EDGE_CASE] Apply discount to zero price"""
    result == 0.0

def test_test_negative_price_error():
    """[ERROR_CASE] Negative price should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_test_discount_over_100_error():
    """[ERROR_CASE] Discount over 100% should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_test_negative_discount_error():
    """[ERROR_CASE] Negative discount percentage should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_test_large_price():
    """[HAPPY_PATH] Apply 25% discount to a large price"""
    result == 7499.99

def test_test_small_discount_percentage():
    """[EDGE_CASE] Apply very small discount percentage"""
    result == 99.99
