import pickle


# Whitelist of allowed classes for unpickling
ALLOWED_CLASSES = {
    ("builtins", "set"),
    ("builtins", "dict"),
    ("builtins", "list"),
    ("builtins", "str"),
    ("builtins", "int"),
    ("builtins", "bytes"),
    ("numpy.core.multiarray", "_reconstruct"),
    ("numpy", "ndarray"),
    ("numpy", "dtype"),
    ("datasail.reader.utils", "DataSet"),
    ("argparse", "Namespace"),
    ("pathlib", "PosixPath"),
    ("pathlib", "WindowsPath"),
}


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        # Allow only whitelisted classes
        if (module, name) in ALLOWED_CLASSES:
            return super().find_class(module, name)

        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden")

    @classmethod
    def load_safe(cls, file):
        return cls(file).load()
