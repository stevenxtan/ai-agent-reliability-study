
import pytest

from calculator import add, subtract, multiply, divide


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (0, 0, 0),
        (-2, 3, 1),
        (-5, -5, -10),
        (100, 200, 300),
        (1000000, 2000000, 3000000),
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_subtract():
    assert subtract(5, 3) == 2



@pytest.mark.parametrize(
    "a, b, expected",
    [
        # Normal cases
        (2, 3, 6),
        (5, 4, 20),
        (10, 10, 100),
        (7, 8, 56),
        (1, 999, 999),
        (1000, 5, 5000),

        # Negative numbers
        (-2, 3, -6),
        (2, -3, -6),
        (-4, -5, 20),
        (-10, 10, -100),
        (-7, -8, 56),

        # Zero and boundaries
        (0, 0, 0),
        (0, 100, 0),
        (100, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),

        # Large integers
        (100000, 100000, 10000000000),
        (1000000000, 1000000000, 1000000000000000000),
        (999999999, 999999999, 999999998000000001),
        (-1000000000, 1000000000, -1000000000000000000),
        (-999999999, -999999999, 999999998000000001),

        # Small and unusual values
        (0.5, 0.5, 0.25),
        (0.1, 10, 1.0),
        (-0.5, 0.2, -0.1),
        (0.0001, 0.0001, 0.00000001),
    ]
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == pytest.approx(expected)


def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

