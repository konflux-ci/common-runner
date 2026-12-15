import os
import re
import subprocess
import time
from pathlib import Path

from tests.constants import REPO_ROOT

SCRIPT_FILE = "retry.sh"
SCRIPT_DIR = REPO_ROOT / "local-tools" / "retry"
HELPER_SCRIPT = Path(__file__).parent / "test-helper.sh"


def run_retry(
    *args: str | os.PathLike[str], env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    """Run the retry script with the specfied arguments and environment variables."""
    default_env = {"RETRY_BASE_DELAY": "0", "RETRY_MAX_TRIES": "3"}
    if env:
        default_env.update(env)

    return subprocess.run(
        ["bash", SCRIPT_FILE, *args],
        env=default_env,
        cwd=SCRIPT_DIR,
        capture_output=True,
        text=True,
        check=False,
    )


def test_print_usage_by_default() -> None:
    proc = run_retry()
    assert proc.returncode == 0
    assert f"Usage: {SCRIPT_FILE}" in proc.stdout


def test_print_version() -> None:
    proc = run_retry("--version")
    assert proc.returncode == 0
    assert re.fullmatch(r"[\w.]+ \d+\.\d+\.\d+", proc.stdout.strip())


def test_print_usage() -> None:
    proc = run_retry("--help")
    assert proc.returncode == 0
    assert f"Usage: {SCRIPT_FILE}" in proc.stdout


def test_successful_command_no_retry() -> None:
    proc = run_retry("bash", HELPER_SCRIPT, "succeed")
    assert proc.returncode == 0
    assert "Success!" in proc.stdout
    # Should only execute once
    assert proc.stderr.count("[retry] executing:") == 1
    assert "[retry] waiting for" not in proc.stderr


def test_command_succeeds_after_retries(tmp_path: Path) -> None:
    state_file = tmp_path / "state"

    # Command will fail 2 times, then succeed on attempt 3
    proc = run_retry("bash", HELPER_SCRIPT, "fail_then_succeed", "2", state_file)
    assert proc.returncode == 0
    assert "Success after 2 attempts!" in proc.stdout
    # Should execute 3 times total
    assert proc.stderr.count("[retry] executing:") == 3
    # Should wait before attempts 2 and 3
    assert proc.stderr.count("[retry] waiting for") == 2


def test_command_fails_all_attempts() -> None:
    proc = run_retry("bash", HELPER_SCRIPT, "fail")
    assert proc.returncode == 1
    assert "Error: command failed" in proc.stderr
    # Should execute 3 times (RETRY_MAX_TRIES=3)
    assert proc.stderr.count("[retry] executing:") == 3
    # Should wait before attempts 2 and 3
    assert proc.stderr.count("[retry] waiting for") == 2
    assert "[retry] giving up after 3 attempts: max attempts reached" in proc.stderr


def test_exponential_backoff_timing(tmp_path: Path) -> None:
    state_file = tmp_path / "state"

    start_time = time.time()
    # Command will fail 2 times, then succeed on attempt 3
    # With RETRY_BASE_DELAY=1, RETRY_FACTOR=2:
    # Wait times before attempts 2 and 3: 1, 2 = 3 seconds total
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_then_succeed",
        "2",
        state_file,
        env={"RETRY_BASE_DELAY": "1"},
    )
    elapsed_time = time.time() - start_time

    assert proc.returncode == 0
    # Should take at least 3 seconds for the waits
    assert elapsed_time >= 3

    # Verify exponential backoff sequence in stderr
    assert "[retry] waiting for 1 seconds before attempt 2" in proc.stderr
    assert "[retry] waiting for 2 seconds before attempt 3" in proc.stderr


def test_stop_on_exit_code() -> None:
    # Configure to stop on exit code 42
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_with_code",
        "42",
        env={"RETRY_STOP_ON_EXIT_CODES": "42"},
    )
    assert proc.returncode == 42
    # Should execute only once and stop
    assert proc.stderr.count("[retry] executing:") == 1
    assert "[retry] giving up after 1 attempts: exit code is 42" in proc.stderr
    assert "[retry] waiting for" not in proc.stderr


def test_stop_on_multiple_exit_codes() -> None:
    # Configure to stop on exit codes 2 or 42
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_with_code",
        "2",
        env={"RETRY_STOP_ON_EXIT_CODES": "2,42"},
    )
    assert proc.returncode == 2
    # Should execute only once and stop
    assert proc.stderr.count("[retry] executing:") == 1
    assert "[retry] giving up after 1 attempts: exit code is 2" in proc.stderr


