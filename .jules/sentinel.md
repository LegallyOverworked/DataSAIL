## 2025-02-27 - RestrictedUnpickler for DataSAIL user inputs
**Vulnerability:** Arbitrary Code Execution (ACE) via insecure deserialization of user-provided `.pkl` files in `datasail/reader/utils.py`.
**Learning:** `pickle.load` was being used directly on user inputs because the software needed to load custom embeddings mapping strings to NumPy arrays. The codebase relied on the format for convenience without sanitization.
**Prevention:** Implement a `RestrictedUnpickler` that overrides `find_class` to strictly whitelist only required Python built-ins (dict, list, str, etc.) and safe NumPy components (like `ndarray`, `dtype`), preventing the instantiation of arbitrary malicious classes.
