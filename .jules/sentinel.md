
## 2024-05-28 - Command Injection in mmseqspp Clustering Wrapper
**Vulnerability:** Command injection vulnerability in `datasail/cluster/mmseqspp.py` where user-controlled arguments (`dataset.get_name()`, `prefilter_args`, `align_args`) were interpolated directly into a shell string executed via `os.system`.
**Learning:** Legacy clustering wrappers relied heavily on raw string interpolation and chaining execution contexts (e.g. `mkdir && cd && cmd`) via `os.system` for perceived convenience over `subprocess` arrays.
**Prevention:** Consistently avoid string-based shell execution APIs. Utilize `subprocess.run(..., shell=False)` with argument lists, safely tokenize variable strings using `shlex.split()`, and leverage Python's native file path manipulation and directory changing (`cwd` kwarg).
