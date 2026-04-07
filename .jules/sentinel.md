## 2024-05-24 - Command Injection via unsanitized paths in os.system
**Vulnerability:** Shell command injection vulnerability in clustering logic (e.g., `tmalign.py`) where user-controlled paths or formatting arguments were directly interpolated into large shell strings passed to `os.system`.
**Learning:** Legacy system calls like `os.system` frequently construct complex shell commands without parameterization, leading to command injection if variables contain whitespace, shell metacharacters, or malicious input.
**Prevention:** Avoid `os.system` and `shell=True`. Always use `subprocess.run(..., shell=False)` with arguments passed as a strict list. Replace shell built-ins like `mkdir` and `rm -rf` with Python's native `pathlib` and `shutil` library functions.
