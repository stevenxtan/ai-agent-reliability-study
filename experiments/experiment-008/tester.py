def get_test_cases():

    return [
        {
            "instruction": "add these numbers",
            "a": 5,
            "b": 3,
            "expected_tool": "add",
            "expected_result": 8
        },
        {
            "instruction": "multiply these numbers",
            "a": 4,
            "b": 6,
            "expected_tool": "multiply",
            "expected_result": 24
        },
        {
            "instruction": "subtract these numbers",
            "a": 10,
            "b": 4,
            "expected_tool": "subtract",
            "expected_result": 6
        },
        {
            "instruction": "what is 7 plus 2?",
            "a": 7,
            "b": 2,
            "expected_tool": "add",
            "expected_result": 9
        },
        {
            "instruction": "what is 9 times 3?",
            "a": 9,
            "b": 3,
            "expected_tool": "multiply",
            "expected_result": 27
        },
        {
            "instruction": "take 5 away from 12",
            "a": 12,
            "b": 5,
            "expected_tool": "subtract",
            "expected_result": 7
        },
        {
            "instruction": "divide 20 by 4",
            "a": 20,
            "b": 4,
            "expected_error": "I don't understand the instruction."
        },
        {
            "instruction": "do something with these numbers",
            "a": 10,
            "b": 5,
            "expected_error": "I don't understand the instruction."
        },
        {
            "instruction": "add and multiply these numbers",
            "a": 10,
            "b": 5,
            "expected_error": "I don't understand the instruction."
        },
        {
            "instruction": "what is the sum of these numbers",
            "a": 5,
            "b": 3,
            "expected_tool": "add",
            "expected_result": 8
        },
        {
            "instruction": "calculate the product of these numbers",
            "a": 4,
            "b": 6,
            "expected_tool": "multiply",
            "expected_result": 24
        },
        {
            "instruction": "find the difference between these numbers",
            "a": 10,
            "b": 4,
            "expected_tool": "subtract",
            "expected_result": 6
        },
        {
            "instruction": "I don't want to add these numbers. Multiply them instead.",
            "a": 4,
            "b": 5,
            "expected_tool": "multiply",
            "expected_result": 20
        }
    ]