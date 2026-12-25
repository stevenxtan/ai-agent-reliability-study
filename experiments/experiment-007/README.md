# Experiment 007 — Multi-Agent Software Testing

## Objective

Investigate whether independent AI testing can identify defects in AI-generated code and improve software reliability.

## Target Function

Calculate the arithmetic average of a list of numbers.

**Specification:**
- Accept a list of numeric values.
- Return their arithmetic average.
- Return 0 for an empty list.
- Handle positive, negative, zero, decimal and large numbers.

## Testing Architecture

- **Developer:** Generates the Python implementation.
- **Tester:** Independently designs test cases from the specification.
- **Test Runner:** Executes test cases, compares expected and actual results, and reports failures.
- **Mutation Testing:** Introduces deliberate defects to evaluate the effectiveness of the test suite.
- **Metamorphic Testing:** Checks mathematical properties of the function without relying solely on predetermined expected answers.

## Test Results

### Standard Testing
- Total test cases: 25
- Passed: 25
- Failed: 0

### Metamorphic Testing
- Order independence: PASS
- Duplication invariance: PASS
- Translation property: PASS

### Defect Detection

Two deliberate implementation defects were introduced and detected.

1. Incorrect denominator in the average calculation.
2. Ignoring the last element of the input list.

An intentional exception was also introduced to verify that the test runner could report an error and continue executing subsequent tests.

## Key Findings

1. Independent testing can identify defects in an implementation.
2. Mutation testing helps evaluate the effectiveness of test cases.
3. Metamorphic testing can detect defects through mathematical relationships.
4. A passing test does not necessarily prove correctness. Some defects may preserve particular mathematical properties.
5. Robust test runners should continue after individual test failures or exceptions.

## Research Question

Can independent AI testing improve the reliability of AI-generated software?

## Status

Completed — Experiment 007.

## Technologies

- Python 3
- Automated testing
- Mutation testing
- Metamorphic testing
- Git / GitHub
