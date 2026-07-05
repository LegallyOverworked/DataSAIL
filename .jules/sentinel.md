
## 2024-05-31 - Refactor mash.py to mitigate command injection
**Vulnerability:** The `datasail/cluster/mash.py` script constructed `mash sketch` and `mash dist` shell commands dynamically using string concatenation and executed them via `os.system`. This allowed for potential command injection via unchecked user arguments like `sketch_args`, `dist_args`, or uncontrolled file paths.
**Learning:** Chaining execution flows via `&&` within `os.system` encourages bad security practices like using shell globbing (`../tmp/*.fna`) which is notoriously brittle and vulnerable when directory structures contain malicious characters.
**Prevention:** Always refactor legacy `os.system` pipelines to use `subprocess.run(shell=False)` with explicitly constructed Python lists. Translate shell globs manually utilizing Python's `pathlib.Path.glob()` and enforce absolute path representations to prevent directory traversal or execution anomalies.
