
## 2024-07-21 - [Command Injection in MASH Clustering Refactoring]
**Vulnerability:** Legacy `os.system()` commands dynamically constructed file system manipulation (like `mkdir`, `cd`, `rm -rf`) and MASH shell executions (via argument concatenation) allowing arbitrary command execution on systems running `datasail/cluster/mash.py`.
**Learning:** Expanding arguments via `tmp.glob("*.fna")` natively using Python lists in `subprocess.run(..., shell=False)` inherently neutralizes malicious arguments. MASH requires parsed string arguments which can be handled natively using `shlex.split`. Path redirections like stdout to TSV files (`> cluster.tsv`) can be emulated safely via `subprocess.run(..., stdout=open(...))`.
**Prevention:** Avoid chaining `os.system` for bash scripting entirely; rely on `pathlib` for file system creation/deletion and execute separate atomic binaries strictly via `subprocess.run(..., shell=False)` with Python lists.
