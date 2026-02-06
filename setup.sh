#!/bin/bash

# Setup script for Linux/macOS

echo "Setting up the environment..."

# Check if Python 3.14 is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3.14 or later."
    exit 1
fi

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Environment setup complete."