## 2024-05-20 - Insecure Deserialization via pickle.load

**Vulnerability:** Found insecure deserialization using `pickle.load` in `datasail/cluster/caching.py` and `datasail/reader/utils.py`. This vulnerability can lead to arbitrary code execution if an attacker provides a malicious pickle file.
**Learning:** `pickle.load` was being used to load user-provided files as well as cached files without any validation. Because Python's `pickle` module can serialize and deserialize arbitrary objects, it is unsafe when handling untrusted data.
**Prevention:** Created a `SafeUnpickler` class (in `datasail/reader/safe_unpickler.py`) which inherits from `pickle.Unpickler` and overrides `find_class` to strictly whitelist the modules and classes that are permitted to be deserialized. This prevents arbitrary object instantiation. All occurrences of `pickle.load` for these files were replaced with `SafeUnpickler.load_safe()`.
