## 2025-01-22 - Command Injection via os.system in Clustering Scripts
**Vulnerability:** Clustering scripts in `datasail/cluster/` (e.g., `cdhit.py`) executed external processes via `os.system` with direct string concatenation of user-provided arguments, enabling command injection.
**Learning:** Shell evaluation with unsanitized arguments is a critical vulnerability. The use of features like `&&` and redirection in string commands makes them harder to sanitize without shell parsing.
**Prevention:** Always use `subprocess.run` with `shell=False` and supply arguments as a list. Use Python's built-in file operations to manage directory creation and file redirections instead of shell commands. Use `shlex.split` for safe parsing of user arguments if they come as strings.
