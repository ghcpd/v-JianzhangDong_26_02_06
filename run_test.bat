@echo off

REM Test script for Windows
REM Runs linting checks

echo Running linting tests...

call .venv\Scripts\activate.bat

REM Install flake8 if not installed
pip install flake8

REM Run flake8
flake8 app/ scripts/ --max-line-length=88

if %errorlevel% equ 0 (
    echo TEST PASSED
) else (
    echo TEST FAILED
)