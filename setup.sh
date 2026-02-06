#!/bin/bash

# Setup script for Linux/macOS
set -e

echo "==============================================="
echo "Setting up Python environment..."
echo "==============================================="

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo "==============================================="
echo "Environment setup complete!"
echo "Run 'source venv/bin/activate' to activate the environment"
echo "==============================================="
