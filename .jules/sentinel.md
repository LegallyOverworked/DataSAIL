## 2024-05-15 - [CRITICAL] Command Injection in Clustering Tools
**Vulnerability:** Command injection vulnerability identified in `cdhit.py` (and similar scripts) due to shell string concatenation using `os.system`.
**Learning:** Legacy scripts using `os.system` with string-interpolated arguments (e.g., `user_args`) allow for arbitrary shell command execution if user input is not sanitized.
**Prevention:** Always use `subprocess.run(..., shell=False)` with a list of arguments properly parsed via `shlex.split()` and use native Python `pathlib`/`shutil` commands instead of chained shell commands (`mkdir`, `cd`, `rm`).
