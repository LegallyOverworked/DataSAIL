## 2024-05-24 - Command Injection Vulnerability
**Vulnerability:** Found multiple instances of `os.system` with string concatenation constructing shell commands using externally-controllable arguments in clustering scripts (e.g. `cdhit.py`).
**Learning:** Using `os.system` with f-strings or `.format` opens the application to command injection vulnerabilities, especially if the arguments (`tune_args`, `user_args`) are passed as strings without proper escaping or sanitization.
**Prevention:** Replace `os.system` with `subprocess.run` setting `shell=False` and pass arguments as a list to ensure proper argument splitting and escaping.
