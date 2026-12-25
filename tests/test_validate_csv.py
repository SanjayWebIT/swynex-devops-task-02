
import csv

from scripts.validate_csv import validate_csv

REQUIRED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def create_csv(file_path, rows):
    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def valid_row():
    return {
        "run_id": "RUN001",
        "stage": "build",
        "status": "success",
        "duration_seconds": "30",
        "version": "1.0",
    }


def test_valid_csv(tmp_path, capsys):
    file_path = tmp_path / "valid.csv"
    rows = [valid_row() for _ in range(24)]
    create_csv(file_path, rows)

    assert validate_csv(file_path) is True

    output = capsys.readouterr().out
    assert "Records validated: 24" in output


def test_empty_csv(tmp_path, capsys):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("", encoding="utf-8")

    assert validate_csv(file_path) is False

    output = capsys.readouterr().out
    assert "CSV file is empty" in output


def test_missing_file(tmp_path, capsys):
    file_path = tmp_path / "missing.csv"

    assert validate_csv(file_path) is False

    output = capsys.readouterr().out
    assert "File not found" in output


def test_negative_duration(tmp_path, capsys):
    file_path = tmp_path / "invalid.csv"
    row = valid_row()
    row["duration_seconds"] = "-10"
    create_csv(file_path, [row])

    assert validate_csv(file_path) is False

    output = capsys.readouterr().out
    assert "duration_seconds cannot be negative" in output
