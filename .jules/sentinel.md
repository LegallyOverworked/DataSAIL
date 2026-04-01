## 2026-04-01 - Command Injection in Clustering Tools

**Vulnerability:** Core clustering methods (like `run_cdhit`) used `os.system` with direct string interpolation (`cmd += f"{tune_args} {user_args}"`) to pass raw, unsanitized user arguments to the shell command. This allowed trivial command injection if a user passed malicious args like `; rm -rf /`.

**Learning:** When string concatenating user inputs into a shell execution block (specifically passing `--e-args` from CLI directly into python `os.system()` wrapper), the string doesn't get properly tokenized or quoted by the interpreter. Thus, semicolon termination allows secondary rogue commands.

**Prevention:** Never use `os.system` or `subprocess.run(shell=True)` for tool invocations. Always use `subprocess.run(shell=False)` with a structured list of arguments (`["cd-hit", "-i", ...]`). If passing dynamic raw user argument strings, use `shlex.split()` to safely tokenize the string into discrete elements *before* appending to the subprocess argument list.
