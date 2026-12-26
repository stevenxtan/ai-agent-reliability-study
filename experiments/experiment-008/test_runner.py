from agent import run_agent
from tester import get_test_cases


def run_tests():

    test_cases = get_test_cases()

    total = 0
    passed = 0
    failed = 0

    for index, test in enumerate(test_cases, start=1):

        total += 1

        try:
            actual = run_agent(
                test["instruction"],
                test["a"],
                test["b"]
            )
            if "expected_error" in test:

                error_correct = (
                    actual.get("error") == test["expected_error"]
                )

                if error_correct:
                    print(f"Test {index}: PASS")
                    passed += 1
                else:
                    print(f"Test {index}: FAIL")
                    print("  Expected error:", test["expected_error"])
                    print("  Actual error:", actual.get("error"))
                    failed += 1

                continue
            tool_correct = (
                actual.get("tool_used") == test["expected_tool"]
            )

            result_correct = (
                actual.get("result") == test["expected_result"]
            )

            if tool_correct and result_correct:
                print(f"Test {index}: PASS")
                passed += 1
            else:
                print(f"Test {index}: FAIL")
                print("  Expected tool:", test["expected_tool"])
                print("  Actual tool:", actual.get("tool_used"))
                print("  Expected result:", test["expected_result"])
                print("  Actual result:", actual.get("result"))
                failed += 1

        except Exception as error:
            print(f"Test {index}: ERROR - {error}")
            failed += 1

    print("\nTest Summary")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    run_tests()