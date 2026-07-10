
## 2024-05-24 - [Command Injection Mitigation in tmalign]
**Vulnerability:** Command injection via unsafe concatenated strings evaluated using `os.system()` with dataset properties.
**Learning:** Legacy bioinformatic wrappers often execute clustering tools by chaining file system operations (`mkdir`, `rm`) with application commands in one string. This not only risks injection from payload paths but also risks violating shell `ARG_MAX` limits in nested loops.
**Prevention:** Always refactor sequential shell steps into independent native Python calls (`Path.mkdir`, `shutil.rmtree`) and use `subprocess.run(..., shell=False)` with strictly defined argument lists for binary execution.
