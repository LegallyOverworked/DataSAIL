
## 2024-05-18 - Prevent Command Injection and ARG_MAX errors in External Clustering Commands
**Vulnerability:** External binaries (like `TMalign`) were executed within loops by appending them with `&&` directly to a large shell command string that was run via `os.system`. This exposes the application to command injection vulnerabilities (from unsanitized file paths) and OS-level limits like `ARG_MAX` on extremely large datasets.
**Learning:** Using string concatenation and `os.system` with loops inside is unsafe and can fail unexpectedly for large inputs.
**Prevention:** Always use `subprocess.run(shell=False)` with arguments passed as lists when executing external tools, and loop over calls sequentially in Python instead of generating one massive bash command string. Handle directory manipulation natively using `shutil` and `Path`.
