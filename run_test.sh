#!/bin/bash
# Test execution script for Linux/macOS
# This script runs code style and linting checks

set -e

echo "=== Running code style and linting tests ==="
echo "Timestamp: $(date)"

# Create logs directory
mkdir -p logs

# Run flake8 for style checking
echo "Running flake8..."
flake8 app/ --max-line-length=88 --extend-ignore=E203,W503 || {
    echo "FAIL: flake8 found style issues"
    echo "TEST FAILED" > logs/test_run.log
    exit 1
}

echo "Running mypy for type checking..."
mypy app/ || {
    echo "FAIL: mypy found type issues"
    echo "TEST FAILED" > logs/test_run.log
    exit 1
}

echo "Running black for code formatting check..."
black --check app/ || {
    echo "FAIL: black found formatting issues"
    echo "TEST FAILED" > logs/test_run.log
    exit 1
}

echo "Running isort for import sorting check..."
isort --check-only app/ || {
    echo "FAIL: isort found import ordering issues"
    echo "TEST FAILED" > logs/test_run.log
    exit 1
}

echo "Running pytest for unit tests..."
pytest app/ -v
PYTEST_EXIT_CODE=$?
# Exit code 5 means no tests were collected, which is not a failure
if [ $PYTEST_EXIT_CODE -ne 0 ] && [ $PYTEST_EXIT_CODE -ne 5 ]; then
    echo "FAIL: pytest found test failures"
    echo "TEST FAILED" > logs/test_run.log
    exit 1
fi

echo "=== All tests passed successfully ==="
echo "TEST PASSED" > logs/test_run.log

echo "Test results logged to: logs/test_run.log"