
## 2024-05-23 - [Insecure Deserialization in DataSAIL caching]
**Vulnerability:** Arbitrary code execution vulnerability through `pickle.load` in caching and dataset utils modules.
**Learning:** Usage of native `pickle` to deserialize untrusted/cache data exposes the application to arbitrary code execution if the pickled data is manipulated.
**Prevention:** Instead of using `pickle.load` directly, define and use a `SafeUnpickler` that extends `pickle.Unpickler` to restrict deserialization to a strict whitelist of application-required safe classes (e.g., set, dict, list, numpy arrays, and DataSet).
