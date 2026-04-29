## 2024-05-24 - Command Injection in Mash Clustering Scripts
**Vulnerability:** Constructing unvalidated arguments into shell commands executed using `os.system` with f-strings, leading to arbitrary command injection.
**Learning:** Found in `datasail/cluster/mash.py` and other clustering scripts using legacy `os.system` logic while trying to wrap external binaries.
**Prevention:** Use python `subprocess.run(shell=False)` strictly with list-based arguments. Use `shlex.split` for handling formatted parameter strings and native file system utilities in python like `shutil.rmtree` instead of `rm -rf`.
