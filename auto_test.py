#!/usr/bin/env python3
"""
Automatic test execution script
Detects the current environment (Windows/Linux/macOS/Docker) and runs appropriate tests
"""

import os
import sys
import platform
import subprocess
import datetime


def log_message(message):
    """Log a message with timestamp"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")


def detect_environment():
    """
    Detect the current environment
    Returns: tuple of (os_name, is_docker)
    """
    os_name = platform.system()
    is_docker = os.path.exists("/.dockerenv") or os.environ.get("DOCKER_CONTAINER", "") == "true"
    
    return os_name, is_docker


def run_command(command, shell=True):
    """
    Run a command and capture its output
    Returns: tuple of (returncode, output)
    """
    try:
        result = subprocess.run(
            command,
            shell=shell,
            check=False,
            capture_output=True,
            text=True
        )
        return result.returncode, result.stdout + result.stderr
    except Exception as e:
        return -1, str(e)


def run_tests():
    """
    Run tests based on the detected environment
    Returns: tuple of (success, message)
    """
    os_name, is_docker = detect_environment()
    
    log_message(f"Detected environment: {os_name}")
    if is_docker:
        log_message("Running in Docker container")
    
    # Create logs directory
    os.makedirs("logs", exist_ok=True)
    log_file = "logs/test_run.log"
    
    # Clear previous log
    open(log_file, "w").close()
    
    # Append timestamp to log
    with open(log_file, "a") as f:
        f.write(f"Test started at: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    test_cmd = None
    
    if os_name == "Windows":
        log_message("Running Windows test script...")
        test_cmd = "run_test.bat"
    else:  # Linux or macOS
        log_message("Running Linux/macOS test script...")
        test_cmd = "./run_test.sh"
    
    if test_cmd and os.path.exists(test_cmd):
        log_message(f"Executing: {test_cmd}")
        returncode, output = run_command(test_cmd)
        
        # Log the output
        with open(log_file, "a") as f:
            f.write(f"\n{output}\n")
        
        log_message(f"Command exit code: {returncode}")
        log_message(f"Output logged to: {log_file}")
        
        if returncode == 0:
            log_message("=== TEST PASSED ===")
            return True, "All tests passed successfully"
        else:
            log_message("=== TEST FAILED ===")
            return False, f"Tests failed with exit code {returncode}"
    else:
        error_msg = f"Test script not found: {test_cmd}"
        log_message(error_msg)
        with open(log_file, "a") as f:
            f.write(f"\n{error_msg}\n")
        return False, error_msg


def main():
    """
    Main entry point
    """
    log_message("=== Starting auto_test.py ===")
    
    success, message = run_tests()
    
    # Print final status
    status = "TEST PASSED" if success else "TEST FAILED"
    log_message(f"Final status: {status}")
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()