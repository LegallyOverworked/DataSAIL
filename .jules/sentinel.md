## 2025-02-27 - Command Injection in Loop Execution
**Vulnerability:** In `datasail/cluster/tmalign.py`, a loop constructed an extremely long string of shell commands separated by `&&` to run `TMalign` on pairwise data, using unsanitized string injection (`f" && TMalign {dataset.data[name1]}..."`).
**Learning:** This approach not only introduced a critical command injection vulnerability if dictionary keys were manipulated, but also risked exceeding the system's `ARG_MAX` limit by constructing an infinitely scaling shell command.
**Prevention:** Always use `subprocess.run(shell=False)` with an explicit list of string arguments, executing commands sequentially within the loop rather than building a massive chain of shell commands.
