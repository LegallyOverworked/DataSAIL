## 2024-05-23 - Command Injection in Legacy OS System Execution
**Vulnerability:** Command injection vulnerability in `datasail/cluster/foldseek.py` arising from the insecure concatenation of external user configurations into shell commands executed via `os.system`.
**Learning:** Legacy codebase sections heavily rely on simple shell string concatenation to interface with external bioinformatics binaries. Using `os.system` with f-strings and externally provided `user_args` exposes the application to command injection.
**Prevention:** Avoid `os.system`. Use `subprocess.run(shell=False)` passing a strict list of arguments to external binaries, properly processing dynamic sub-commands using `shlex.split`.
