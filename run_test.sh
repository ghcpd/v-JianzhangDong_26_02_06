#!/bin/bash

# Test script for Linux/macOS
# Runs linting checks

echo "Running linting tests..."

source .venv/bin/activate

# Install flake8 if not installed
pip install flake8

# Run flake8
flake8 app/ scripts/ --max-line-length=88

if [ $? -eq 0 ]; then
    echo "TEST PASSED"
else
    echo "TEST FAILED"
fi