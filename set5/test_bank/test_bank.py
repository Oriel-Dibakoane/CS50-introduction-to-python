import pytest
from bank import value

def test_value():
    assert value("hello") == 0
    assert value("hi") == 20
    assert value("Howdy") == 20
    assert value("Good morning") == 100
    assert value("123") == 100
