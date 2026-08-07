## 2025-02-14 - Fix Command Injection in TMalign Wrapper
**Vulnerability:** Command injection and potential ARG_MAX limit errors in `datasail/cluster/tmalign.py` via `os.system` string concatenation.
**Learning:** Legacy scripts frequently rely on constructing massive string-based shell commands chained with `&&` and utilizing shell redirections (e.g. `>`), which expose unsanitized variables (like file paths) to command injection.
**Prevention:** Always refactor shell-based process execution to use `subprocess.run(shell=False)` with native list arguments, substituting native Python filesystem operations (like `shutil.rmtree` and `Path.mkdir`) and using explicit file objects for `stdout` redirection.
