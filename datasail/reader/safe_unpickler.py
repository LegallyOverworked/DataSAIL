import pickle
import io
from typing import Any, BinaryIO

class SafeUnpickler(pickle.Unpickler):
    """
    A custom unpickler that restricts the classes that can be loaded to a
    strict whitelist, preventing arbitrary code execution from malicious pickles.
    """

    ALLOWED_CLASSES = {
        ("builtins", "set"),
        ("builtins", "dict"),
        ("builtins", "list"),
        ("builtins", "str"),
        ("builtins", "int"),
        ("builtins", "bytes"),
        ("numpy.core.multiarray", "_reconstruct"),
        ("numpy.core.multiarray", "scalar"),
        ("numpy._core.multiarray", "_reconstruct"),
        ("numpy._core.multiarray", "scalar"),
        ("numpy", "dtype"),
        ("numpy", "ndarray"),
        ("datasail.reader.utils", "DataSet"),
        ("argparse", "Namespace"),
        ("pathlib", "PosixPath"),
        ("pathlib", "WindowsPath"),
    }

    def find_class(self, module: str, name: str) -> Any:
        # Check if the requested module and class are in the whitelist
        if (module, name) in self.ALLOWED_CLASSES:
            return super().find_class(module, name)

        # Explicit rejection
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden")

    @classmethod
    def load_safe(cls, file: BinaryIO) -> Any:
        """
        Safely load a pickle file using the restricted unpickler.

        Args:
            file: Binary file object containing the pickle data.

        Returns:
            The unpickled object.
        """
        return cls(file).load()

    @classmethod
    def loads_safe(cls, data: bytes) -> Any:
        """
        Safely load a pickle from bytes.

        Args:
            data: Bytes containing the pickle data.

        Returns:
            The unpickled object.
        """
        return cls(io.BytesIO(data)).load()
