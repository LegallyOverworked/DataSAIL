## 2025-04-10 - Replace os.system with subprocess.run to prevent command injection
**Vulnerability:** Command injection vulnerability identified in `datasail/cluster/cdhit.py` where shell commands were constructed via string formatting containing unvalidated inputs (`user_args` and `tune_args`), and executed using `os.system`.
**Learning:** Using string formatting with `os.system` for shell commands allows for arbitrary command execution if an argument contains malicious payload.
**Prevention:** Always use `subprocess.run` with `shell=False` and a list of arguments for executing shell commands. Parse input arguments safely using `shlex.split`.
