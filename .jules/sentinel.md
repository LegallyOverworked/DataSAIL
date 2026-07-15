
## 2024-07-15 - Command Injection & ARG_MAX limits when chaining commands in a loop
**Vulnerability:** In `datasail/cluster/tmalign.py`, the code was dynamically concatenating shell commands (`cmd += f" && TMalign ..."`) within a loop to run `TMalign` for pairwise comparisons. This allows command injection if `dataset.data` strings are malicious and inevitably triggers `Argument list too long` (ARG_MAX) errors on large datasets because the resulting command string exceeds shell limits.
**Learning:** Avoid dynamically concatenating commands using `&&` into massive single strings inside loops.
**Prevention:** Iteratively execute external binaries using `subprocess.run(cmd, shell=False, stdout=out)` inside the loop, where `cmd` is a list of safe arguments. Redirect outputs natively using Python `with open(...)` instead of shell operators (`>`).
