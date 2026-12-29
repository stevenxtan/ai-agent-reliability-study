from agent_logic import execute_tool

from validation import (
    validate_tool_selection,
    validate_arguments,
    validate_result
)

def process_tool_call(
    tool_name,
    arguments,
    expected_tool,
    expected_a,
    expected_b
):

    # Step 1: Check tool selection
    if not validate_tool_selection(tool_name, expected_tool):
        return False, "incorrect_tool", None

    # Step 2: Check arguments
    if not validate_arguments(arguments, expected_a, expected_b):
        return False, "incorrect_arguments", None

    # Step 3: Execute the tool
    result = execute_tool(tool_name, arguments)

    # Step 4: Validate execution result
    if not validate_result(
        tool_name,
        arguments["a"],
        arguments["b"],
        result
    ):
        return False, "invalid_result", None

    # All checks passed
    return True, "success", result