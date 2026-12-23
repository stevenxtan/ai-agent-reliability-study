# Experiment 005 — Building a Python Automated Testing and Report Comparison System

## 1. Research Objective

The objective was to develop a small automated testing system in Python that can:

- Execute multiple test cases automatically.
- Detect incorrect program behaviour.
- Handle expected and unexpected exceptions.
- Generate timestamped test reports.
- Compare results from different program versions.
- Validate the consistency of stored test results.

## 2. Software Under Test

A simple calculator containing three functions:

- `add(a, b)`
- `multiply(a, b)`
- `divide(a, b)`

The original correct implementation was saved as `calculator_v1.py`.

The active implementation was deliberately modified to introduce a multiplication defect.

## 3. Test Design

A total of 16 test cases were developed:

- 4 addition tests.
- 5 multiplication tests.
- 6 normal division tests.
- 1 division-by-zero exception test.

The tests included positive, negative and zero values, as well as an unusual multiplication input.

## 4. Deliberately Introduced Defect

The multiplication function was modified:

```python
def multiply(a, b):
    if a == 1000:
        return a + b
    return a * b
```

This defect caused the function to return an incorrect result whenever the first argument was 1000.

The test `multiply(1000, 5)` detected the defect.

Expected result: 5000  
Actual result: 1005

## 5. Experimental Results

| Program condition | Passed | Failed | Pass rate |
|---|---:|---:|---:|
| Correct baseline | 16 | 0 | 100% |
| Defective version | 15 | 1 | 93.75% |
| Restored baseline | 16 | 0 | 100% |

The test suite successfully detected the deliberately introduced defect.

## 6. Automated Reporting

The test runner was extended to:

- Record individual test outcomes.
- Calculate total, passed and failed tests.
- Record timestamps.
- Identify the program version.
- Save reports in a dedicated `reports/` directory.

Each execution generated a separate timestamped report.

## 7. Report Comparison Tool

A separate Python program, `compare_reports.py`, was developed.

It can:

- Discover saved reports.
- Allow the user to select two reports.
- Extract test results using regular expressions.
- Display program version information.
- Calculate and compare pass rates.
- Handle older reports without version information.
- Reject invalid user input.
- Check the consistency of report totals.

## 8. Data Integrity Experiment

A saved report was deliberately modified to contain inconsistent results:

- Total tests: 16
- Passed: 16
- Failed: 2

The comparison program rejected the report with a `ValueError`.

This demonstrated that the reporting system can detect inconsistent stored data.

The original report was subsequently restored and verified.

## 9. Conclusions

This experiment demonstrated that a relatively small Python program can provide a useful foundation for automated software testing and evaluation.

The experiment established several important principles:

1. Successful compilation or execution does not guarantee correctness.
2. Carefully selected test cases can expose defects missed by ordinary tests.
3. Automated test results can be stored and compared systematically.
4. Historical test reports require backward-compatible handling.
5. Test data itself must be checked for integrity.

## 10. Limitations and Future Work

This is an educational prototype, not a production-grade testing framework.

Future improvements could include:

- Using the professional `pytest` testing framework.
- More comprehensive test coverage.
- Floating-point tolerance checks.
- Structured JSON reports.
- Comparisons across different AI-generated program versions.
- Repeated testing of AI-generated solutions to measure reliability.

## 11. Files

- `calculator.py` — active calculator implementation.
- `calculator_v1.py` — original baseline implementation.
- `test_runner.py` — automated test runner.
- `compare_reports.py` — report selection and comparison tool.
- `reports/` — timestamped test reports.
- `.gitignore` — excludes generated Python cache files.
