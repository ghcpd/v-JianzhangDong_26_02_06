@echo off
REM Test script for Windows

echo.
echo ===============================================
echo Running Code Style and Linting Tests
echo ===============================================
echo.

setlocal enabledelayedexpansion
set test_passed=true

REM Run pylint
echo Running pylint...
pylint app/ scripts/ --fail-under=9.0 --disable=missing-module-docstring,missing-class-docstring,missing-function-docstring >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ^✓ pylint PASSED
) else (
    echo ^✗ pylint FAILED
    set test_passed=false
)

REM Run flake8
echo.
echo Running flake8...
flake8 app/ scripts/ --max-line-length=100 --ignore=E501,W503 >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ^✓ flake8 PASSED
) else (
    echo ^✗ flake8 FAILED
    set test_passed=false
)

REM Check with black
echo.
echo Checking code formatting with black...
black --check app/ scripts/ >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ^✓ black PASSED
) else (
    echo ^✗ black FAILED
    set test_passed=false
)

REM Run import test
echo.
echo Running import tests...
python -c "from app.config import load_config; from app.logger import get_logger; from app.models import Record; from app.processor import process_records; from app.utils import normalize; print('All imports successful')" >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ^✓ Import tests PASSED
) else (
    echo ^✗ Import tests FAILED
    set test_passed=false
)

REM Run main application
echo.
echo Running main application...
python scripts/run_app.py >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ^✓ Application execution PASSED
) else (
    echo ^✗ Application execution FAILED
    set test_passed=false
)

echo.
echo ===============================================
if "%test_passed%"=="true" (
    echo TEST PASSED
    exit /b 0
) else (
    echo TEST FAILED
    exit /b 1
)
