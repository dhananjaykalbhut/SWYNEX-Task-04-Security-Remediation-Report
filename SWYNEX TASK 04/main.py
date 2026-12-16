import csv
import os
from collections import Counter

INPUT_FILE = "Input/practice-data.csv"
OUTPUT_DIR = "Output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

required_fields = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]

with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    if reader.fieldnames != required_fields:
        raise ValueError("Invalid CSV columns")

    records = list(reader)

if not records:
    raise ValueError("Input file is empty")

severity_count = Counter(
    row["severity"] for row in records
)

event_count = Counter(
    row["event_type"] for row in records
)

asset_count = Counter(
    row["asset"] for row in records
)

high_events = [
    row for row in records
    if row["severity"] == "high"
]

output_file = os.path.join(
    OUTPUT_DIR, "high_priority_events.csv"
)

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=required_fields
    )

    writer.writeheader()
    writer.writerows(high_events)

report = os.path.join(
    OUTPUT_DIR, "analysis_summary.txt"
)

with open(report, "w") as file:

    file.write("SECURITY EVENT ANALYSIS\n")
    file.write("=======================\n\n")

    file.write(f"Total Events: {len(records)}\n\n")

    file.write("SEVERITY SUMMARY\n")

    for key, value in severity_count.items():
        file.write(f"{key}: {value}\n")

    file.write("\nEVENT TYPE SUMMARY\n")

    for key, value in event_count.items():
        file.write(f"{key}: {value}\n")

    file.write("\nASSET SUMMARY\n")

    for key, value in asset_count.items():
        file.write(f"{key}: {value}\n")

    file.write(
        f"\nHigh Priority Events: {len(high_events)}\n"
    )

print("SECURITY ANALYSIS COMPLETED")
print("Total Events:", len(records))
print("High Severity Events:", len(high_events))
print("Output files generated successfully.")