def test_stop_if_stderr_matches() -> None:
    # Configure to stop if stderr matches "unauthorized"
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_with_stderr",
        "unauthorized",
        env={"RETRY_STOP_IF_STDERR_MATCHES": "unauthorized"},
    )
    assert proc.returncode == 1
    # Should execute only once and stop
    assert proc.stderr.count("[retry] executing:") == 1
    assert "[retry] giving up after 1 attempts: stderr matches 'unauthorized'" in proc.stderr
    assert "[retry] waiting for" not in proc.stderr


def test_stop_if_stderr_matches_case_insensitive() -> None:
    # Pattern matching should be case-insensitive
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_with_stderr",
        "UNAUTHORIZED",
        env={"RETRY_STOP_IF_STDERR_MATCHES": "unauthorized"},
    )
    assert proc.returncode == 1
    # Should execute only once and stop
    assert proc.stderr.count("[retry] executing:") == 1
    assert "[retry] giving up after 1 attempts: stderr matches 'unauthorized'" in proc.stderr


def test_custom_retry_parameters(tmp_path: Path) -> None:
    state_file = tmp_path / "state"

    # Test with custom RETRY_BASE_DELAY and RETRY_FACTOR
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_then_succeed",
        "2",
        state_file,
        env={"RETRY_BASE_DELAY": "1", "RETRY_FACTOR": "3"},
    )
    assert proc.returncode == 0
    # Should execute 3 times total
    assert proc.stderr.count("[retry] executing:") == 3
    # Should wait 2 times
    assert proc.stderr.count("[retry] waiting for") == 2
    # Verify wait times with custom base and factor: 1, 3
    assert "[retry] waiting for 1 seconds before attempt 2" in proc.stderr
    assert "[retry] waiting for 3 seconds before attempt 3" in proc.stderr


def test_retries_continue_when_exit_code_not_in_stop_list(tmp_path: Path) -> None:
    state_file = tmp_path / "state"

    # Command fails with exit code 1, but stop list only has 42
    # So it should retry
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_then_succeed",
        "2",
        state_file,
        env={"RETRY_STOP_ON_EXIT_CODES": "42"},
    )
    assert proc.returncode == 0
    # Should retry and eventually succeed
    assert proc.stderr.count("[retry] executing:") == 3


def test_retries_continue_when_stderr_does_not_match(tmp_path: Path) -> None:
    state_file = tmp_path / "state"

    # stderr will contain "Attempt N failed" but not "unauthorized"
    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_then_succeed",
        "2",
        state_file,
        env={"RETRY_STOP_IF_STDERR_MATCHES": "unauthorized"},
    )
    assert proc.returncode == 0
    # Should retry and eventually succeed
    assert proc.stderr.count("[retry] executing:") == 3


def test_fractional_base_delay_fails_loudly() -> None:
    proc = run_retry("bash", HELPER_SCRIPT, "succeed", env={"RETRY_BASE_DELAY": "0.5"})
    assert proc.returncode == 1
    assert "RETRY_BASE_DELAY must be a non-negative integer, got '0.5'" in proc.stderr
    # The command must not run
    assert proc.stderr.count("[retry] executing:") == 0


def test_non_numeric_factor_fails_loudly() -> None:
    proc = run_retry("bash", HELPER_SCRIPT, "succeed", env={"RETRY_FACTOR": "two"})
    assert proc.returncode == 1
    assert "RETRY_FACTOR must be a non-negative integer, got 'two'" in proc.stderr
    assert proc.stderr.count("[retry] executing:") == 0


def test_backoff_works_without_bc(tmp_path: Path) -> None:
    # KONFLUX-16521: build-vm-image embeds the retry function in scripts
    # that run on hosts without "bc" installed, where the old "bc"-based
    # delay calculation silently collapsed all backoff to zero. Stub out
    # "bc" so that any attempt to invoke it is recorded.
    stub = tmp_path / "bc"
    marker = tmp_path / "bc-invoked"
    stub.write_text(f"#!/bin/sh\ntouch {marker}\nexit 1\n")
    stub.chmod(0o755)
    state_file = tmp_path / "state"

    proc = run_retry(
        "bash",
        HELPER_SCRIPT,
        "fail_then_succeed",
        "2",
        state_file,
        env={
            "PATH": f"{tmp_path}:{os.environ.get('PATH', '')}",
            "RETRY_BASE_DELAY": "1",
        },
    )
    assert proc.returncode == 0
    # Backoff must still be computed and logged
    assert "[retry] waiting for 1 seconds before attempt 2" in proc.stderr
    assert "[retry] waiting for 2 seconds before attempt 3" in proc.stderr
    # The "bc" stub must never have been invoked
    assert not marker.exists()
