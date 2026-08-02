
## 2024-05-18 - Fix Command Injection in MASH Clustering Wrapper
**Vulnerability:** Command injection in `datasail/cluster/mash.py` via unsanitized user inputs (`sketch_args`, `dist_args`, `log_dir`) directly concatenated into an `os.system()` shell string, chained with `&&` operators.
**Learning:** Legacy dataset clustering tools often rely on chained shell scripts built with string formatting. This exposes downstream shell execution to direct injection from configuration files (like `datasail.yaml`) if user args aren't validated.
**Prevention:** Avoid `os.system` and shell chained operators (`&&`, `>`). Execute binaries sequentially using Python's native `subprocess.run(shell=False)` with arguments passed as an array, use `shlex.split` for configuration parsing, and manage IO streams with Python's context managers (`with open(...)`).
