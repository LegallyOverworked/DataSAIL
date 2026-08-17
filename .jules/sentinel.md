## 2024-08-17 - Command Injection in TMalign Wrapper
**Vulnerability:** Use of string concatenation in `os.system` within `run_tmalign` (`datasail/cluster/tmalign.py`) allows command injection via unsanitized dataset filenames.
**Learning:** `os.system` with shell=True processes meta-characters. If an attacker controls the file paths or dataset names, they can inject arbitrary shell commands.
**Prevention:** Use `subprocess.run(shell=False)` with arguments passed as a list of strings instead of a concatenated shell string.
