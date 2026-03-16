## 2026-03-16 - [Command Injection via os.system]
**Vulnerability:** Use of `os.system` with f-strings to run shell commands in clustering scripts (e.g., `cdhit.py`, `cdhit_est.py`).
**Learning:** Constructing shell commands with string interpolation and passing them to `os.system(cmd)` exposes the application to command injection if variables (e.g., `tune_args`, `user_args`) contain malicious input.
**Prevention:** Always use `subprocess.run` with a list of arguments (`shell=False`). Use `shlex.split()` to safely parse user-provided argument strings, and utilize native Python `pathlib` or `shutil` functions for standard filesystem operations (e.g., `mkdir`, `rm`) instead of chaining them in shell scripts.
