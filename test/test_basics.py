def add(a, b):
    return a + b


def test_add():
    result = add(3, 3)
    assert result == 6


def test_add_negative():
    result = add(1, -1)
    assert result == 0
