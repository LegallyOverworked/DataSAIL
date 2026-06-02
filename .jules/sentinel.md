## 2024-05-30 - [Command Injection via String Interpolation in os.system for mmseqs]
**Vulnerability:** The cluster clustering wrapper files `mmseqs2.py` and `mmseqspp.py` contained serious command injection vulnerabilities via executing `os.system` with f-strings interpolating unsanitized arguments like `tune_args` and `user_args`.
**Learning:** These arose due to legacy practices of scripting cluster pipeline tools with simple `os.system` wrappers where arguments were treated as plain strings.
**Prevention:** Always use `subprocess.run(..., shell=False)` and natively construct shell commands using arrays/lists with modules like `shlex` and explicit file manipulation libraries like `pathlib.Path` and `shutil`.
