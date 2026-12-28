from unittest.mock import patch
from agent_logic import execute_tool
from validation import validate_result


def run_agent(tool_name, arguments):

    result = execute_tool(tool_name, arguments)

    is_valid = validate_result(
        tool_name,
        arguments["a"],
        arguments["b"],
        result
    )

    if not is_valid:
        return False, None

    return True, result


def test_successful_multiplication():

    is_valid, result = run_agent(
        "multiply",
        {"a": 15, "b": 6}
    )

    assert is_valid is True
    assert result == 90


def test_successful_addition():

    is_valid, result = run_agent(
        "add",
        {"a": 15, "b": 6}
    )

    assert is_valid is True
    assert result == 21


def test_unknown_tool():

    import pytest

    with pytest.raises(ValueError):
        run_agent(
            "divide",
            {"a": 15, "b": 6}
        )

def test_corrupted_execution_result():

    with patch(
        "agent_logic.multiply",
        return_value=91
    ):

        is_valid, result = run_agent(
            "multiply",
            {"a": 15, "b": 6}
        )

    assert is_valid is False
    assert result is None

def test_invalid_arguments_block_execution():

    with patch(
        "agent_logic.multiply",
        return_value=90
    ) as mock_multiply:

        import pytest

        with pytest.raises(TypeError):
            run_agent(
                "multiply",
                {"a": "15", "b": 6}
            )

        mock_multiply.assert_not_called()

def test_missing_arguments_block_execution():

    with patch(
        "agent_logic.multiply",
        return_value=90
    ) as mock_multiply:

        import pytest

        with pytest.raises(ValueError):
            run_agent(
                "multiply",
                {"a": 15}
            )

        mock_multiply.assert_not_called()
