## 2024-05-24 - Command Injection in CD-HIT Wrapper
**Vulnerability:** Command injection vulnerability in `datasail/cluster/cdhit.py` via `os.system` which constructs shell commands using simple string interpolation containing untrusted parameters (like `tune_args` and `user_args`).
**Learning:** `os.system` runs commands through a subshell by default, making concatenated inputs vulnerable to injection. Legacy scripts often chained shell file operations (`mkdir`, `cd`, `rm -rf`) inside standard OS calls.
**Prevention:** Always use `subprocess.run(..., shell=False)` with arguments passed as a list, completely sidestepping shell interpretation. Avoid executing file-system level commands in the shell, rely on standard python modules (`pathlib` and `shutil`) instead.
