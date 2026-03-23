import pickle
import io

class SafeUnpickler(pickle.Unpickler):
    """
    Safe unpickler to prevent arbitrary code execution during deserialization.
    """

    SAFE_BUILTINS = {
        'builtins': {'set', 'dict', 'list', 'str', 'int', 'float', 'bool', 'bytes', 'tuple', 'frozenset'},
        'collections': {'defaultdict', 'OrderedDict', 'Counter', 'deque'},
        'numpy': {'ndarray', 'dtype', 'float64', 'int64'},
        'numpy.core.multiarray': {'_reconstruct', 'scalar'},
        'datasail.reader.utils': {'DataSet'},
        'argparse': {'Namespace'},
        'pathlib': {'PosixPath', 'WindowsPath'}
    }

    def find_class(self, module, name):
        if module in self.SAFE_BUILTINS and name in self.SAFE_BUILTINS[module]:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is forbidden")

    @classmethod
    def load_safe(cls, file):
        return cls(file).load()
