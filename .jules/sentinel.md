
## 2024-05-18 - [Fix Command Injection in MMseqs2 Wrapper]
**Vulnerability:** Shell injection vulnerability in `datasail/cluster/mmseqs2.py` via `os.system` execution of `mmseqs` cluster commands, where unsanitized variables `tune_args` and `user_args` were interpolated directly into a string executed by the shell.
**Learning:** Legacy systems often build complex shell pipelines using `&&` and string interpolation for convenience. However, this fails to separate data from code, allowing malicious user input inside `user_args` to execute arbitrary commands on the host machine.
**Prevention:** Always use `subprocess.run(shell=False)` with arguments passed as a list. Replicate shell functionality natively in Python when possible (e.g., replace `mkdir` and `rm -rf` with `pathlib.Path.mkdir` and `shutil.rmtree`).
