## 2024-05-11 - [Command Injection Refactoring]
**Vulnerability:** Several clustering scripts (e.g., `cdhit.py`, `mmseqspp.py`, `cdhit_est.py`, `mash.py`, `mmseqs2.py`, and `foldseek.py`) use `os.system` with unescaped string formatting for shell commands. This is highly vulnerable to command injection if user arguments (`user_args`, `tune_args`, etc.) are untrusted or contain shell metacharacters.
**Learning:** Legacy shell-based commands were constructed with string formatting for ease of use, ignoring Python's built-in `subprocess.run` features for secure list-based argument passing.
**Prevention:** Always use `subprocess.run` with `shell=False` and list-based arguments. File system operations should be replaced with native Python alternatives (`pathlib`, `shutil`).
