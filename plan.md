1. **Analyze Security Issues:**
   - Both `datasail/cluster/mmseqs2.py` and `datasail/cluster/mmseqspp.py` contain command injection vulnerabilities where shell commands are constructed via string formatting (using `tune_args`, `user_args`, `threads`, `align_args`, etc.) and then executed with `os.system(cmd)`.
   - The construction of these strings passes input directly into the bash shell. For instance, `mmseqs_trial` in `mmseqs2.py` constructs a command `cmd = f"... {tune_args} {user_args} && ..."` which is passed to `os.system`.
   - Additionally, `datasail/cluster/mmseqspp.py` also formats user input with `os.system`.

2. **Fix mmseqs2.py:**
   - Replace `os.system` with `subprocess.run(..., shell=False)` in `mmseqs_trial`.
   - Instead of chaining commands with `&&` in the shell, use Python's native file system operations to set up the directories (`pathlib.Path.mkdir`, `shutil.rmtree`) before running `subprocess.run`.
   - Use `shlex.split` or list appends to safely parse arguments like `tune_args` and `user_args` into a command list.
   - Run the command with `cwd=results_folder`.
   - Redirect stdout/stderr either to `subprocess.DEVNULL` or the specified `log_file`.

3. **Fix mmseqspp.py:**
   - Similarly, in `run_mmseqspp`, replace the chained string command executed via `os.system` with a series of `subprocess.run(..., shell=False)` calls, since `mmseqspp` executes multiple commands (`createdb`, `prefilter`, `align`, `convertalis`).
   - Use `Path` and `shutil` for creating/deleting `result_folder` and `../mmseqs.fasta`.
   - Ensure arguments are properly passed as lists to `subprocess.run`.

4. **Verify:**
   - Run a syntax check with `python3 -m py_compile`.
   - Ensure standard tests or code compiles fine.
   - Commit the changes per Sentinel instructions.
