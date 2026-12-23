from pathlib import Path
import re


def read_summary(filename):

    content = filename.read_text(encoding="utf-8")

    summary = {}

    version_match = re.search(
        r"^Program version:\s*(.+)$",
        content,
        re.MULTILINE
    )

    if version_match:
        summary["Program version"] = version_match.group(1)
    else:
        summary["Program version"] = "Unknown (older report)"

    for label in ("Total tests", "Passed", "Failed"):

        pattern = rf"^{re.escape(label)}:\s*(\d+)\s*$"

        match = re.search(pattern, content, re.MULTILINE)

        if not match:
            raise ValueError(f"Could not find '{label}' in {filename}")

        summary[label] = int(match.group(1))

    if summary["Total tests"] != summary["Passed"] + summary["Failed"]:
        raise ValueError(f"Inconsistent test results in {filename}")

    if summary["Total tests"] == 0:
        raise ValueError(f"No tests recorded in {filename}")

    return summary

def select_report(prompt, report_count):

    while True:

        try:
            choice = int(input(prompt))

            if 1 <= choice <= report_count:
                return choice - 1

            print(f"Please enter a number between 1 and {report_count}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Find all saved test reports.

reports = sorted(Path("reports").glob("test_report_*.txt"))

if len(reports) < 2:
    raise SystemExit("At least two test reports are needed.")

# Display all available reports.

print("AVAILABLE TEST REPORTS")
print("=" * 45)

for index, report in enumerate(reports, start=1):
    print(f"{index}. {report.name}")

print()

# Ask the user to select two reports.
earlier_index = select_report(
    "Select earlier report number: ", len(reports)
)

latest_index = select_report(
    "Select later report number: ", len(reports)
)

earlier_report = reports[earlier_index]
latest_report = reports[latest_index]

earlier = read_summary(earlier_report)
latest = read_summary(latest_report)

print("TEST REPORT COMPARISON")
print("=" * 45)

print(f"\nEarlier: {earlier_report.name}")
print(f"Version: {earlier['Program version']}")
print(f"Total:   {earlier['Total tests']}")
print(f"Passed:  {earlier['Passed']}")
print(f"Failed:  {earlier['Failed']}")

print(f"\nLatest:  {latest_report.name}")
print(f"Version: {latest['Program version']}")
print(f"Total:   {latest['Total tests']}")
print(f"Passed:  {latest['Passed']}")
print(f"Failed:  {latest['Failed']}")

if earlier["Total tests"] != latest["Total tests"]:
    print("\nWarning: The two reports have different test totals.")

else:
    print("\nPASS RATE COMPARISON")

    earlier_rate = earlier["Passed"] / earlier["Total tests"] * 100
    latest_rate = latest["Passed"] / latest["Total tests"] * 100

    print(f"Earlier: {earlier_rate:.2f}%")
    print(f"Latest:  {latest_rate:.2f}%")
    print(f"Change:  {latest_rate - earlier_rate:+.2f} percentage points")
