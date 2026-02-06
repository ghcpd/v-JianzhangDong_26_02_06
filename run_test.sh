#!/usr/bin/env bash
set -euo pipefail
echo "Running flake8 linting on package 'app'"
flake8 app
echo "flake8 completed with exit code $?"
