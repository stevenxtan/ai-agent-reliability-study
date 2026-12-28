def validate_result(tool_name, a, b, result):

    if tool_name == "multiply":
        expected = a * b

    elif tool_name == "add":
        expected = a + b

    else:
        return False

    return result == expected

def validate_tool_selection(requested_tool, expected_tool):

    return requested_tool == expected_tool

def validate_arguments(arguments, expected_a, expected_b):

    if not isinstance(arguments, dict):
        return False

    if set(arguments.keys()) != {"a", "b"}:
        return False

    if (
        isinstance(arguments["a"], bool)
        or isinstance(arguments["b"], bool)
    ):
        return False

    return (
        arguments["a"] == expected_a
        and arguments["b"] == expected_b
    )