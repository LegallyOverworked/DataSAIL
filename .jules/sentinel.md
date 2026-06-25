## 2025-02-28 - Insecure Deserialization via pickle.load
**Vulnerability:** The application uses `pickle.load` directly on user-provided `.pkl` files and cache files, which allows arbitrary code execution.
**Learning:** `pickle` is inherently unsafe for untrusted data. Even if used for datasets or caching, it can be abused. In this codebase, it's used in `datasail/reader/utils.py` and `datasail/cluster/caching.py` to parse files.
**Prevention:** Implement a `RestrictedUnpickler` that overrides `find_class` to strictly whitelist necessary classes (like `numpy.ndarray`, built-ins) or use a safer serialization format like JSON/HDF5 where possible.
