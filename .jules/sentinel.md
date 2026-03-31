## 2024-05-24 - Replace Insecure Command Execution for Tool Discovery
**Vulnerability:** Execution of shell commands via `os.system` with unchecked system environments during tool availability checks could potentially lead to command injection or unintended side effects, specifically if system paths are modified maliciously.
**Learning:** Checking for external tools using shell commands (`os.system("tool -h > /dev/null")`) introduces unnecessary security risks and relies on external binaries behaving properly.
**Prevention:** Always use `shutil.which('tool_name') is not None` to safely discover if an executable is available in the user's `PATH`. This is more robust, secure, and avoids executing arbitrary code.
