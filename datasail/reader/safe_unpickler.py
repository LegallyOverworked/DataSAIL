import builtins
import pickle
import io

class SafeUnpickler(pickle.Unpickler):
    """
    A safer unpickler that restricts unpickling to a strict whitelist.
    """

    SAFE_BUILTINS = {
        'builtins': {
            'set', 'dict', 'list', 'str', 'int', 'float', 'bytes', 'tuple', 'bool', 'NoneType'
        },
        'numpy.core.multiarray': {
            '_reconstruct', 'scalar'
        },
        'numpy': {
            'ndarray', 'dtype', 'float64', 'int64'
        },
        'datasail.reader.utils': {
            'DataSet'
        },
        'argparse': {
            'Namespace'
        },
        'pathlib': {
            'PosixPath', 'WindowsPath'
        }
    }

    def find_class(self, module, name):
        # Allow specific safe modules and classes
        if module in self.SAFE_BUILTINS and name in self.SAFE_BUILTINS[module]:
            if module == 'builtins':
                return getattr(builtins, name)
            elif module == 'datasail.reader.utils':
                # Dynamic import to avoid circular dependency
                import importlib
                mod = importlib.import_module(module)
                return getattr(mod, name)
            else:
                import importlib
                mod = importlib.import_module(module)
                return getattr(mod, name)

        # Raise an error for unauthorized classes
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden")

    @classmethod
    def load_safe(cls, file):
        """Helper method to safely load from a file object"""
        return cls(file).load()
