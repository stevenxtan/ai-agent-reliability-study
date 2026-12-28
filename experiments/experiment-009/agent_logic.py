def multiply(a, b):
    return a * b


def add(a, b):
    return a + b


def execute_tool(tool_name, arguments):

    if tool_name not in ("multiply", "add"):
        raise ValueError(f"Unknown tool: {tool_name}")
    if not isinstance(arguments, dict):
        raise TypeError("Arguments must be a dictionary")
    if "a" not in arguments or "b" not in arguments:
        raise ValueError("Missing required arguments: a and b")
    if set(arguments.keys()) != {"a", "b"}:
        raise ValueError("Unexpected arguments: only a and b are allowed")
    if (
        isinstance(arguments["a"], bool)
        or isinstance(arguments["b"], bool)
        or not isinstance(arguments["a"], (int, float))
        or not isinstance(arguments["b"], (int, float))
    ):
        raise TypeError("Arguments a and b must be numbers, not booleans")

    if tool_name == "multiply":
        return multiply(arguments["a"], arguments["b"])

    elif tool_name == "add":
        return add(arguments["a"], arguments["b"])
