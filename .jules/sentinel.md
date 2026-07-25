
## 2024-05-18 - Fix Command Injection in tmalign.py
**Vulnerability:** The script concatenated shell commands inside a loop using string interpolation and `&&` chains, executing the huge compound string via `os.system(cmd)`. This left filenames vulnerable to shell command injection and exposed the process to hard crashes if the concatenated string exceeded the OS's `ARG_MAX` length constraint.
**Learning:** Legacy scripts often prioritize convenience over security and stability by stacking commands iteratively into a single execution block.
**Prevention:** Replace concatenated `os.system` strings with Python's native `subprocess.run(cmd_list, shell=False, stdout=f)`. Use Python's built-in file APIs (`pathlib`, `shutil`) rather than shell utilities (`mkdir`, `rm`, `cd`) to handle filesystem operations.
