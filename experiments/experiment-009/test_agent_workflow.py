from agent_workflow import process_tool_call
from unittest.mock import patch

def test_successful_multiplication():

    with patch(
        "agent_workflow.execute_tool",
        return_value=90
    ) as mock_execute:

        is_valid, status, result = process_tool_call(
            "multiply",
            {"a": 15, "b": 6},
            "multiply",
            15,
            6
        )

        mock_execute.assert_called_once_with(
            "multiply",
            {"a": 15, "b": 6}
        )

    assert is_valid is True
    assert status == "success"
    assert result == 90

def test_incorrect_tool_selection():

    with patch("agent_workflow.execute_tool") as mock_execute:

        is_valid, status, result = process_tool_call(
            "multiply",
            {"a": 15, "b": 6},
            "add",
            15,
            6
        )

        mock_execute.assert_not_called()

    assert is_valid is False
    assert status == "incorrect_tool"
    assert result is None

def test_incorrect_arguments():

    with patch("agent_workflow.execute_tool") as mock_execute:

        is_valid, status, result = process_tool_call(
            "multiply",
            {"a": 15, "b": 7},
            "multiply",
            15,
            6
        )

        mock_execute.assert_not_called()

    assert is_valid is False
    assert status == "incorrect_arguments"
    assert result is None

def test_corrupted_execution_result():

    with patch(
        "agent_workflow.execute_tool",
        return_value=91
    ):

        is_valid, status, result = process_tool_call(
            "multiply",
            {"a": 15, "b": 6},
            "multiply",
            15,
            6
        )

    assert is_valid is False
    assert status == "invalid_result"
    assert result is None