## 2024-05-24 - Fix Command Injection in mash.py clustering logic
**Vulnerability:** Command injection risk via unsanitized user arguments passed dynamically through an `f-string` and executed via `os.system` in `datasail/cluster/mash.py`.
**Learning:** Legacy system tools wrapper methods across clustering scripts (e.g., `cdhit.py`, `diamond.py`) frequently utilize raw `os.system` strings which inherently risk arbitrary command execution if external inputs aren't sanitized.
**Prevention:** Strictly utilize Python's robust standard library (`pathlib`, `shutil`) for system/directory operations and `subprocess.run(shell=False)` with carefully typed and split lists via `shlex.split` for tool execution.
