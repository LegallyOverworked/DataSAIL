## 2024-05-24 - Command Injection in Clustering Scripts
**Vulnerability:** Shell-interpolated string commands using `os.system()` were found throughout multiple clustering utility scripts (e.g., `cdhit.py`, `cdhit_est.py`). These scripts accepted formatting variables (e.g., `user_args`) from unsanitized input contexts, opening vectors for command injection.
**Learning:** Legacy dependencies on shell-heavy bioinformatic pipelines lead to bad practices like long string builder chains evaluated via `os.system`.
**Prevention:** Always use `subprocess.run(shell=False)` strictly with native Python lists. When variable shell arguments are expected, parse them cleanly using `shlex.split()`.
