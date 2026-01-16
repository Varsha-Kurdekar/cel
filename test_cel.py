from temperature import celsius_to_fahrenheit

def test_temp_case1():
    assert celsius_to_fahrenheit(0) == 32

def test_temp_case2():
    assert celsius_to_fahrenheit(25) == 77

def test_temp_case3():
    assert celsius_to_fahrenheit(100) == 212