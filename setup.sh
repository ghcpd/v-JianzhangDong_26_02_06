#!/bin/bash
# Setup script for Linux/macOS environments
# This script installs dependencies and prepares the environment for testing

set -e

echo "=== Setting up environment for code style and linting assessment ==="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version)
echo "Python version: $PYTHON_VERSION"

# Install pip if not available
if ! command -v pip3 &> /dev/null; then
    echo "Installing pip..."
    curl -sS https://bootstrap.pypa.io/get-pip.py | python3
fi

# Upgrade pip
echo "Upgrading pip..."
pip3 install --upgrade pip

# Install dependencies from requirements.txt
if [ -f "requirements.txt" ]; then
    echo "Installing dependencies from requirements.txt..."
    pip3 install -r requirements.txt
else
    echo "Error: requirements.txt not found"
    exit 1
fi

# Create logs directory if it doesn't exist
mkdir -p logs

echo "=== Environment setup complete ==="
echo "You can now run tests using:"
echo "  - ./run_test.sh (Linux/macOS)"
echo "  - python auto_test.py (auto-detects platform)"