
import pytest
from validation import (
    validate_result,
    validate_tool_selection,
    validate_arguments
)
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


def test_correct_tool_selection():

    assert validate_tool_selection("multiply", "multiply") is True


def test_incorrect_tool_selection():

    assert validate_tool_selection("add", "multiply") is False


def test_unknown_tool_selection():

    assert validate_tool_selection("divide", "multiply") is False

def test_correct_arguments():

    assert validate_arguments(
        {"a": 15, "b": 6}, 15, 6
    ) is True


def test_incorrect_arguments():

    assert validate_arguments(
        {"a": 15, "b": 7}, 15, 6
    ) is False


def test_missing_argument():

    assert validate_arguments(
        {"a": 15}, 15, 6
    ) is False

def test_arguments_not_dictionary():

    assert validate_arguments(
        [15, 6], 15, 6
    ) is False


def test_arguments_with_extra_field():

    assert validate_arguments(
        {"a": 15, "b": 6, "c": 10}, 15, 6
    ) is False


def test_arguments_with_boolean():

    assert validate_arguments(
        {"a": True, "b": 6}, 15, 6
    ) is False