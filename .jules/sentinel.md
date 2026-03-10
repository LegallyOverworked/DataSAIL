## 2024-05-24 - Replaced insecure shell-based tool checks with shutil.which
**Vulnerability:** The application used `os.system("tool -h > /dev/null")` to check if an external tool was installed. While the command strings were static, invoking the shell is an insecure pattern that violates the principle of least privilege and defense in depth.
**Learning:** Checking for an executable's presence using a shell command creates unnecessary shell subprocesses, overhead, and potential security risks if the command were ever made dynamic.
**Prevention:** Use `shutil.which("tool") is not None` to securely and efficiently verify if an executable is in the system's PATH without invoking a shell.
