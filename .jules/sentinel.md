## 2025-02-27 - Command Injection via os.system in Clustering Tools
**Vulnerability:** Critical command injection vulnerability in `datasail/cluster/cdhit_est.py` where unsanitized user inputs (`tune_args`, `user_args`) were concatenated directly into shell commands executed via `os.system()`.
**Learning:** Legacy codebase patterns often relied heavily on shell string formatting for chaining file operations (`mkdir`, `cd`, `rm`) alongside binary execution, inherently bypassing input validation.
**Prevention:** Always use `subprocess.run(..., shell=False)` with arguments provided as a strict Python list. Replace shell-based file system manipulation with native Python alternatives like `pathlib.Path` and `shutil`.
