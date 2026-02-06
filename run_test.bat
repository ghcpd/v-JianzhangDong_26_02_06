@echo off
echo Running flake8 linting on package "app"
python -m flake8 app
if %ERRORLEVEL% neq 0 (
  echo flake8 failed with exit code %ERRORLEVEL%
  exit /b %ERRORLEVEL%
)
echo flake8 completed successfully
