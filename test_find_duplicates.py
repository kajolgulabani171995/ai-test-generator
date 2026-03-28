import pytest

# -- Code Under Test --

def find_duplicates(items: list) -> list:
    """Return a list of duplicate values found in the input list."""
    if not isinstance(items, list):
        raise TypeError("Input must be a list")
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)



# -- Generated Test Cases --

def test_test_simple_duplicates():
    """[HAPPY_PATH] Find duplicates in a list with obvious repeated integers"""
    set(result) == {1, 2}

def test_test_string_duplicates():
    """[HAPPY_PATH] Find duplicate strings in a list"""
    set(result) == {"apple", "banana"}

def test_test_no_duplicates():
    """[HAPPY_PATH] List with no duplicates should return empty list"""
    result == []

def test_test_empty_list():
    """[EDGE_CASE] Empty list should return empty list"""
    result == []

def test_test_single_element():
    """[EDGE_CASE] Single element list has no duplicates"""
    result == []

def test_test_all_duplicates():
    """[EDGE_CASE] List where all elements are the same"""
    result == [5]

def test_test_mixed_types():
    """[HAPPY_PATH] List with mixed types including duplicates"""
    set(result) == {1, "1"}

def test_test_none_values():
    """[EDGE_CASE] List with None values that are duplicated"""
    result == [None]

def test_test_not_a_list_raises_error():
    """[ERROR_CASE] Non-list input should raise TypeError"""
    isinstance(result, type) and issubclass(result, TypeError)

def test_test_tuple_input_raises_error():
    """[ERROR_CASE] Tuple input should raise TypeError"""
    isinstance(result, type) and issubclass(result, TypeError)

def test_test_float_duplicates():
    """[HAPPY_PATH] Find duplicate floating point numbers"""
    result == [1.5]

def test_test_multiple_occurrences():
    """[HAPPY_PATH] Element appearing 3 times still counted as single duplicate"""
    set(result) == {7, 8}
