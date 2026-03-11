
## 2025-02-28 - Command Injection Risk in Clustering Tool Commands
**Vulnerability:** Clustering algorithms were invoked using massive f-string shell commands passed directly to `os.system()`. This risks command injection if user-provided filenames contain shell characters. Also, appending thousands of commands into a single shell execution can hit OS-level argument or string length limits.
**Learning:** Legacy system tools or command-line wrapper approaches are often prone to simple `os.system` string constructions out of convenience, disregarding injection risks and scaling limit implications.
**Prevention:** Use the built-in `subprocess.run` with `shell=False` and pass arguments as lists, utilizing tools like `Path.resolve()` to handle file locations safely, and standard library methods like `shutil.rmtree` instead of appending shell `rm` and `mkdir` commands.
