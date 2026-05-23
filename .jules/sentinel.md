## 2024-05-23 - Subprocess Stderr Redirection Vulnerability
**Vulnerability:** Corrupted TSV file artifacts.
**Learning:** In the process of replacing shell execution (`> cluster.tsv`) with `subprocess.run(stdout=out, stderr=stderr_target)`, using `subprocess.STDOUT` for `stderr_target` causes all process warnings, progress text, and errors to be written into the `stdout` buffer. Because `stdout` is explicitly writing directly into a structured artifact file (`cluster.tsv`), standard process logs corrupted the data payload output.
**Prevention:** When refactoring output streams to files via `subprocess`, independently configure standard error logging so it writes to general logs and does not get merged into structured target data artifacts.
