## YYYY-MM-DD - Command Injection Risk in Clustering Scripts
**Vulnerability:** Found multiple `os.system()` calls in clustering scripts (`datasail/cluster/mmseqs2.py`, `cdhit.py`, `cdhit_est.py`, `mash.py`, `diamond.py`, `mmseqspp.py`, `tmalign.py`, `foldseek.py`) constructing commands using string formatting with potentially untrusted dataset inputs and parameters.
**Learning:** Legacy scripts using `os.system` with f-strings are highly vulnerable to command injection if the input values (like `tune_args` or `user_args`) are maliciously formatted. Shell redirection via `os.system` is also unsecure.
**Prevention:** Use `subprocess.run(..., shell=False)` with a list of arguments, rather than string commands via `os.system()`. Avoid using `shell=True`.
