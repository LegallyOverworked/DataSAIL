## 2024-05-24 - OS Command Injection and ARG_MAX Limits in TMalign wrapper
**Vulnerability:** Command injection and shell `ARG_MAX` limitation via string concatenation using `os.system` with unchecked filepaths in `datasail/cluster/tmalign.py`.
**Learning:** Chaining huge sequences of shell commands using `&&` directly in `os.system()` allows malicious file paths to inject arbitrary commands and causes potential process failure when command strings exceed OS `ARG_MAX` limits.
**Prevention:** Iteratively invoke commands using `subprocess.run(..., shell=False)` with a list of arguments, and replace shell filesystem operations with native Python tools like `shutil.rmtree` and `Path.mkdir()`. Redirect output streams safely through python file handlers rather than shell `>`.
