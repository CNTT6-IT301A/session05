from count_digits import count_digits


def test_single_digit():
    assert count_digits(7) == 1


def test_multiple_digits():
    assert count_digits(12345) == 5


def test_zero():
    assert count_digits(0) == 1


def test_negative_single_digit():
    assert count_digits(-7) == 1


def test_negative_multiple_digits():
    assert count_digits(-12345) == 5


def test_number_with_trailing_zeros():
    assert count_digits(1000) == 4


def test_largest_single_digit():
    assert count_digits(9) == 1


def test_smallest_two_digit():
    assert count_digits(10) == 2
