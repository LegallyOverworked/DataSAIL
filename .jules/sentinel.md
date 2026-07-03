## 2025-05-18 - Fix Command Injection in cdhit
**Vulnerability:** Command Injection in cdhit via `os.system`
**Learning:** `os.system` is used with user-provided arguments (`tune_args`, `user_args`) making the codebase vulnerable to arbitrary shell execution. Additionally, `Path.exists` was mistakenly used without parentheses, causing logical failures during test teardown.
**Prevention:** Replaced `os.system` with `subprocess.run(shell=False)` using lists instead of raw strings to prevent shell exploitation. Verified that `Path.exists()` includes parentheses.
