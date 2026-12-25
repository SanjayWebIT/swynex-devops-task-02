# Swynex DevOps Internship – Task 02: Build CI Tests

## Project Overview

This project implements automated linting, testing, and CSV validation checks using Python, Pytest, Ruff, and GitHub Actions.

The goal is to create a basic Continuous Integration (CI) pipeline that checks code quality and validates sample delivery pipeline data.

## Project Objectives

- Create automated CSV validation tests.
- Implement code quality checks using Ruff.
- Run automated tests using Pytest.
- Configure GitHub Actions for continuous integration.
- Preserve original input data separately from working output.
- Record test results and validation evidence.

## Technologies Used

- Python
- Pytest
- Ruff
- Git and GitHub
- GitHub Actions
- CSV

## Project Structure

```text
swynex-devops-task-02/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── original/
│   │   ├── practice-data.csv
│   │   └── data-dictionary.csv
│   │
│   └── working/
│       └── working-output.csv
│
├── scripts/
│   └── validate_csv.py
│
├── tests/
│   ├── test_validate_csv.py
│   └── validation-results.csv
│
├── .gitignore
└── README.md


## Validation Rules

The CSV validator checks:

1. Input file exists.
2. CSV file is not empty.
3. Required column headers are present in the correct order.
4. `run_id` is not empty.
5. `duration_seconds` contains a non-negative integer.

## Automated Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| T01 | Valid CSV with 24 records | PASS |
| T02 | Empty CSV | FAIL validation |
| T03 | Missing CSV file | FAIL validation |
| T04 | Negative duration | FAIL validation |

The test suite verifies both successful and unsuccessful validation scenarios.

## Run the Project Locally

### 1. Install dependencies

powershell
python -m pip install pytest ruff


### 2. Run Ruff lint check

powershell
python -m ruff check scripts/validate_csv.py tests/test_validate_csv.py


### 3. Run automated tests

powershell
python -m pytest tests/ -v


### 4. Validate working CSV

powershell
python scripts/validate_csv.py


## CI Pipeline

GitHub Actions workflow is configured at:

`.github/workflows/ci.yml`

The workflow runs on pushes to `main`, `develop`, and feature branches, and on pull requests targeting `main` or `develop`.

Pipeline stages:

1. Checkout repository.
2. Set up Python.
3. Install dependencies.
4. Run Ruff lint checks.
5. Run Pytest.
6. Validate the working CSV.

## Local Verification Results

- Ruff: All checks passed.
- Pytest: 4 tests passed.
- CSV validation: PASS.
- Records validated: 24.

## Assumptions and Limitations

- The supplied practice dataset is used for learning and testing.
- No production systems or customer data are involved.
- The validator checks required headers, non-empty `run_id`, and non-negative integer duration.
- It does not validate allowed values for `stage`, `status`, or `version`.
- This project demonstrates CI testing and validation only; it does not deploy an application.

## Learning Outcomes

- Understanding automated testing with Pytest.
- Performing Python lint checks using Ruff.
- Configuring a GitHub Actions CI workflow.
- Validating CSV input data.
- Recording expected and observed test results.
- Understanding basic CI quality gates.

---

**Project:** Swynex DevOps Internship – Task 02
**Task:** Build CI Tests
**Environment:** Local practice environment and GitHub Actions
