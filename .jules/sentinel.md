## 2024-05-24 - [Insecure System Command Execution on Module Import]
**Vulnerability:** Found multiple `os.system("tool_name -h > /dev/null")` calls inside `datasail/settings.py` executed at module import time to check if a tool is installed.
**Learning:** Checking for external tool dependencies via `os.system` with untrusted `$PATH` environment variables can lead to shell injection or arbitrary code execution. This is especially risky when occurring implicitly simply by importing a module.
**Prevention:** Use `shutil.which('tool_name')` to safely determine if an executable is present in the system's `$PATH` without having to blindly execute it.
