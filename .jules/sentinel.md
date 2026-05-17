## 2025-02-27 - Command Injection via OS System Call
**Vulnerability:** TMalign clustering command concatenation directly exposed unvalidated filename parameters directly to shell evaluation inside `os.system`.
**Learning:** Legacy string interpolation dynamically building execution chains with `&&` exposes applications directly to shell execution vulnerabilities and scaling limits via OS ARG_MAX violations.
**Prevention:** Strictly utilize native list formats mapped to `subprocess.run(..., shell=False)` while leveraging internal libraries (`Path`, `shutil`) for system operations over raw shell operations.
