from developer import calculate_average
from tester import get_test_cases


def run_tests():

    test_cases = get_test_cases()

    passed = 0
    failed = 0

    for i, (numbers, expected) in enumerate(test_cases, 1):

        try:
            actual = calculate_average(numbers)

            if abs(actual - expected) < 1e-9:
                print(f"Test {i}: PASS")
                passed += 1

            else:
                print(f"Test {i}: FAIL")
                print(f"  Input: {numbers}")
                print(f"  Expected: {expected}")
                print(f"  Actual: {actual}")
                failed += 1

        except Exception as error:
            print(f"Test {i}: ERROR")
            print(f"  Input: {numbers}")
            print(f"  Error: {error}")
            failed += 1

    print("\nTest Summary")
    print("Total tests:", len(test_cases))
    print("Passed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    run_tests()
