#!/bin/bash

# Test script for Linux/macOS
set -e

echo "==============================================="
echo "Running Code Style and Linting Tests"
echo "==============================================="

test_passed=true

# Run pylint
echo ""
echo "Running pylint..."
if pylint app/ scripts/ --fail-under=9.0 --disable=missing-module-docstring,missing-class-docstring,missing-function-docstring 2>&1; then
    echo "✓ pylint PASSED"
else
    echo "✗ pylint FAILED"
    test_passed=false
fi

# Run flake8
echo ""
echo "Running flake8..."
if flake8 app/ scripts/ --max-line-length=100 --ignore=E501,W503 2>&1; then
    echo "✓ flake8 PASSED"
else
    echo "✗ flake8 FAILED"
    test_passed=false
fi

# Check with black
echo ""
echo "Checking code formatting with black..."
if black --check app/ scripts/ 2>&1; then
    echo "✓ black PASSED"
else
    echo "✗ black FAILED"
    test_passed=false
fi

# Run basic import test
echo ""
echo "Running import tests..."
if python3 -c "from app.config import load_config; from app.logger import get_logger; from app.models import Record; from app.processor import process_records; from app.utils import normalize; print('All imports successful')" 2>&1; then
    echo "✓ Import tests PASSED"
else
    echo "✗ Import tests FAILED"
    test_passed=false
fi

# Run the main application
echo ""
echo "Running main application..."
if python3 scripts/run_app.py 2>&1; then
    echo "✓ Application execution PASSED"
else
    echo "✗ Application execution FAILED"
    test_passed=false
fi

echo ""
echo "==============================================="
if [ "$test_passed" = true ]; then
    echo "TEST PASSED"
    exit 0
else
    echo "TEST FAILED"
    exit 1
fi
