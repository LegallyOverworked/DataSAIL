## 2024-05-24 - [CRITICAL] Command Injection in Subprocess Loops
**Vulnerability:** Constructing long chained commands using string formatting (e.g. `cmd += " && TMalign " + arg`) and executing them with `os.system(cmd)` is highly susceptible to both command injection and `ARG_MAX` limit errors.
**Learning:** Using `os.system` for looping external process execution is dangerous and brittle.
**Prevention:** Always use `subprocess.run(..., shell=False)` with arguments passed as lists. For sequential loops that were previously connected by `&&`, implement manual short-circuit evaluation by checking `returncode != 0` on each iteration to break out safely.
