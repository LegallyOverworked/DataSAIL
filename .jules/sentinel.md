## 2024-05-24 - Fix Command Injection and ARG_MAX Vulnerability in TMalign Clustering
**Vulnerability:** External binaries were executed using `os.system` with a massive string of shell commands concatenated with `&&` inside a nested loop for pairwise processing (`TMalign`), leading to potential command injection via unchecked dataset paths and the risk of exceeding the system's `ARG_MAX` limit.
**Learning:** Concatenating commands in a loop for batch processing using shell logic creates significant stability and security risks, particularly when input variables like file paths are interpolated.
**Prevention:** Always use `subprocess.run` with `shell=False` inside a loop for batch execution, treating arguments securely as lists, instead of relying on massive chained string executions.
