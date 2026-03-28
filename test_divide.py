import pytest

# -- Code Under Test --

def divide(a, b):
    """Divide a by b and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b



# -- Generated Test Cases --

def test_divide_positive_numbers():
    """[HAPPY_PATH] Divide two positive numbers"""
    result == 5.0

def test_divide_negative_by_positive():
    """[HAPPY_PATH] Divide a negative number by a positive number"""
    result == -5.0

def test_divide_positive_by_negative():
    """[HAPPY_PATH] Divide a positive number by a negative number"""
    result == -5.0

def test_divide_by_one():
    """[EDGE_CASE] Divide a number by 1 returns the same number"""
    result == 42.0

def test_divide_zero_by_number():
    """[EDGE_CASE] Divide zero by a non-zero number returns zero"""
    result == 0.0

def test_divide_decimal_numbers():
    """[HAPPY_PATH] Divide two decimal numbers"""
    result == 3.0

def test_divide_by_zero():
    """[ERROR_CASE] Dividing by zero raises ValueError"""
    isinstance(result, ValueError)

def test_divide_negative_by_negative():
    """[HAPPY_PATH] Divide two negative numbers"""
    result == 5.0
