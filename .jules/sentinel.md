## 2024-05-24 - [Command Injection in Clustering Scripts]
**Vulnerability:** Legacy `os.system` was used to concatenate multiple bash commands and execute them using unvalidated `user_args` and `tune_args`.
**Learning:** `os.system` with shell string concatenation (`&&`) is heavily vulnerable to command injection through malicious user arguments when the application runs untrusted inputs.
**Prevention:** Use `subprocess.run` with a list of arguments and `shell=False`. Ensure filesystem changes like directory creation (`Path.mkdir`) or cleanup (`shutil.rmtree`) are done through Python's standard library native functionality, rather than calling shell binaries (`mkdir`, `rm -rf`).
