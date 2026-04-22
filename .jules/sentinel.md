## 2024-06-03 - Command Injection and ARG_MAX Limits in Loop-Based Shell Commands
**Vulnerability:** Command injection and shell `ARG_MAX` limit errors.
**Learning:** Concatenating a massive number of shell commands with `&&` within a loop (e.g., $O(N^2)$ pairwise operations) easily exceeds the operating system's command-line length limits. Furthermore, executing this concatenated string with `os.system` without sanitizing input introduces severe command injection risks.
**Prevention:** Execute external commands sequentially within the Python loop using `subprocess.run(..., shell=False)` with arguments passed as a list. This isolates parameters from the shell interpreter and completely bypasses the shell's length limitations.
