# Project Linting & Test Helpers

This repository contains code fixes, lint-reporting, and test automation for verifying code style.

Files added or updated:

- `report.json`: structured listing of discovered style/lint issues and fixes.
- `requirements.txt`: runtime dependencies for linting (`flake8`).
- `Dockerfile`: container to run the test runner.
- `setup.sh`: create virtualenv and install dependencies (Linux/macOS).
- `run_test.sh`: run lint checks on Linux/macOS.
- `run_test.bat`: run lint checks on Windows.
- `auto_test.py`: auto-detect environment, run tests, and write `logs/test_run.log` with results.
- `logs/`: directory where `test_run.log` is stored.

How to set up environment

Linux / macOS

1. Create a virtual environment and install requirements:

```bash
chmod +x setup.sh
./setup.sh
```

2. Run tests:

```bash
chmod +x run_test.sh
./run_test.sh
```

Windows

1. Install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
```

2. Run tests:

```powershell
run_test.bat
```

Using `auto_test.py`

Run `auto_test.py` to automatically detect the environment and execute the corresponding test runner. Logs are appended to `logs/test_run.log` and include timestamps and a final status line `TEST PASSED` or `TEST FAILED`.

```bash
python auto_test.py
```

Inspecting logs

Open `logs/test_run.log` to see full output and the final status line.
