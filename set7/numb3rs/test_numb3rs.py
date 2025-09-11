from numb3rs import validate

def test_valid():
    assert validate("192.168.1.1") == True
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True
    assert validate("10.0.0.1") == True

def test_invalid_numbers():
    assert validate("256.100.50.25") == False
    assert validate("192.168.001.1") == False
    assert validate("999.999.999.999") == False
    assert validate("123.456.78.90") == False

def test_invalid_format():
    assert validate("192.168.1") == False
    assert validate("192.168.1.1.1") == False
    assert validate("192.168..1") == False
    assert validate("abc.def.ghi.jkl") == False
    assert validate("") == False
