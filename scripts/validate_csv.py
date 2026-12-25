
import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

def validate_csv(file_path):
    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        print(f"FAIL: File not found: {path}")
        return False

    # Check whether the file is empty
    if path.stat().st_size == 0:
        print("FAIL: CSV file is empty.")
        return False

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            # Validate column headers
            if reader.fieldnames != REQUIRED_COLUMNS:
                print("FAIL: CSV headers are missing or incorrect.")
                print(f"Expected: {REQUIRED_COLUMNS}")
                print(f"Observed: {reader.fieldnames}")
                return False

            errors = []

            for row_number, row in enumerate(reader, start=2):
                # Check run_id
                if not row["run_id"] or not row["run_id"].strip():
                    errors.append(f"Row {row_number}: run_id is empty.")

                # Check duration_seconds
                try:
                    duration = int(row["duration_seconds"])
                    if duration < 0:
                        errors.append(
                            f"Row {row_number}: duration_seconds cannot be negative."
                        )
                except (ValueError, TypeError):
                    errors.append(
                        f"Row {row_number}: duration_seconds must be an integer."
                    )

            if errors:
                print("FAIL: CSV validation errors found.")
                for error in errors:
                    print(f"- {error}")
                return False

            print("PASS: CSV validation successful.")
            print(f"Records validated: {reader.line_num - 1}")
            return True

    except (OSError, UnicodeError, csv.Error) as error:
        print(f"FAIL: Unable to read CSV: {error}")
        return False


if __name__ == "__main__":
    input_file = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "data/working/working-output.csv"
    )

    success = validate_csv(input_file)
    sys.exit(0 if success else 1)
