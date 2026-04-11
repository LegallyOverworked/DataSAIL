## 2025-04-10 - Replace unsafe os.system calls with subprocess.run
**Vulnerability:** Command injection via unsafe `os.system` invocation and string concatenation using unvalidated user-provided paths/dataset names.
**Learning:** Shell strings can trivially result in unintended command execution or buffer limit issues (Argument list too long) when processing numerous files or inputs.
**Prevention:** Use native python objects (like `pathlib.Path` or `shutil`) where applicable for OS level events. Always use `subprocess.run(..., shell=False)` along with argument lists rather than raw format strings.
