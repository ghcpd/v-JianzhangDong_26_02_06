#!/usr/bin/env python3
"""
Automatic test execution script.
Detects the current environment and runs the corresponding test script.
Logs all output to logs/test_run.log with timestamp and final status.
"""

import os
import platform
import subprocess
import sys
from datetime import datetime


def detect_environment():
    """Detect the current environment: Windows, Linux, macOS, or Docker."""
    system = platform.system()
    if system == "Windows":
        return "windows"
    elif system == "Linux":
        # Check if running in Docker
        try:
            with open("/.dockerenv", "r"):
                return "docker"
        except FileNotFoundError:
            return "linux"
    elif system == "Darwin":
        return "macos"
    else:
        return "unknown"


def run_test_script(env):
    """Run the appropriate test script based on environment."""
    if env == "windows":
        script = "run_test.bat"
    elif env in ["linux", "macos", "docker"]:
        script = "./run_test.sh"
    else:
        raise ValueError(f"Unsupported environment: {env}")

    # Run the script and capture output
    result = subprocess.run(script, shell=True, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def main():
    env = detect_environment()
    print(f"Detected environment: {env}")

    log_file = "logs/test_run.log"
    timestamp = datetime.now().isoformat()

    with open(log_file, "a") as log:
        log.write(f"\n[{timestamp}] Starting test run for environment: {env}\n")

        try:
            exit_code, stdout, stderr = run_test_script(env)

            log.write(stdout)
            if stderr:
                log.write(stderr)

            if exit_code == 0:
                log.write("TEST PASSED\n")
                print("TEST PASSED")
            else:
                log.write("TEST FAILED\n")
                print("TEST FAILED")

        except Exception as e:
            log.write(f"Error running tests: {str(e)}\nTEST FAILED\n")
            print("TEST FAILED")


if __name__ == "__main__":
    main()