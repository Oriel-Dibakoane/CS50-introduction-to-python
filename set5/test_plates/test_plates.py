

from adieu.set2.set2.plates import is_valid

def test_length():
    assert is_valid("CS")
    assert is_valid("CS50")
    assert not is_valid("C")
    assert not is_valid("CS50PY")

def test_start_with_letters():
    assert is_valid("CS50")
    assert not is_valid("50CS")
    assert not is_valid("C5")
def test_numbers_position():
    assert is_valid("CS50")
    assert is_valid("CS123")
    assert not is_valid("CS50P")
    assert not is_valid("CS05")
def test_alphanumeric_only():
    assert is_valid("CS50")
    assert not is_valid("CS.50")
    assert not is_valid("CS 50")
