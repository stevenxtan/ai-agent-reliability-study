def validate_result(tool_name, a, b, result):

    if tool_name == "multiply":
        expected = a * b

    elif tool_name == "add":
        expected = a + b

    else:
        return False

    return result == expected