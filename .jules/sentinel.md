## 2025-02-18 - Command Injection in Clustering Backends
**Vulnerability:** External clustering tools (e.g., CD-HIT, Diamond, Foldseek, MASH, MMseqs2) were executed using `os.system` with f-string formatted shell commands directly integrating user arguments.
**Learning:** `os.system` runs commands via a shell which allows arbitrary execution if user arguments include shell metacharacters (e.g., `;`, `&&`).
**Prevention:** Use `subprocess.run` with `shell=False` passing the executable and arguments as a list. Process user string configurations defensively using `shlex.split`.
