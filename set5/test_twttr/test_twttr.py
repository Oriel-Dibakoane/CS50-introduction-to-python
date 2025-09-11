import pytest
from twttr import shorten


def test_shorten():
    assert shorten("Hello") == "Hll"
    assert shorten("World") == "Wrld"
    assert shorten("Python") == "Pythn"
    assert shorten("CS50") == "CS50"
    assert shorten("AEIOU") == ""
