
## 2025-02-14 - Insecure Deserialization in DataSAIL
**Vulnerability:** The codebase was using the built-in `pickle.load` directly in `datasail/cluster/caching.py` and `datasail/reader/utils.py` to deserialize data sets and external file data without validating the contents, allowing for arbitrary code execution during unpickling.
**Learning:** `pickle.load` and `pickle.loads` will execute arbitrary Python code defined in `__reduce__` or other magic methods within an untrusted payload.
**Prevention:** Always substitute direct `pickle.load` usage with a custom `Unpickler` class (e.g., `SafeUnpickler`) that overrides the `find_class` method to strictly whitelist the types of objects that are permitted to be deserialized, restricting them to safe datatypes like dictionaries, numpy arrays, and specific, trusted custom classes.
