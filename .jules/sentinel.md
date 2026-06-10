## 2026-06-10 - Command Injection in MMseqs wrappers
**Vulnerability:** Command injection via `tune_args`, `user_args`, and `prefilter_args` in mmseqs cluster wrappers (`mmseqs2.py` and `mmseqspp.py`).
**Learning:** Legacy system calls relied on `os.system(cmd)` and string concatenation using f-strings with external arguments, allowing execution of arbitrary shell commands.
**Prevention:** Strictly enforce the use of `subprocess.run(shell=False)` taking a list of arguments, and use `shlex.split()` when unpacking formatted parameter strings. Prefer native python modules like `pathlib` or `shutil` instead of shell file management commands.
