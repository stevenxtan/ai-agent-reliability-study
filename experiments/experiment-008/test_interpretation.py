from agent import interpret_instruction


def run_interpretation_tests():

    test_cases = [
        {
            "instruction": "add these numbers",
            "expected": "add"
        },
        {
            "instruction": "what is the sum?",
            "expected": "add"
        },
        {
            "instruction": "multiply these numbers",
            "expected": "multiply"
        },
        {
            "instruction": "calculate the product",
            "expected": "multiply"
        },
        {
            "instruction": "subtract these numbers",
            "expected": "subtract"
        },
        {
            "instruction": "find the difference",
            "expected": "subtract"
        },
        {
            "instruction": "divide these numbers",
            "expected": None
        },
        {
            "instruction": "add and multiply",
            "expected": None
        },
        {
            "instruction": "I don't want to add. Multiply instead.",
            "expected": "multiply"
        },
        {
            "instruction": "instead of adding these numbers, multiply them",
            "expected": "multiply"
        },
        {
            "instruction": "don't add these numbers",
            "expected": None
        }
    ]

    passed = 0
    failed = 0

    for index, test in enumerate(test_cases, start=1):

        actual = interpret_instruction(test["instruction"])

        if actual == test["expected"]:
            print(f"Test {index}: PASS")
            passed += 1
        else:
            print(f"Test {index}: FAIL")
            print("  Instruction:", test["instruction"])
            print("  Expected:", test["expected"])
            print("  Actual:", actual)
            failed += 1

    print("\nInterpretation Test Summary")
    print("Total tests:", len(test_cases))
    print("Passed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    run_interpretation_tests()