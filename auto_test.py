#!/usr/bin/env python3
"""
Auto Test Script - Detects environment and runs appropriate tests
Logs all output to logs/test_run.log with timestamp and final status
"""

import os
import sys
import subprocess
import platform
from datetime import datetime
from pathlib import Path


def detect_environment() -> str:
    """Detect the current runtime environment."""
    # Check if running in Docker
    if os.path.isfile('/.dockerenv'):
        return 'docker'

    # Detect OS
    system = platform.system()
    if system == 'Windows':
        return 'windows'
    elif system == 'Darwin':
        return 'macos'
    elif system == 'Linux':
        return 'linux'
    else:
        return 'unknown'


def run_tests(environment: str) -> tuple[bool, str]:
    """Run appropriate tests based on environment."""
    log_lines = []

    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_lines.append(f"\n{'='*60}")
    log_lines.append(f"Test Run Started: {timestamp}")
    log_lines.append(f"Environment: {environment.upper()}")
    log_lines.append(f"{'='*60}\n")

    try:
        if environment == 'windows':
            # Use batch file for Windows
            test_cmd = ['cmd', '/c', 'run_test.bat']
        elif environment in ['linux', 'macos', 'docker']:
            # Use shell script for Unix-like systems
            test_cmd = ['bash', 'run_test.sh']
        else:
            log_lines.append("ERROR: Unknown environment detected\n")
            return False, '\n'.join(log_lines)

        # Run the test script and capture output
        print(f"Running tests for {environment}...")
        process = subprocess.Popen(
            test_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )

        # Capture all output
        output_lines = []
        for line in process.stdout:
            output_lines.append(line.rstrip('\n'))
            print(line, end='')

        return_code = process.wait()
        test_passed = return_code == 0

        # Add output to logs
        log_lines.extend(output_lines)

        # Add final status
        timestamp_end = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_lines.append(f"\n{'='*60}")
        if test_passed:
            log_lines.append(f"TEST PASSED")
        else:
            log_lines.append(f"TEST FAILED")
        log_lines.append(f"Test Run Ended: {timestamp_end}")
        log_lines.append(f"{'='*60}\n")

        return test_passed, '\n'.join(log_lines)

    except FileNotFoundError as e:
        log_lines.append(f"ERROR: Test script not found - {e}\n")
        return False, '\n'.join(log_lines)
    except Exception as e:
        log_lines.append(f"ERROR: {str(e)}\n")
        return False, '\n'.join(log_lines)


def save_log(log_content: str) -> None:
    """Save log content to logs/test_run.log"""
    log_dir = Path('logs')
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / 'test_run.log'
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(log_content)

    print(f"\nLog saved to {log_file}")


def main() -> int:
    """Main entry point."""
    # Detect environment
    environment = detect_environment()
    print(f"Detected environment: {environment}\n")

    # Run tests
    test_passed, log_content = run_tests(environment)

    # Save logs
    save_log(log_content)

    # Return appropriate exit code
    return 0 if test_passed else 1


if __name__ == '__main__':
    sys.exit(main())
