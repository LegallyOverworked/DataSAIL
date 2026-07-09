## 2024-05-31 - Command Injection via os.system and Chained Shell Commands
**Vulnerability:** Execution of potentially untrusted data via `os.system` strings in sequential iteration blocks for `tmalign.py`.
**Learning:** Chained shell commands (`&&`) can exceed ARG_MAX boundaries during large iterative sweeps or expose command injection.
**Prevention:** Iteratively loop execution via `subprocess.run(["cmd", arg])` and Python context-managed standard outputs directly, using python loops instead of shell sequence joins.
