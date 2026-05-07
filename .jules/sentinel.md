## 2026-05-07 - Command Injection in CD-HIT Wrapper
**Vulnerability:** A command injection vulnerability existed in `datasail/cluster/cdhit.py` where shell commands were built using unsafe f-string concatenation containing user-controlled configuration strings (e.g., `user_args`) and executed via `os.system()`.
**Learning:** Legacy bio-informatics wrappers often default to shell strings because of their convenience when stringing together directory operations, executions, and file cleanups using `&&`. This pattern is brittle and insecure.
**Prevention:** Always use `subprocess.run` with `shell=False` and argument lists. Handle file system operations (like `mkdir`, `cd`, `rm`) using native Python libraries (like `pathlib` and `shutil`) instead of injecting them into shell commands.
