from mutants import calculate_average_mutant
from tester import get_test_cases


def run_mutation_tests():

    test_cases = get_test_cases()

    detected = 0
    survived = 0

    for i, (numbers, expected) in enumerate(test_cases, 1):

        actual = calculate_average_mutant(numbers)

        if abs(actual - expected) < 1e-9:
            print(f"Test {i}: MUTATION SURVIVED")
            survived += 1
        else:
            print(f"Test {i}: MUTATION DETECTED")
            detected += 1

    print("\nMutation Test Summary")
    print("Total tests:", len(test_cases))
    print("Mutations detected:", detected)
    print("Mutations survived:", survived)


if __name__ == "__main__":
    run_mutation_tests()
