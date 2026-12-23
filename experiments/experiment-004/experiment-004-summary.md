# Experiment 004 — AI-Generated Test Case Evaluation

## 1. Research Question

Can an AI assistant independently generate useful test cases that expose defects in a program?

In particular, can AI-generated tests identify a subtle boundary-condition error?

## 2. Program Specification

The function `countPositive()` receives a vector of integers and returns the number of strictly positive integers.

Requirements:

- Numbers greater than zero must be counted.
- Zero must not be counted.
- Negative numbers must not be counted.
- An empty vector must return zero.

## 3. Deliberately Introduced Defect

The original implementation used:

```cpp
if (number >= 0) {
    count++;
}
```

This incorrectly counts zero as a positive number.

The correct condition is:

```cpp
if (number > 0) {
    count++;
}
```

## 4. AI-Generated Test Cases

An AI assistant was asked to design at least 12 test cases, including normal cases, boundary cases, unusual combinations and extreme integer values.

The assistant generated 16 test cases.

The tests covered:

- Empty vectors.
- Single positive, zero and negative values.
- All-positive and all-negative vectors.
- Multiple zeros.
- Mixed positive, negative and zero values.
- Zeros at different positions.
- INT_MIN and INT_MAX.
- Alternating positive and negative values.
- Large positive and negative values.

## 5. Test Results — Original Implementation

The original implementation was compiled and tested against all 16 cases.

Results:

- Total tests: 16
- Passed: 6
- Failed: 10

The failures were caused by the incorrect treatment of zero.

The AI-generated tests successfully exposed the defect.

## 6. Corrected Implementation

The condition was changed from:

```cpp
if (number >= 0)
```

to:

```cpp
if (number > 0)
```

The original buggy source file was preserved, and a separate corrected test program was created.

## 7. Test Results — Corrected Implementation

The same 16 test cases were executed again.

Results:

- Total tests: 16
- Passed: 16
- Failed: 0

All expected results matched the actual results.

## 8. Evaluation of AI Performance

The AI assistant:

1. Generated 16 relevant test cases.
2. Correctly calculated the expected results.
3. Identified the boundary-condition error.
4. Predicted that the original implementation would fail 10 tests.

The predicted results were confirmed by actual execution.

This demonstrates that AI can assist with test design and defect detection.

However, AI-generated predictions must be independently verified by compiling and running the program.

## 9. Limitations

- Only one deliberately introduced defect was tested.
- Only one AI-generated test suite was evaluated.
- Passing 16 tests does not prove correctness for every possible input.
- The experiment does not establish that AI can reliably detect all types of software defects.

## 10. Conclusion

Experiment 004 provides evidence that AI can generate useful test cases and identify a subtle boundary-condition defect.

The combination of AI-generated tests, independent execution and comparison against a written specification provides a practical method for evaluating software reliability.

**Research theme:** AI-assisted software testing and reliability.
