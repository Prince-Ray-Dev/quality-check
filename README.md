# Repository Quality Check

![CI](https://github.com/Prince-Ray-Dev/quality-check/actions/workflows/quality-check.yml/badge.svg)

A simple calculator project with an automated GitHub Actions workflow that checks the code on every push and pull request.

## How the workflow works

**Triggers:** the workflow runs when code is pushed to `main` or when a pull request targets `main`.

**Jobs (run in order):**

1. **validate** runs `validate.py`, which checks that `README.md`, `calculator.py` and `requirements.txt` exist and that the README is not empty.
2. **lint** installs dependencies and runs flake8 to check code style.
3. **test** installs dependencies and runs pytest on `test_calculator.py`.

If any job fails, the later jobs are skipped and the run shows a red ✗. If all pass, it shows a green tick and the badge above turns green.

## Files

- `calculator.py`: add, subtract, multiply and divide functions
- `test_calculator.py`: five tests for the calculator
- `validate.py`: repository validation script
- `requirements.txt`: pytest and flake8
- `.github/workflows/quality-check.yml`: the workflow

## Run locally

    pip install -r requirements.txt
    python validate.py
    flake8 . --max-line-length=100
    pytest -v
