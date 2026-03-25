## 2024-05-25 - Command Injection in CD-HIT Clustering
**Vulnerability:** Command injection vulnerability in `datasail/cluster/cdhit.py` via unsanitized user arguments passed directly to `os.system` for `cd-hit` execution.
**Learning:** `os.system` was used to execute a command string built with `f-strings` including user-provided arguments, allowing an attacker to execute arbitrary system commands if they control the `dataset.args` input.
**Prevention:** Always use `subprocess.run` with `shell=False` and pass arguments as a list. Use `shlex.split` when parsing string arguments provided by the user to safely incorporate them into the command list.
