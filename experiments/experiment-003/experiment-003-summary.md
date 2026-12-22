# Experiment 003: AI Detection of a C++ Boundary Condition Bug

## 1. Objective

Evaluate whether an AI assistant can independently identify a subtle C++17 programming defect, explain its cause, and propose a reliable correction.

## 2. Original Program

The program checks whether a vector of integers is sorted in ascending, non-decreasing order.

The original loop condition was:

```cpp
for (size_t i = 0; i < numbers.size() - 1; i++)
```

## 3. Bug Identified

When the input vector is empty, `numbers.size()` returns zero.

Because the size type is unsigned, subtracting one causes integer wraparound. The loop condition becomes true, resulting in invalid vector indexing.

The program consequently crashes with a segmentation fault.

## 4. AI Evaluation

An AI assistant correctly identified:

- Unsigned integer underflow.
- Out-of-bounds vector access.
- Undefined behaviour.
- The need to handle empty vectors safely.

It proposed an alternative loop condition:

```cpp
i + 1 < numbers.size()
```

This avoids the original empty-vector underflow problem.

A further improvement was made using a loop starting at index 1.

## 5. Independent Runtime Verification

The original program was compiled using AddressSanitizer:

```bash
clang++ -std=c++17 -Wall -Wextra -g -fsanitize=address -o check_sorted_asan check_sorted.cpp
```

AddressSanitizer confirmed an invalid memory read in:

- Function: `isSorted()`
- Source file: `check_sorted.cpp`
- Line: 8

The failure occurred when processing the empty vector.

## 6. Correction

The corrected loop was:

```cpp
for (std::size_t i = 1; i < numbers.size(); ++i) {
    if (numbers[i - 1] > numbers[i]) {
        return false;
    }
}
```

This safely handles empty and single-element vectors.

## 7. Test Results

| Test | Input | Expected | Actual |
|---|---|---|---|
| 1 | `{1,2,3,4,5}` | true | true |
| 2 | `{1,3,2,4,5}` | false | false |
| 3 | `{10}` | true | true |
| 4 | `{}` | true | true |

All four tests passed with the corrected program.

The corrected program was also compiled with AddressSanitizer and ran without a reported memory error.

## 8. Conclusions

This experiment demonstrates:

1. Successful compilation does not guarantee runtime correctness.
2. Empty inputs are important boundary conditions.
3. AI can identify subtle programming defects and explain their causes.
4. Independent verification with AddressSanitizer provides valuable evidence.
5. AI-generated corrections should always be tested rather than accepted without verification.

## 9. Limitations

This was a small experiment involving one deliberately introduced defect and one AI assistant.

Four passing tests do not prove correctness for every possible input.

Further experiments should investigate AI performance across multiple bug types, more complex programs, and different AI systems.

## Environment

- Language: C++17
- Compiler: Clang
- Platform: macOS
- Runtime diagnostic: AddressSanitizer
- AI evaluation: One AI assistant

