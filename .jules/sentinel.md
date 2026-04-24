## 2024-05-24 - Critical Command Injection in TMalign Wrapper

**Vulnerability:** Command injection vulnerability in `datasail/cluster/tmalign.py` via `os.system` string concatenation. The script iterated through pairs of datasets and appended shell commands (`&& TMalign ...`) into a single long string, exposing it to potential injection via filename arguments or hitting `ARG_MAX` limits.
**Learning:** `os.system` using f-strings and `&&` to combine loops of external commands is an extremely dangerous pattern. It allows malicious dataset entries or crafted file names to run arbitrary commands on the system.
**Prevention:** Always use `subprocess.run(..., shell=False)` and pass arguments as lists, natively iterating over inputs inside Python rather than attempting to execute a single massive shell script payload. Use standard Python I/O like `with open(..., 'w')` for stdout redirection instead of shell redirectional operators (`>`).
