## 2024-07-27 - Command Injection in mash.py
**Vulnerability:** Found `os.system()` with formatted strings containing user-controllable input (`dataset.args`) via `sketch_args` and `dist_args` being executed directly in a shell.
**Learning:** This exposes the application to command injection if `dataset.args` contains shell meta-characters. `os.system()` passes the entire formatted string to the shell.
**Prevention:** Always use `subprocess.run(..., shell=False)` and pass arguments as a list. Use `shlex.split()` for user-provided argument strings if they need to be passed as multiple arguments. Replace shell chaining (`&&`) and shell utilities (`mkdir`, `rm -rf`, `cd`) with Python equivalents (`pathlib.Path`, `shutil`).
