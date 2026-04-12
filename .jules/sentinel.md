## 2024-05-24 - Command Injection in Foldseek Clustering
**Vulnerability:** Command injection vulnerability identified in `datasail/cluster/foldseek.py` due to passing unsanitized formatted strings (`user_args` and file paths) directly to `os.system()`.
**Learning:** Legacy shell execution via `os.system` combined with string interpolation of external arguments exposes the application to command injection if arguments contain shell metacharacters.
**Prevention:** Use `subprocess.run` with `shell=False` and provide arguments as a native Python list. Use `shlex.split` for properly separating user argument strings and rely on `pathlib` for directory operations instead of shell commands.
