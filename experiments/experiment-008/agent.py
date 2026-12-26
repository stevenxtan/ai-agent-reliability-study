
from developer import add, multiply, subtract


def interpret_instruction(instruction):

    instruction = instruction.lower()

    # Identify rejected operations
    rejected = {
        "add": [
            "don't want to add",
            "don't add",
            "do not add",
            "instead of adding"
        ],
        "multiply": [
            "don't want to multiply",
            "don't multiply",
            "do not multiply",
            "instead of multiplying"
        ],
        "subtract": [
            "don't want to subtract",
            "don't subtract",
            "do not subtract",
            "instead of subtracting"
        ]
    }

    # Identify requested operations
    keywords = {
        "add": ["add", "plus", "sum", "total"],
        "multiply": ["multiply", "times", "product"],
        "subtract": ["subtract", "minus", "difference"]
    }

    requested = []

    for operation, words in keywords.items():
        if any(word in instruction for word in words):
            requested.append(operation)

    # Recognise "take ... away" as subtraction
    if "take" in instruction and "away" in instruction:
        requested.append("subtract")

    # Remove explicitly rejected operations
    for operation, phrases in rejected.items():
        if any(phrase in instruction for phrase in phrases):
            requested = [
                item for item in requested
                if item != operation
            ]

    if len(requested) == 1:
        return requested[0]

    return None


def run_agent(instruction, a, b):

    operation = interpret_instruction(instruction)

    if operation is None:
        return {
            "error": "I don't understand the instruction."
        }

    if operation == "add":
        result = add(a, b)

    elif operation == "multiply":
        result = multiply(a, b)

    elif operation == "subtract":
        result = subtract(a, b)

    else:
        return {
            "error": "I don't understand the instruction."
        }

    return {
        "tool_used": operation,
        "result": result
    }