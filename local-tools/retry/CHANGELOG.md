# Changelog

## 2.0.0

- Drop the "bc" dependency: compute backoff delays with Bash integer
  arithmetic. Retries now work on hosts without "bc" installed, such as
  the remote build VMs used by build-vm-image, where a missing "bc"
  silently removed all backoff and fired every attempt at once
  (KONFLUX-16521).
- `RETRY_BASE_DELAY`, `RETRY_FACTOR` and `RETRY_MAX_TRIES` must be
  non-negative integers. Invalid values now fail immediately with a clear
  error instead of silently disabling the backoff. Fractional delays are
  no longer supported.

## 1.0.1

- Fix empty `RETRY_STOP_ON_EXIT_CODES` array expansion under Bash `nounset` mode
  (only affects Bash < 4.4, e.g. the default Bash on macOS)

## 1.0.0

- The initial version of the `retry` tool
