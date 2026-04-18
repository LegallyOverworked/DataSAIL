## 2026-04-18 - [CRITICAL] Command Injection via && Loop Concatenation in os.system
**Vulnerability:** Clustering scripts (e.g., tmalign.py) concatenate thousands of shell commands using `&&` and execute them via `os.system`. This allows command injection if filenames contain shell metacharacters and can also trigger ARG_MAX length limits.
**Learning:** Developer prioritized execution speed via bulk shell evaluation instead of safely managing state in Python using subprocess.run iteratively or securely formatted command arrays.
**Prevention:** Never chain commands dynamically with `&&` in `os.system`. Use Python's native path functions (`Path.mkdir`) and execute external binaries individually or in batches using `subprocess.run(shell=False, ...)` with parameterized lists.
