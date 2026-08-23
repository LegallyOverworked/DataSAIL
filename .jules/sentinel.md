## 2024-05-30 - Command Injection via os.system in Clustering Tools
**Vulnerability:** Found `os.system()` used with unescaped user inputs (like `{tune_args}` and `{user_args}`) in clustering scripts such as `cdhit.py`, `diamond.py`, `mash.py`, and `tmalign.py`.
**Learning:** `os.system` executes string combinations directly in a shell. Passing string variables populated from parsed user YAML files makes the system susceptible to shell command injection.
**Prevention:** Use `subprocess.run(shell=False)` with a list of arguments, and replace shell operators like `&&` or `>` with Python native features (`Path` manipulation, `with open(...)` redirections) for safe execution.
