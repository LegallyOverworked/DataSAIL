## 2025-02-28 - Refactoring chained commands inside loops
**Vulnerability:** Command logic using shell chains (`&&`) doesn't short-circuit properly when translated to sequential `subprocess.run` Python loops.
**Learning:** Shell `&&` chains immediately halt execution if a command fails, while a simple `for` loop executing `subprocess.run` will continue executing subsequent commands despite failures.
**Prevention:** Always check the process return code (`if proc.returncode != 0: break`) or pass `check=True` (if exception handling allows) when converting `&&` chained shell operations to Python sequential list commands.

## 2025-02-28 - Logging subprocess argument lists
**Vulnerability:** Unsafe/inaccurate string representation of shell command arrays in logs.
**Learning:** Using `' '.join(cmd)` to log a list command strips any embedded whitespace/quotes originally intended for individual arguments, creating inaccurate debug logs.
**Prevention:** Always use `shlex.join(cmd)` when logging `subprocess.run` list arrays to ensure shell-escaped quotes are visually maintained.
