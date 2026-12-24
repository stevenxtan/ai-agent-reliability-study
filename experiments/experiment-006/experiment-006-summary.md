# Experiment 006 — Evaluating AI-Generated Tests with Python and pytest

## 1. Research question

Can AI-generated test cases detect a deliberately introduced defect in a Python multiplication function?

## 2. Objective

Evaluate the effectiveness and limitations of AI-generated test cases using pytest.

## 3. Test environment

- Language: Python 3.13.7
- Testing framework: pytest 9.2.0
- Operating system: macOS
- Test framework: pytest parameterized tests

## 4. Program specification

The calculator provides four operations:

- Addition
- Subtraction
- Multiplication
- Division

The multiplication function must return the mathematical product of its two arguments.

## 5. Deliberately introduced defect

The multiplication function was modified:

```python
def multiply(a, b):
    if a == 1000:
        return a + b
    return a * b
```

This introduced a hidden defect: when the first argument equals 1000, the function adds the arguments instead of multiplying them.

## 6. Initial test results

The original test suite contained 10 tests.

All 10 passed despite the deliberately introduced defect.

This demonstrated that the original test suite did not adequately cover the defect condition.

## 7. AI-generated test cases

A separate AI conversation generated 24 multiplication test cases covering:

- Positive numbers
- Negative numbers
- Zero
- Large integers
- Small decimal values
- Unusual combinations

The 24 cases were added to the pytest test suite.

All 24 AI-generated cases passed, even though the defect remained.

The AI-generated test set did not include a case where the first argument was exactly 1000.

## 8. Targeted test

A targeted test was added:

```python
(1000, 5, 5000)
```

The test failed as expected.

- Expected result: 5000
- Actual result: 1005

The complete test run reported:

- 33 passed
- 1 failed

This exposed the hidden defect.

## 9. Corrected implementation

The multiplication function was restored:

```python
def multiply(a, b):
    return a * b
```

The complete test suite was executed again.

Final result:

**34 passed in 0.03s**

## 10. Findings

1. A test suite can pass while the program contains a defect.
2. A large number of AI-generated test cases does not guarantee effective defect detection.
3. AI-generated tests can provide useful breadth but may miss specific conditions.
4. Carefully designed tests targeting suspected failure conditions can be more valuable than simply increasing the number of tests.
5. Automated testing with pytest makes it easier to detect and reproduce failures.

## 11. Limitations

This experiment tested one deliberately introduced defect in a simple calculator.

The results do not establish that AI-generated tests are generally ineffective. More experiments with different programs, defects and AI models would be needed.

## 12. Conclusion

AI-generated test cases were useful for expanding test coverage, but they failed to detect the specific hidden defect.

A manually designed targeted test exposed the problem.

The experiment demonstrates why AI-generated tests should be independently reviewed and verified rather than accepted as complete.
