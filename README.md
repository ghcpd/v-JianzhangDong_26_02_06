# Code Style Linting Assessment Project

This project is a small data processing tool that demonstrates proper code style and linting practices. It includes automated testing for code quality.

## Generated Files and Purposes

- `report.json`: Contains a structured report of all identified code style/linting issues, including fixes applied.
- `requirements.txt`: Lists Python dependencies (none required for this project).
- `Dockerfile`: Defines a Docker container for running the application in a Linux environment.
- `setup.sh`: Bash script for setting up the development environment on Linux/macOS.
- `run_test.sh`: Bash script for running linting tests on Linux/macOS.
- `run_test.bat`: Batch script for running linting tests on Windows.
- `auto_test.py`: Python script that automatically detects the environment and runs the appropriate test script.
- `logs/test_run.log`: Log file containing test execution output with timestamps.

## Environment Setup

### Linux/macOS
1. Ensure Python 3.14 or later is installed.
2. Run the setup script:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

### Windows
1. Ensure Python 3.14 or later is installed.
2. Create a virtual environment manually:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

### Docker
1. Build the Docker image:
   ```bash
   docker build -t style-lint-app .
   ```
2. Run the container:
   ```bash
   docker run style-lint-app
   ```

## Running Tests

### Manual Test Execution

#### Linux/macOS
```bash
./run_test.sh
```

#### Windows
```cmd
run_test.bat
```

### Automatic Test Execution
Use `auto_test.py` for environment detection and automatic test execution:
```bash
python auto_test.py
```

This script will:
- Detect the current environment (Windows/Linux/macOS/Docker)
- Run the corresponding test script
- Log all output to `logs/test_run.log`
- Display the final status (TEST PASSED or TEST FAILED)

## Checking Logs
Test results are logged to `logs/test_run.log` with timestamps. Check this file to review detailed test output.

- **TEST PASSED**: Indicates all linting checks passed successfully.
- **TEST FAILED**: Indicates linting issues were found.

## Project Structure
```
.
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── logger.py
│   ├── main.py
│   ├── models.py
│   ├── processor.py
│   └── utils.py
├── scripts/
│   └── run_app.py
├── logs/
│   └── test_run.log
├── pyproject.toml
├── requirements.txt
├── Dockerfile
├── setup.sh
├── run_test.sh
├── run_test.bat
├── auto_test.py
├── report.json
└── README.md
```