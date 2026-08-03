## 2026-08-03 - Fix command injection in TMalign
**Vulnerability:** Command injection and ARG_MAX risk in tmalign clustering.
**Learning:** Chaining many commands with && and passing to os.system without shell=False is dangerous.
**Prevention:** Use subprocess.run with shell=False and list arguments.
