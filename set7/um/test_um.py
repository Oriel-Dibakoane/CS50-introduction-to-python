from um import count

def test_single_um():
    assert count("hello, um, world") == 1

def test_multiple_ums():
    assert count("Um, I think um we should go um now") == 3

def test_no_um():
    assert count("yummy umbrella") == 0

def test_case_insensitivity():
    assert count("UM um uM Um") == 4

def test_um_with_punctuation():
    assert count("Well, um! Are you ready? um.") == 2
