## 2024-06-25 - Fix command injection in Foldseek wrapper
**Vulnerability:** Command injection vulnerability in `datasail/cluster/foldseek.py` through `os.system` execution containing dynamically parsed string arguments.
**Learning:** Legacy scripts built execution commands by concatenating string components and shell operations (`mkdir`, `rm`) and using `os.system`, allowing user-provided `tune_args` to arbitrarily execute commands.
**Prevention:** Strictly utilize `subprocess.run(shell=False)` with commands constructed as native Python lists, leveraging `shlex.split` for parsed arguments and `pathlib`/`shutil` for file system operations.
