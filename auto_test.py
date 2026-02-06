import os
import platform
import subprocess
from datetime import datetime


def is_running_in_docker() -> bool:
    if os.path.exists("/.dockerenv"):
        return True
    try:
        with open("/proc/1/cgroup", "rt") as fh:
            data = fh.read()
            return "docker" in data or "kubepods" in data
    except Exception:
        return False


def choose_runner() -> str:
    if is_running_in_docker():
        return "./run_test.sh"
    system = platform.system()
    if system == "Windows":
        return "run_test.bat"
    return "./run_test.sh"


def run_tests_and_log():
    runner = choose_runner()
    os.makedirs("logs", exist_ok=True)
    log_path = os.path.join("logs", "test_run.log")
    start_ts = datetime.utcnow().isoformat() + "Z"
    with open(log_path, "a", encoding="utf-8") as logf:
        logf.write(f"=== Test run started at {start_ts} ===\n")
        try:
            proc = subprocess.run([runner], check=False, shell=False, capture_output=True, text=True)
        except FileNotFoundError:
            # Try invoking via shell for scripts
            proc = subprocess.run(runner, check=False, shell=True, capture_output=True, text=True)
        logf.write(proc.stdout)
        logf.write(proc.stderr)
        status = "TEST PASSED" if proc.returncode == 0 else "TEST FAILED"
        end_ts = datetime.utcnow().isoformat() + "Z"
        logf.write(f"=== Test run finished at {end_ts} ===\n")
        logf.write(f"FINAL_STATUS: {status}\n")
    print(status)
    return proc.returncode == 0


if __name__ == "__main__":
    success = run_tests_and_log()
    raise SystemExit(0 if success else 2)
