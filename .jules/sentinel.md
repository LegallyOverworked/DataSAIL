## 2024-05-13 - [Command Injection Vulnerability]
**Vulnerability:** Use of os.system() to execute shell commands with untrusted input formatting (dataset args, paths) which can lead to command injection.
**Learning:** Found os.system being used for executing clustering tool scripts which is unsafe.
**Prevention:** Always use subprocess.run with shell=False and pass arguments as a list.
