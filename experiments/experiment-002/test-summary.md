# Experiment 002: C++ Average Calculation

## Objective
Identify bugs in a C++17 average calculation program and verify the corrections.

## Bugs Identified
1. Out-of-bounds vector access caused by an incorrect loop condition (`i <= numbers.size()`).
2. Integer division resulted in loss of decimal precision.
3. Empty vector was not handled, creating a division-by-zero problem.
4. Integer sum could overflow when processing large numbers.

## Corrections
1. Used a range-based for loop to avoid index errors.
2. Used floating-point division to preserve decimal precision.
3. Added empty vector validation using `numbers.empty()`.
4. Used `long double` as the accumulator to reduce overflow risk.

## Test Cases and Results

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| Normal | `{10,20,30,40}` | 25 | 25 |
| Single element | `{100}` | 100 | 100 |
| Empty vector | `{}` | Exception | Exception caught |
| Fractional average | `{10,20,22}` | 17.3333 | 17.3333 |
| Negative numbers | `{-10,-20,-30}` | -20 | -20 |
| Mixed numbers | `{-10,20,30}` | 13.3333 | 13.3333 |
| Large numbers | `{2000000000,2000000000,2000000000}` | 2000000000 | 2e+09 |

## Test Summary
- Total test cases: 7
- Passed: 7
- Failed: 0

## Environment
- Programming language: C++17
- Compiler: Clang
- Compiler flags: `-Wall -Wextra`
- Platform: macOS

## Conclusion
All seven test cases passed.

The experiment demonstrates that successful compilation does not guarantee program correctness. Boundary conditions, data types, integer arithmetic and input validation must all be considered.

Note: Passing these seven tests does not prove correctness for every possible input.

