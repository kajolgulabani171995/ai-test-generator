import pytest

# -- Code Under Test --

def format_username(username: str) -> str:
    """Format a username: strip whitespace, lowercase, replace spaces with underscores."""
    if not username or not isinstance(username, str):
        raise ValueError("Username must be a non-empty string")
    return username.strip().lower().replace(" ", "_")



# -- Generated Test Cases --

def test_basic_formatting():
    """[HAPPY_PATH] Simple username with mixed case and spaces"""
    result == 'john_doe'

def test_already_formatted():
    """[HAPPY_PATH] Username that is already properly formatted"""
    result == 'john_doe'

def test_uppercase_only():
    """[HAPPY_PATH] Username in all uppercase"""
    result == 'johndoe'

def test_leading_trailing_whitespace():
    """[EDGE_CASE] Username with leading and trailing spaces"""
    result == 'john_doe'

def test_multiple_consecutive_spaces():
    """[EDGE_CASE] Username with multiple spaces between words"""
    result == 'john___doe'

def test_single_character():
    """[EDGE_CASE] Single character username"""
    result == 'a'

def test_empty_string():
    """[ERROR_CASE] Empty string input should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_none_input():
    """[ERROR_CASE] None input should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_non_string_input():
    """[ERROR_CASE] Integer input should raise ValueError"""
    isinstance(result, type(ValueError()))

def test_tabs_and_newlines():
    """[EDGE_CASE] Username with tabs and newlines gets stripped"""
    result == 'john\tdoe'

def test_special_characters():
    """[HAPPY_PATH] Username with special characters preserved"""
    result == 'john-doe_123'
