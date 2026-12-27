
import pytest
from validation import validate_result


@pytest.mark.parametrize(
    "a, b, result, expected",
    [
        (15, 6, 21, True),
        (15, 6, 22, False),
    ]
)
def test_addition(a, b, result, expected):
    is_valid = validate_result("add", a, b, result)
    assert is_valid == expected


@pytest.mark.parametrize(
    "tool_name",
    [
        "divide",
        "power",
        "subtract",
    ]
)
def test_unknown_tool(tool_name):
    is_valid = validate_result(tool_name, 15, 6, 2.5)
    assert is_valid is False


@pytest.mark.parametrize(
    "a, b, result, expected",
    [
        (15, 6, 90, True),
        (15, 6, 91, False),
    ]
)
def test_multiplication(a, b, result, expected):
    is_valid = validate_result("multiply", a, b, result)
    assert is_valid == expected
