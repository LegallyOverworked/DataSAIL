## 2024-05-18 - Fix Command Injection in External Clustering Scripts
**Vulnerability:** External binaries for clustering (like `cdhit`) were being executed via `os.system` using f-strings with unsanitized arguments, allowing potential command injection.
**Learning:** Legacy implementations often used `os.system` along with bash shell commands (e.g. `mkdir`, `rm -rf`, `&&`) due to convenience but opened up command injection vectors.
**Prevention:** Always use `subprocess.run(shell=False, ...)` along with native Python list structures instead of string formats. Manage files and directories using `pathlib` and `shutil` securely.
