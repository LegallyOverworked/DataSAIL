## 2024-05-24 - Fix Command Injection in cd-hit-est
**Vulnerability:** Command injection vulnerability in `datasail/cluster/cdhit_est.py` due to using string concatenation with `os.system`.
**Learning:** Legacy shell command executions using `os.system` and string concatenation are prone to command injection, especially when variables like `tune_args` and `user_args` are involved.
**Prevention:** Use `subprocess.run(shell=False)` with an array of arguments, avoid `shlex.split` on string interpolation, natively parse `tuple` vs `str` tune arguments, and use Python's native `pathlib` and `shutil` mechanisms.
