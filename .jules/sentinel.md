## 2024-05-24 - Command Injection in CD-HIT Wrapper
**Vulnerability:** Command injection risk in `datasail/cluster/cdhit.py` due to passing f-strings with user input directly to `os.system`.
**Learning:** Shell-based system execution combined with direct variable interpolation (`tune_args`, `user_args`) leaves the codebase highly susceptible to command injection attacks if arguments aren't properly sanitized. This pattern exists in multiple wrapper scripts.
**Prevention:** Always use `subprocess.run(..., shell=False)` with arguments structured as Python lists (e.g., using `shlex.split` for argument strings). Replace OS-level shell operations like `mkdir` and `rm` with native Python equivalents from `pathlib` and `shutil` where possible.
