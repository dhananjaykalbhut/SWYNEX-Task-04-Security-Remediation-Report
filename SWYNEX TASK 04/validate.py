import csv
import os
import tempfile

INPUT_FILE = "Input/practice-data.csv"

FIELDS = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]

VALID_SEVERITIES = {"low", "medium", "high"}
VALID_DECISIONS = {"allow", "deny", "review"}


def validate_file(path):
    if not os.path.exists(path):
        return False, "Input file missing"

    try:
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDS:
                return False, "Invalid CSV columns"

            rows = list(reader)

            if not rows:
                return False, "Empty input"

            for row in rows:
                if any(not row[field].strip() for field in FIELDS):
                    return False, "Missing field value"

                if row["severity"] not in VALID_SEVERITIES:
                    return False, "Invalid severity"

                if row["decision"] not in VALID_DECISIONS:
                    return False, "Invalid decision"

            return True, f"Valid records: {len(rows)}"

    except Exception as error:
        return False, str(error)


results = []

# T01: Normal Input
passed, observed = validate_file(INPUT_FILE)

results.append([
    "T01",
    "Normal input",
    "24 valid records",
    observed,
    "PASS" if passed else "FAIL",
    "Evidence/T01-normal.png"
])

# T02: Empty Input
with tempfile.NamedTemporaryFile(
    mode="w", suffix=".csv", delete=False,
    newline="", encoding="utf-8"
) as temp:
    temp.write(",".join(FIELDS) + "\n")
    empty_file = temp.name

passed, observed = validate_file(empty_file)
os.remove(empty_file)

results.append([
    "T02",
    "Empty input",
    "Reject empty input",
    observed,
    "PASS" if not passed else "FAIL",
    "Evidence/T02-empty.png"
])

# T03: Constraint Violation
with tempfile.NamedTemporaryFile(
    mode="w", suffix=".csv", delete=False,
    newline="", encoding="utf-8"
) as temp:

    writer = csv.DictWriter(temp, fieldnames=FIELDS)
    writer.writeheader()

    writer.writerow({
        "event_id": "TEST-001",
        "asset": "LAB-01",
        "service": "Testing",
        "severity": "critical",
        "event_type": "login",
        "decision": "allow"
    })

    invalid_file = temp.name

passed, observed = validate_file(invalid_file)
os.remove(invalid_file)

results.append([
    "T03",
    "Invalid severity",
    "Reject invalid severity",
    observed,
    "PASS" if not passed else "FAIL",
    "Evidence/T03-constraint.png"
])

os.makedirs("Output", exist_ok=True)

with open(
    "Output/validation-results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ])

    writer.writerows(results)

print("\nVALIDATION COMPLETED")

for result in results:
    print(result[0], result[4], "-", result[3])