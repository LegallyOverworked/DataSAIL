
## 2024-05-27 - [Command Injection Refactoring]
**Vulnerability:** Command injection vulnerability identified in clustering scripts (e.g., `datasail/cluster/tmalign.py`). Unsanitized string concatenation was used within an `os.system()` call for shell execution.
**Learning:** `os.system` with chained `&&` logic inherently executes in a subshell, leaving it vulnerable to unescaped file path payloads breaking out of intended command parameters.
**Prevention:** Always use `subprocess.run(..., shell=False)` alongside explicit list-based argument arrays. For short-circuit chaining behaviors (like `&&`), execute sequential calls in Python natively and explicitly check standard `proc.returncode` bounds. Avoid standard shell operators (like output redirection `>`); handle streams through Python's `with open()` file descriptors.
