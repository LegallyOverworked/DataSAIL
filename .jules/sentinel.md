## 2025-05-06 - OS System Call Injection specific to CD-HIT wrapper
**Vulnerability:** Shell command injection via unsanitized arguments passed to `os.system` in `datasail/cluster/cdhit.py`.
**Learning:** Legacy scientific tool wrappers frequently build complex shell strings to coordinate multiple commands (e.g., `mkdir && cd && tool && rm`).
**Prevention:** Strictly utilize Python standard library utilities (`Path`, `shutil`) for filesystem operations, and always execute external tools directly with `subprocess.run(shell=False)` receiving structured argument lists.
