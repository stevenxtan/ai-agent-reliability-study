from developer import calculate_average


def test_order_independence():

    original = [1, 2, 9]
    reordered = [9, 2, 1]

    result1 = calculate_average(original)
    result2 = calculate_average(reordered)

    assert abs(result1 - result2) < 1e-9

    print("Order independence: PASS")


def test_duplication_invariance():

    original = [2, 4, 6]
    duplicated = [2, 4, 6, 2, 4, 6]

    result1 = calculate_average(original)
    result2 = calculate_average(duplicated)

    assert abs(result1 - result2) < 1e-9

    print("Duplication invariance: PASS")


def test_translation_property():

    original = [2, 4, 6]
    shifted = [12, 14, 16]

    result1 = calculate_average(original)
    result2 = calculate_average(shifted)

    assert abs((result2 - result1) - 10) < 1e-9

    print("Translation property: PASS")



if __name__ == "__main__":

    tests = [
        test_order_independence,
        test_duplication_invariance,
        test_translation_property
    ]

    for test in tests:
        try:
            test()
        except AssertionError:
            print(test.__name__ + ": FAIL")
        except Exception as error:
            print(test.__name__ + ": ERROR:", error)
