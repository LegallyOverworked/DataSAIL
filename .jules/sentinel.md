## 2026-06-07 - Mitigate command injection in cdhit.py
**Vulnerability:** Command injection vulnerability in datasail/cluster/cdhit.py via `os.system` and formatted strings.
**Learning:** Legacy shell code concatenated inputs, leading to insecure command execution and poor directory management.
**Prevention:** Use `subprocess.run(shell=False)` with native list arguments and use `pathlib` / `shutil` for file system operations.
