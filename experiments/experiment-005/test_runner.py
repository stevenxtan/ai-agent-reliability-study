from calculator import add, multiply, divide
PROGRAM_VERSION = "Version A - Baseline"
from datetime import datetime

# Store all output for the report
report_lines = []


def log(message):
    print(message)
    report_lines.append(message)


def run_test(name, function, a, b, expected=None, expected_exception=None):

    try:
        actual = function(a, b)

        if expected_exception is not None:
            log(f"{name}: FAIL")
            log(f"  Expected exception: {expected_exception.__name__}")
            log("  No exception was raised")
            return False

        if actual == expected:
            log(f"{name}: PASS")
            return True
        else:
            log(f"{name}: FAIL")
            log(f"  Expected: {expected}")
            log(f"  Actual:   {actual}")
            return False

    except Exception as error:

        if expected_exception is not None and isinstance(error, expected_exception):
            log(f"{name}: PASS (expected exception)")
            return True

        log(f"{name}: FAIL")
        log(f"  Unexpected exception: {type(error).__name__}")
        log(f"  Message: {error}")
        return False


# Test cases
test_cases = [
    # Addition
    ("Addition 1", add, 2, 3, 5),
    ("Addition 2", add, -2, 3, 1),
    ("Addition 3", add, 0, 0, 0),
    ("Addition 4", add, -5, -5, -10),

    # Multiplication
    ("Multiplication 1", multiply, 2, 3, 6),
    ("Multiplication 2", multiply, -2, 3, -6),
    ("Multiplication 3", multiply, 0, 100, 0),
    ("Multiplication 4", multiply, -5, -5, 25),
    ("Multiplication 5", multiply, 1000, 5, 5000),

    # Division
    ("Division 1", divide, 10, 2, 5.0),
    ("Division 2", divide, 9, 3, 3.0),
    ("Division 3", divide, -10, 2, -5.0),
    ("Division 4", divide, -10, -2, 5.0),
    ("Division 5", divide, 0, 5, 0.0),
    ("Division 6", divide, 1, 2, 0.5),

    # Expected exception
    ("Division by zero", divide, 10, 0, None, ZeroDivisionError),
]


# Execute tests
results = []

for test in test_cases:
    results.append(run_test(*test))


# Calculate summary
passed = sum(results)
failed = len(results) - passed

log("\n===== TEST SUMMARY =====")
log(f"Total tests: {len(results)}")
log(f"Passed: {passed}")
log(f"Failed: {failed}")


# Generate report
import os

timestamp = datetime.now().astimezone()

report_time = timestamp.strftime("%Y%m%d_%H%M%S")

display_time = timestamp.strftime("%Y-%m-%d %H:%M:%S %Z")

report = [
    "EXPERIMENT 005 - AUTOMATED TEST REPORT",
    f"Program version: {PROGRAM_VERSION}",
    f"Date and time: {display_time}",
    "",
    *report_lines
]
# Create reports folder if it does not exist
os.makedirs("reports", exist_ok=True)

# Generate a unique filename
filename = f"reports/test_report_{report_time}.txt"

# Save report
with open(filename, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

print(f"\nReport saved to {filename}")

