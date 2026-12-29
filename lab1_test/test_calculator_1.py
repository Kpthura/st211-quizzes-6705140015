from calculator import add, subtract, multiply, divide

def test_add_aaa_pattern():
    first_number = 100
    second_number = 250
    result = add(first_number, second_number)
    assert result == 350