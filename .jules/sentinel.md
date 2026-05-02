
## 2024-05-18 - Refactored shell execution for CD-HIT-EST and DIAMOND
**Vulnerability:** Shell Command Injection via `os.system`
**Learning:** Legacy clustering scripts (`datasail/cluster/cdhit_est.py` and `datasail/cluster/diamond.py`) were building complex shell commands as strings, incorporating externally provided user arguments (e.g. `tune_args`, `user_args`) using f-strings and executing them with `os.system()`. This approach is insecure because any unsanitized user inputs could inadvertently execute arbitrary commands.
**Prevention:** Avoid `os.system`. Use `subprocess.run(..., shell=False)` with arguments provided as lists rather than strings. Where arguments are provided as pre-formatted strings (like `"-c 0.9"`), parse them securely into lists using `shlex.split()`. Replaced risky operations like `rm -rf` and string-based file I/O redirections with Python's native `shutil.rmtree()`, `Path.unlink()`, and `subprocess.DEVNULL` native handling.
