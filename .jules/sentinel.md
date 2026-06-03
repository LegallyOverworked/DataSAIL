## 2025-02-14 - Fix Command Injection in DIAMOND Clustering Wrapper
**Vulnerability:** The `datasail/cluster/diamond.py` script contained a command injection vulnerability where user-provided arguments (`makedb_args` and `blastp_args`) were directly concatenated into a shell string and executed via `os.system`.
**Learning:** Legacy shell execution methods (`os.system`) combined with string concatenation are prone to command injection, especially when parsing configuration strings like `tune_args` or user-defined parameters from YAML files.
**Prevention:** Use `subprocess.run` with `shell=False` and pass arguments as a native Python list. Parse formatted strings using `shlex.split` before appending them to the argument list to ensure safe execution.
