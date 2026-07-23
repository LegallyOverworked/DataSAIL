## 2024-05-24 - [Command Injection via `os.system` and string concatenation in clustering]
**Vulnerability:** Execution of shell commands through `os.system` using unsanitized string variables combined with `&&` allowed for potential command injection and `ARG_MAX` issues when processing lots of dataset elements.
**Learning:** Legacy Python scripts occasionally concatenate dynamic shell parameters, bypassing standard Python subprocess mitigations.
**Prevention:** Replace `os.system` with `subprocess.run(shell=False)` with list arguments, use `pathlib` API for fs operations, and implement Python loops.
