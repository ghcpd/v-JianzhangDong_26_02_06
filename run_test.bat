@echo off
:: Test execution script for Windows
:: This script runs code style and linting checks

setlocal enabledelayedexpansion

echo === Running code style and linting tests ===
echo Timestamp: %date% %time%

:: Create logs directory
if not exist logs mkdir logs

:: Run flake8 for style checking
echo Running flake8...
python -m flake8 app/ --max-line-length=88 --extend-ignore=E203,W503
if !errorlevel! neq 0 (
    echo FAIL: flake8 found style issues
    echo TEST FAILED > logs\test_run.log
    exit /b 1
)

:: Run mypy for type checking
echo Running mypy...
python -m mypy app/
if !errorlevel! neq 0 (
    echo FAIL: mypy found type issues
    echo TEST FAILED > logs\test_run.log
    exit /b 1
)

:: Run black for code formatting check
echo Running black...
python -m black --check app/
if !errorlevel! neq 0 (
    echo FAIL: black found formatting issues
    echo TEST FAILED > logs\test_run.log
    exit /b 1
)

:: Run isort for import sorting check
echo Running isort...
python -m isort --check-only app/
if !errorlevel! neq 0 (
    echo FAIL: isort found import ordering issues
    echo TEST FAILED > logs\test_run.log
    exit /b 1
)

:: Run pytest for unit tests
echo Running pytest...
python -m pytest app/ -v
:: Exit code 5 means no tests were collected, which is not a failure
if !errorlevel! neq 0 if !errorlevel! neq 5 (
    echo FAIL: pytest found test failures
    echo TEST FAILED > logs\test_run.log
    exit /b 1
)

echo === All tests passed successfully ===
echo TEST PASSED > logs\test_run.log

echo Test results logged to: logs\test_run.log