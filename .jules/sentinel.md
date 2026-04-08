## 2024-05-18 - Fix command injection risk in `os.system`
**Vulnerability:** Use of `os.system()` with formatted shell strings to check tool installations, posing a minor command injection risk if arguments were ever made dynamic.
**Learning:** Legacy checks used shell invocation `os.system(cmd > /dev/null)` which spawns an entire shell. `shutil` wasn't used despite being standard library.
**Prevention:** Always use `shutil.which('tool')` for fast, shell-less PATH verification.
