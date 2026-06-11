## 2024-06-11 - [Command Injection in Clustering]
**Vulnerability:** Found multiple `os.system` calls executing string-concatenated shell commands with user-supplied arguments (e.g., `user_args`) and filenames, which is highly susceptible to command injection.
**Learning:** Legacy clustering scripts used `os.system` because they chained together `mkdir`, `cd`, the clustering binary execution, and `rm -rf` in a single string evaluation for convenience.
**Prevention:** Use `subprocess.run(..., shell=False)` with native Python lists for command arguments. Handle file system operations (like `mkdir` and `rm`) directly with Python's `pathlib` and `shutil` instead of shell commands. Always execute the cleanup before the success check to avoid orphaned files on failure.
