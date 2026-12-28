import pytest
from agent_logic import execute_tool


def test_multiply():
    result = execute_tool("multiply", {"a": 15, "b": 6})
    assert result == 90


def test_add():
    result = execute_tool("add", {"a": 15, "b": 6})
    assert result == 21


def test_unknown_tool():
    with pytest.raises(ValueError):
        execute_tool("divide", {"a": 15, "b": 6})


def test_missing_argument():
    with pytest.raises(ValueError):
        execute_tool("multiply", {"a": 15})


def test_invalid_argument_type():
    with pytest.raises(TypeError):
        execute_tool("multiply", "15, 6")


@pytest.mark.parametrize(
    "value",
    [
        "fifteen",
        None,
        True,
        False,
    ],
)
def test_invalid_argument_value(value):
    with pytest.raises(TypeError):
        execute_tool("multiply", {"a": value, "b": 6})


@pytest.mark.parametrize(
    "arguments",
    [
        {"a": True, "b": 6},
        {"a": False, "b": 6},
        {"a": 15, "b": True},
        {"a": 15, "b": False},
    ],
)
def test_boolean_argument(arguments):
    with pytest.raises(TypeError):
        execute_tool("multiply", arguments)


def test_decimal_multiplication():
    result = execute_tool("multiply", {"a": 2.5, "b": 4})
    assert result == 10.0


def test_negative_multiplication():
    result = execute_tool("multiply", {"a": -5, "b": 6})
    assert result == -30


def test_decimal_addition():
    result = execute_tool("add", {"a": 2.5, "b": 1.5})
    assert result == 4.0


def test_unexpected_argument():
    with pytest.raises(ValueError):
        execute_tool("multiply", {"a": 15, "b": 6, "c": 100})


def test_empty_arguments():
    with pytest.raises(ValueError):
        execute_tool("multiply", {})
