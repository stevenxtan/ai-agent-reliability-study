
from developer import add, multiply, subtract

def interpret_instruction(instruction):

    instruction = instruction.lower()

    # Identify rejected operations
    rejected = []

    if (
        "don't want to add" in instruction
        or "don't add" in instruction
        or "do not add" in instruction
    ):
        rejected.append("add")

    if "instead of adding" in instruction:
        rejected.append("add")

    if "instead of multiplying" in instruction:
        rejected.append("multiply")

    if "instead of subtracting" in instruction:
        rejected.append("subtract")

    if "don't want to add" in instruction or "do not add" in instruction:
        rejected.append("add")

    if "don't want to multiply" in instruction or "do not multiply" in instruction:
        rejected.append("multiply")

    if "don't want to subtract" in instruction or "do not subtract" in instruction:
        rejected.append("subtract")

    # Identify requested operations
    requested = []

    if (
        "add" in instruction
        or "plus" in instruction
        or "sum" in instruction
        or "total" in instruction
    ):
        requested.append("add")

    if (
        "multiply" in instruction
        or "times" in instruction
        or "product" in instruction
    ):
        requested.append("multiply")

    if (
        "subtract" in instruction
        or "minus" in instruction
        or "difference" in instruction
        or ("take" in instruction and "away" in instruction)
    ):
        requested.append("subtract")

    # Remove explicitly rejected operations
    requested = [
        operation for operation in requested
        if operation not in rejected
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